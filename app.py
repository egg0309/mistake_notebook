import os
import uuid
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, send_from_directory, make_response
from config import SECRET_KEY, UPLOAD_FOLDER, ALLOWED_EXTENSIONS, MAX_CONTENT_LENGTH, SUBJECTS, ERROR_TYPES, DIFFICULTY_LEVELS, QUESTION_TYPES, LLM_PROVIDERS
from auth import register_user, login_user
from ocr_engine import ocr_engine
from analyzer import analyzer
from models import (
    get_user_by_id, get_mistakes, get_mistake_by_id, add_mistake, delete_mistake,
    update_mistake, get_mistakes_count_by_subject, get_mistakes_count_by_error_type,
    get_mistakes_count_by_question_type, get_mistakes_trend, get_history, export_mistakes_to_csv,
    add_history, save_settings, get_settings
)
from llm_client import llm_client

app = Flask(__name__)
app.secret_key = SECRET_KEY
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def login_required(f):
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    decorated_function.__module__ = f.__module__
    return decorated_function

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user = get_user_by_id(session['user_id'])
    subject = request.args.get('subject', '')
    error_type = request.args.get('error_type', '')
    question_type = request.args.get('question_type', '')
    difficulty = request.args.get('difficulty', '')
    mistakes = get_mistakes(session['user_id'], 
                           subject=subject if subject else None, 
                           error_type=error_type if error_type else None,
                           question_type=question_type if question_type else None)
    
    subject_stats = get_mistakes_count_by_subject(session['user_id'])
    error_type_stats = get_mistakes_count_by_error_type(session['user_id'])
    question_type_stats = get_mistakes_count_by_question_type(session['user_id'])
    trend_stats = get_mistakes_trend(session['user_id'])
    
    return render_template('index.html',
                           user=user,
                           mistakes=mistakes,
                           subjects=SUBJECTS,
                           error_types=ERROR_TYPES,
                           question_types=QUESTION_TYPES,
                           difficulty_levels=DIFFICULTY_LEVELS,
                           selected_subject=subject,
                           selected_error_type=error_type,
                           selected_question_type=question_type,
                           selected_difficulty=difficulty,
                           subject_stats=subject_stats,
                           error_type_stats=error_type_stats,
                           question_type_stats=question_type_stats,
                           trend_stats=trend_stats)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        success, result = login_user(username, password)
        
        if success:
            session['user_id'] = result['id']
            session['username'] = result['username']
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error=result)
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if password != confirm_password:
            return render_template('register.html', error='两次密码输入不一致')
        
        success, msg = register_user(username, password)
        
        if success:
            return redirect(url_for('login'))
        else:
            return render_template('register.html', error=msg)
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': '未选择文件'})
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'success': False, 'error': '未选择文件'})
        
        if file and allowed_file(file.filename):
            filename = str(uuid.uuid4()) + '.' + file.filename.rsplit('.', 1)[1].lower()
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            success, ocr_text, error = ocr_engine.recognize(filepath)
            
            if not success:
                os.remove(filepath)
                return jsonify({'success': False, 'error': error})
            
            analysis = analyzer.analyze(ocr_text)
            
            return jsonify({
                'success': True,
                'image_path': filename,
                'ocr_text': ocr_text,
                'subject': analysis['subject'],
                'error_type': analysis['error_type'],
                'difficulty': analysis['difficulty'],
                'question_type': analysis['question_type'],
                'keywords': analysis['keywords']
            })
        
        return jsonify({'success': False, 'error': '不支持的文件格式'})
    
    return render_template('upload.html',
                           subjects=SUBJECTS,
                           error_types=ERROR_TYPES,
                           difficulty_levels=DIFFICULTY_LEVELS,
                           question_types=QUESTION_TYPES)

@app.route('/save_mistake', methods=['POST'])
@login_required
def save_mistake():
    data = request.json
    image_path = data.get('image_path')
    ocr_text = data.get('ocr_text')
    subject = data.get('subject')
    error_type = data.get('error_type')
    difficulty = data.get('difficulty')
    question_type = data.get('question_type', '其他')
    keywords = data.get('keywords')
    
    if not image_path or not ocr_text:
        return jsonify({'success': False, 'error': '缺少必要参数'})
    
    mistake_id = add_mistake(
        session['user_id'],
        image_path,
        ocr_text,
        subject,
        error_type,
        difficulty,
        question_type,
        keywords
    )
    
    if mistake_id:
        return jsonify({'success': True, 'mistake_id': mistake_id})
    else:
        return jsonify({'success': False, 'error': '保存失败'})

