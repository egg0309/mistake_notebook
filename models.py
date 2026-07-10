import sqlite3
import os
from datetime import datetime
from config import SQLITE_DB_PATH

def init_db():
    os.makedirs(os.path.dirname(SQLITE_DB_PATH), exist_ok=True)
    conn = sqlite3.connect(SQLITE_DB_PATH)
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS mistakes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            image_path TEXT NOT NULL,
            ocr_text TEXT,
            subject TEXT DEFAULT '其他',
            error_type TEXT DEFAULT '其他',
            difficulty TEXT DEFAULT '中等',
            keywords TEXT,
            review_suggestion TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            action TEXT NOT NULL,
            detail TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def add_user(username, password_hash):
    conn = get_db()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)',
                  (username, password_hash))
        conn.commit()
        user_id = c.lastrowid
        add_history(user_id, '注册', f'用户 {username} 注册成功')
        return user_id
    except sqlite3.IntegrityError:
        return None
    finally:
        conn.close()

def get_user_by_username(username):
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = c.fetchone()
    conn.close()
    return user

def get_user_by_id(user_id):
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = c.fetchone()
    conn.close()
    return user

def add_mistake(user_id, image_path, ocr_text, subject, error_type, difficulty, keywords):
    conn = get_db()
    c = conn.cursor()
    c.execute('''
        INSERT INTO mistakes (user_id, image_path, ocr_text, subject, error_type, difficulty, keywords)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (user_id, image_path, ocr_text, subject, error_type, difficulty, keywords))
    conn.commit()
    mistake_id = c.lastrowid
    add_history(user_id, '上传错题', f'上传错题 ID: {mistake_id}, 学科: {subject}')
    conn.close()
    return mistake_id

def update_mistake(mistake_id, ocr_text=None, subject=None, error_type=None, difficulty=None, keywords=None, review_suggestion=None):
    conn = get_db()
    c = conn.cursor()
    updates = []
    params = []
    
    if ocr_text is not None:
        updates.append('ocr_text = ?')
        params.append(ocr_text)
    if subject is not None:
        updates.append('subject = ?')
        params.append(subject)
    if error_type is not None:
        updates.append('error_type = ?')
        params.append(error_type)
    if difficulty is not None:
        updates.append('difficulty = ?')
        params.append(difficulty)
    if keywords is not None:
        updates.append('keywords = ?')
        params.append(keywords)
    if review_suggestion is not None:
        updates.append('review_suggestion = ?')
        params.append(review_suggestion)
    
    if updates:
        params.append(mistake_id)
        c.execute(f'UPDATE mistakes SET {", ".join(updates)} WHERE id = ?', params)
        conn.commit()
    
    conn.close()

def delete_mistake(mistake_id):
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT user_id, subject FROM mistakes WHERE id = ?', (mistake_id,))
    mistake = c.fetchone()
    if mistake:
        user_id = mistake['user_id']
        c.execute('DELETE FROM mistakes WHERE id = ?', (mistake_id,))
        conn.commit()
        add_history(user_id, '删除错题', f'删除错题 ID: {mistake_id}, 学科: {mistake["subject"]}')
        conn.close()
        return True
    conn.close()
    return False

def get_mistakes(user_id, subject=None, error_type=None):
    conn = get_db()
    c = conn.cursor()
    query = 'SELECT * FROM mistakes WHERE user_id = ?'
    params = [user_id]
    
    if subject:
        query += ' AND subject = ?'
        params.append(subject)
    if error_type:
        query += ' AND error_type = ?'
        params.append(error_type)
    
    query += ' ORDER BY created_at DESC'
    c.execute(query, params)
    mistakes = c.fetchall()
    conn.close()
    return mistakes

def get_mistake_by_id(mistake_id):
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM mistakes WHERE id = ?', (mistake_id,))
    mistake = c.fetchone()
    conn.close()
    return mistake

def get_mistakes_count_by_subject(user_id):
    conn = get_db()
    c = conn.cursor()
    c.execute('''
        SELECT subject, COUNT(*) as count 
        FROM mistakes 
        WHERE user_id = ? 
        GROUP BY subject 
        ORDER BY count DESC
    ''', (user_id,))
    result = c.fetchall()
    conn.close()
    return result

def get_mistakes_count_by_error_type(user_id):
    conn = get_db()
    c = conn.cursor()
    c.execute('''
        SELECT error_type, COUNT(*) as count 
        FROM mistakes 
        WHERE user_id = ? 
        GROUP BY error_type 
        ORDER BY count DESC
    ''', (user_id,))
    result = c.fetchall()
    conn.close()
    return result

def get_mistakes_trend(user_id, days=7):
    conn = get_db()
    c = conn.cursor()
    c.execute('''
        SELECT DATE(created_at) as date, COUNT(*) as count 
        FROM mistakes 
        WHERE user_id = ? AND created_at >= DATE('now', ?)
        GROUP BY DATE(created_at) 
        ORDER BY date DESC
    ''', (user_id, f'-{days} days'))
    result = c.fetchall()
    conn.close()
    return result

def add_history(user_id, action, detail):
    conn = get_db()
    c = conn.cursor()
    c.execute('INSERT INTO history (user_id, action, detail) VALUES (?, ?, ?)',
              (user_id, action, detail))
    conn.commit()
    conn.close()

def get_history(user_id):
    conn = get_db()
    c = conn.cursor()
    c.execute('SELECT * FROM history WHERE user_id = ? ORDER BY created_at DESC', (user_id,))
    history = c.fetchall()
    conn.close()
    return history

def export_mistakes_to_csv(user_id):
    import csv
    from io import StringIO
    
    mistakes = get_mistakes(user_id)
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', '学科', '错误类型', '难度', '关键词', '识别文本', '录入时间'])
    
    for mistake in mistakes:
        writer.writerow([
            mistake['id'],
            mistake['subject'],
            mistake['error_type'],
            mistake['difficulty'],
            mistake['keywords'],
            mistake['ocr_text'],
            mistake['created_at']
        ])
    
    return output.getvalue()

init_db()