@app.route('/delete_mistake/<int:mistake_id>', methods=['POST'])
@login_required
def delete_mistake_route(mistake_id):
    mistake = get_mistake_by_id(mistake_id)
    if not mistake or mistake['user_id'] != session['user_id']:
        return jsonify({'success': False, 'error': '权限不足'})
    
    image_path = mistake['image_path']
    full_path = os.path.join(app.config['UPLOAD_FOLDER'], image_path)
    if os.path.exists(full_path):
        os.remove(full_path)
    
    success = delete_mistake(mistake_id)
    
    if success:
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'error': '删除失败'})

@app.route('/mistakes/<int:mistake_id>', methods=['GET'])
@login_required
def get_mistake_detail(mistake_id):
    mistake = get_mistake_by_id(mistake_id)
    if not mistake or mistake['user_id'] != session['user_id']:
        return jsonify({'success': False, 'error': '权限不足'})
    
    return jsonify({
        'id': mistake['id'],
        'image_path': mistake['image_path'],
        'ocr_text': mistake['ocr_text'],
        'subject': mistake['subject'],
        'error_type': mistake['error_type'],
        'difficulty': mistake['difficulty'],
        'question_type': mistake.get('question_type', '其他'),
        'keywords': mistake['keywords'],
        'review_suggestion': mistake['review_suggestion'],
        'created_at': mistake['created_at']
    })

@app.route('/update_mistake/<int:mistake_id>', methods=['POST'])
@login_required
def update_mistake_route(mistake_id):
    mistake = get_mistake_by_id(mistake_id)
    if not mistake or mistake['user_id'] != session['user_id']:
        return jsonify({'success': False, 'error': '权限不足'})
    
    data = request.json
    update_mistake(
        mistake_id,
        ocr_text=data.get('ocr_text'),
        subject=data.get('subject'),
        error_type=data.get('error_type'),
        difficulty=data.get('difficulty'),
        question_type=data.get('question_type'),
        keywords=data.get('keywords')
    )
    
    return jsonify({'success': True})

@app.route('/generate_suggestion/<int:mistake_id>', methods=['POST'])
@login_required
def generate_suggestion(mistake_id):
    mistake = get_mistake_by_id(mistake_id)
    if not mistake or mistake['user_id'] != session['user_id']:
        return jsonify({'success': False, 'error': '权限不足'})
    
    settings = get_settings(session['user_id'])
    if settings:
        llm_client.set_provider(
            settings.get('llm_provider', 'deepseek'),
            settings.get('api_key', ''),
            settings.get('model_name', 'deepseek-chat')
        )
    
    suggestion = llm_client.generate_review_suggestion({
        'subject': mistake['subject'],
        'error_type': mistake['error_type'],
        'difficulty': mistake['difficulty'],
        'question_type': mistake.get('question_type', '其他'),
        'keywords': mistake['keywords'],
        'ocr_text': mistake['ocr_text']
    })
    
    if 'API请求失败' not in suggestion and '请配置' not in suggestion and 'AI生成失败' not in suggestion:
        update_mistake(mistake_id, review_suggestion=suggestion)
    
    return jsonify({'success': True, 'suggestion': suggestion})

@app.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    user = get_user_by_id(session['user_id'])
    
    if request.method == 'POST':
        provider = request.form.get('llm_provider', 'deepseek')
        api_key = request.form.get('api_key', '')
        model_name = request.form.get('model_name', '')
        
        save_settings(session['user_id'], provider, api_key, model_name)
        
        add_history(session['user_id'], '设置', f'更新LLM配置: {provider}')
        
        return render_template('settings.html', 
                               user=user,
                               llm_providers=LLM_PROVIDERS,
                               selected_provider=provider,
                               api_key=api_key,
                               model_name=model_name,
                               success='配置已保存')
    
    settings = get_settings(session['user_id'])
    if settings:
        return render_template('settings.html', 
                               user=user,
                               llm_providers=LLM_PROVIDERS,
                               selected_provider=settings.get('llm_provider', 'deepseek'),
                               api_key=settings.get('api_key', ''),
                               model_name=settings.get('model_name', 'deepseek-chat'))
    else:
        return render_template('settings.html', 
                               user=user,
                               llm_providers=LLM_PROVIDERS,
                               selected_provider='deepseek',
                               api_key='',
                               model_name='deepseek-chat')

@app.route('/export_csv')
@login_required
def export_csv():
    csv_content = export_mistakes_to_csv(session['user_id'])
    response = make_response(csv_content)
    response.headers['Content-Type'] = 'text/csv'
    response.headers['Content-Disposition'] = 'attachment; filename=mistakes.csv'
    return response

@app.route('/history')
@login_required
def history():
    user = get_user_by_id(session['user_id'])
    history_records = get_history(session['user_id'])
    return render_template('history.html', user=user, history=history_records)

@app.route('/about')
def about():
    user = get_user_by_id(session['user_id']) if 'user_id' in session else None
    return render_template('about.html', user=user)

@app.route('/uploads/<filename>')
@login_required
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)