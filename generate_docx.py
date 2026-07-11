from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_heading(doc, text, level=1):
    heading = doc.add_heading(text, level=level)
    run = heading.runs[0]
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    if level == 1:
        run.font.size = Pt(16)
        run.font.bold = True
    elif level == 2:
        run.font.size = Pt(14)
        run.font.bold = True
    elif level == 3:
        run.font.size = Pt(12)
        run.font.bold = True
    return heading

def add_paragraph(doc, text, first_indent=True, font_size=11):
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.name = '微软雅黑'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    run.font.size = Pt(font_size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    if first_indent:
        para.paragraph_format.first_line_indent = Cm(0.74)
    para.paragraph_format.line_spacing = 1.5
    return para

def add_bullet(doc, text, font_size=11):
    para = doc.add_paragraph(text, style='List Bullet')
    run = para.runs[0]
    run.font.name = '微软雅黑'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    run.font.size = Pt(font_size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    return para

def set_cell_color(cell, rgb_color):
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), rgb_color)
    cell._tc.get_or_add_tcPr().append(shading_elm)

def create_table(doc, data, col_widths=None):
    table = doc.add_table(rows=len(data), cols=len(data[0]))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    if col_widths:
        for i, width in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Cm(width)
    
    for i, row in enumerate(data):
        for j, cell in enumerate(row):
            cell_para = table.cell(i, j).paragraphs[0]
            cell_run = cell_para.add_run(cell)
            cell_run.font.name = '微软雅黑'
            cell_run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
            cell_run.font.size = Pt(10)
            cell_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if i == 0:
                cell_run.font.bold = True
                cell_run.font.color.rgb = RGBColor(255, 255, 255)
                set_cell_color(table.cell(i, j), '666666')
    
    return table

def generate_docx():
    doc = Document()
    
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)
    
    title_para = doc.add_paragraph()
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title_para.add_run('AI拍照错题本\n项目说明文档')
    title_run.font.name = '黑体'
    title_run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    title_run.font.size = Pt(22)
    title_run.font.bold = True
    title_run.font.color.rgb = RGBColor(0, 51, 102)
    
    info_para = doc.add_paragraph()
    info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_run = info_para.add_run('项目版本：v1.0　　　文档日期：2026年7月')
    info_run.font.name = '微软雅黑'
    info_run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    info_run.font.size = Pt(10)
    
    doc.add_paragraph()
    
    add_heading(doc, '一、项目概述', level=1)
    
    add_paragraph(doc, 'AI拍照错题本是一款基于Python Flask框架开发的智能学习辅助Web应用，旨在帮助学生高效管理错题，'
                       '通过人工智能技术实现错题的自动识别、分类和分析，提供个性化的复习建议。')
    
    add_paragraph(doc, '该应用融合了光学字符识别（OCR）、机器学习（BERT）和大语言模型（DeepSeek）等多项AI技术，'
                       '为学生提供从错题录入到智能复习的全流程服务。')
    
    add_paragraph(doc, '主要功能：', first_indent=False)
    add_bullet(doc, '用户认证系统：支持注册、登录、退出等功能，采用SHA256加密存储密码')
    add_bullet(doc, '拍照上传：支持图片上传，自动进行OCR文字识别')
    add_bullet(doc, 'AI智能分析：自动识别学科、题型、难度、关键词等信息')
    add_bullet(doc, '错题管理：支持错题的增删改查、筛选和分类')
    add_bullet(doc, '统计分析：提供学科分布、错误类型、趋势图表等数据可视化')
    add_bullet(doc, 'AI复习建议：基于大模型生成个性化复习建议')
    add_bullet(doc, '数据导出：支持CSV格式导出错题数据')
    
    doc.add_paragraph()
    
    add_heading(doc, '二、模块功能简图', level=1)
    
    add_heading(doc, '2.1 系统架构图', level=2)
    
    arch_data = [
        ['用户界面'],
        ['Flask Web框架'],
        ['AI分析模块'],
        ['PaddleOCR', 'BERT分类'],
        ['DeepSeek', 'SQLite数据库']
    ]
    
    arch_table = doc.add_table(rows=5, cols=2)
    arch_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    arch_table.columns[0].width = Cm(6)
    arch_table.columns[1].width = Cm(6)
    
    color_hex = [
        'ADD8E6',
        '90EE90',
        'FFC0CB',
        'FFDAB9',
        'FFFFE0'
    ]
    
    idx = 0
    for i, row_data in enumerate(arch_data):
        for j, label in enumerate(row_data):
            cell = arch_table.cell(i, j)
            set_cell_color(cell, color_hex[i])
            para = cell.paragraphs[0]
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run(label)
            run.font.name = '黑体'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
            run.font.size = Pt(11)
            run.font.bold = True
            idx += 1
        if len(row_data) == 1:
            set_cell_color(arch_table.cell(i, 1), 'FFFFFF')
    
    doc.add_paragraph()
    
    add_heading(doc, '2.2 业务流程图', level=2)
    
    flow_data = [
        ['拍照/上传图片'],
        ['OCR文字识别'],
        ['AI智能分析'],
        ['分类与保存'],
        ['生成复习建议']
    ]
    
    flow_table = doc.add_table(rows=5, cols=1)
    flow_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    flow_table.columns[0].width = Cm(8)
    
    flow_color_hex = [
        'ADD8E6',
        '90EE90',
        'FFC0CB',
        'FFDAB9',
        'FFFFE0'
    ]
    
    for i, row_data in enumerate(flow_data):
        cell = flow_table.cell(i, 0)
        set_cell_color(cell, flow_color_hex[i])
        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run(row_data[0])
        run.font.name = '黑体'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        run.font.size = Pt(11)
        run.font.bold = True
    
    doc.add_paragraph()
    
    add_heading(doc, '三、关键技术选型', level=1)
    
    add_heading(doc, '3.1 核心框架', level=2)
    
    tech_data = [
        ['技术组件', '版本', '用途'],
        ['Flask', '2.3.3', 'Web应用框架，处理HTTP请求和路由'],
        ['Flask-Session', '0.5.0', '会话管理，支持用户登录状态'],
        ['SQLite3', '内置', '轻量级数据库，存储用户和错题数据'],
        ['Bootstrap', '5.3.0', '前端UI框架，响应式设计'],
        ['Chart.js', '最新', '数据可视化图表库']
    ]
    
    create_table(doc, tech_data, col_widths=[4, 2.5, 8])
    
    doc.add_paragraph()
    
    add_heading(doc, '3.2 AI技术栈', level=2)
    
    ai_data = [
        ['技术组件', '版本', '用途'],
        ['PaddleOCR', '3.0.0', '百度开源OCR引擎，识别图片中的文字'],
        ['EasyOCR', '最新', '备选OCR引擎，支持多语言识别'],
        ['BERT-base-chinese', 'HuggingFace', '预训练中文BERT模型，学科分类'],
        ['PyTorch', '最新', '深度学习框架，模型训练与推理'],
        ['DeepSeek', 'API', '云端大语言模型，生成复习建议'],
        ['jieba', '0.42.1', '中文分词，关键词提取'],
        ['Markdown', '最新', 'Markdown解析，格式化复习建议']
    ]
    
    create_table(doc, ai_data, col_widths=[4, 2.5, 8])
    
    doc.add_paragraph()
    
    add_heading(doc, '四、特色功能实现原理', level=1)
    
    add_heading(doc, '4.1 OCR文字识别', level=2)
    
    add_paragraph(doc, '采用PaddleOCR作为主OCR引擎，EasyOCR作为备选方案。系统初始化时依次尝试加载两个引擎，'
                       '优先使用PaddleOCR。当PaddleOCR加载失败时，自动切换到EasyOCR。如果两个引擎都不可用，'
                       '则使用模拟数据作为兜底，确保系统正常运行。')
    
    doc.add_paragraph()
    
    add_heading(doc, '4.2 机器学习学科分类', level=2)
    
    add_paragraph(doc, '使用BERT-base-chinese预训练模型进行学科分类，采用ML+规则的混合架构：')
    
    add_bullet(doc, '首先通过BERT模型进行推理，获取预测类别和置信度')
    add_bullet(doc, '如果置信度高于60%，使用机器学习结果')
    add_bullet(doc, '否则回退到规则匹配方法，基于关键词进行学科分类')
    
    add_paragraph(doc, '训练数据包含155条各学科错题样本，覆盖数学、英语、物理、语文、化学、生物、历史、地理、政治、专业课等11个学科，'
                       '模型在验证集上达到90.32%的准确率。')
    
    doc.add_paragraph()
    
    add_heading(doc, '4.3 大模型复习建议', level=2)
    
    add_paragraph(doc, '支持多种大模型提供商：DeepSeek、GLM-4、MiniMax和Ollama（本地部署）。用户可在设置页面配置API Key，'
                       '配置信息持久化存储到数据库。')
    
    add_paragraph(doc, '复习建议生成流程：')
    
    add_bullet(doc, '收集错题信息（学科、题型、错误类型、难度、关键词、题目内容）')
    add_bullet(doc, '构建个性化Prompt，引导大模型生成针对性建议')
    add_bullet(doc, '调用API获取Markdown格式的复习建议')
    add_bullet(doc, '使用Python Markdown库将Markdown转换为HTML，美化显示')
    
    doc.add_paragraph()
    
    add_heading(doc, '4.4 题型自动分类', level=2)
    
    add_paragraph(doc, '基于规则匹配自动识别题型，支持8种题型：选择题、填空题、判断题、简答题、计算题、证明题、应用题、其他。')
    
    doc.add_paragraph()
    
    add_heading(doc, '五、开发环境与运行指南', level=1)
    
    add_heading(doc, '5.1 环境要求', level=2)
    
    add_bullet(doc, '操作系统：Windows 10/11')
    add_bullet(doc, 'Python版本：3.8及以上')
    add_bullet(doc, '浏览器：Chrome、Edge等现代浏览器')
    
    doc.add_paragraph()
    
    add_heading(doc, '5.2 安装步骤', level=2)
    
    add_paragraph(doc, '1. 克隆项目代码：', first_indent=False)
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('   git clone <仓库地址>')
    code_run.font.name = 'Consolas'
    code_run.font.size = Pt(10)
    
    add_paragraph(doc, '2. 安装依赖：', first_indent=False)
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('   pip install -r requirements.txt')
    code_run.font.name = 'Consolas'
    code_run.font.size = Pt(10)
    
    add_paragraph(doc, '3. 如需使用机器学习功能，安装额外依赖：', first_indent=False)
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('   pip install torch transformers scikit-learn')
    code_run.font.name = 'Consolas'
    code_run.font.size = Pt(10)
    
    doc.add_paragraph()
    
    add_heading(doc, '5.3 启动方式', level=2)
    
    add_paragraph(doc, '方式一：直接运行（开发模式）', first_indent=False)
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('   python app.py')
    code_run.font.name = 'Consolas'
    code_run.font.size = Pt(10)
    
    add_paragraph(doc, '方式二：使用启动脚本', first_indent=False)
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('   start.bat')
    code_run.font.name = 'Consolas'
    code_run.font.size = Pt(10)
    
    add_paragraph(doc, '方式三：使用Gunicorn（生产模式）', first_indent=False)
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('   gunicorn -w 4 -b 127.0.0.1:5000 app:app')
    code_run.font.name = 'Consolas'
    code_run.font.size = Pt(10)
    
    doc.add_paragraph()
    
    add_heading(doc, '5.4 访问地址', level=2)
    
    add_bullet(doc, '本地访问：http://127.0.0.1:5000')
    add_bullet(doc, '外部访问：http://服务器IP:5000')
    
    doc.add_paragraph()
    
    add_heading(doc, '5.5 大模型配置', level=2)
    
    add_bullet(doc, '登录系统后，点击右上角用户菜单 → 设置')
    add_bullet(doc, '选择大模型提供商（DeepSeek/GLM/MiniMax/Ollama）')
    add_bullet(doc, '填写API Key（Ollama本地部署无需API Key）')
    add_bullet(doc, '保存配置即可使用AI复习建议功能')
    
    doc.add_paragraph()
    
    add_heading(doc, '六、借鉴资源及个人贡献说明', level=1)
    
    add_heading(doc, '6.1 借鉴资源', level=2)
    
    add_bullet(doc, 'PaddleOCR官方文档：https://github.com/PaddlePaddle/PaddleOCR')
    add_bullet(doc, 'HuggingFace Transformers：https://huggingface.co/docs/transformers')
    add_bullet(doc, 'Flask官方文档：https://flask.palletsprojects.com')
    add_bullet(doc, 'Bootstrap官方文档：https://getbootstrap.com')
    add_bullet(doc, 'DeepSeek API文档：https://platform.deepseek.com/docs')
    
    doc.add_paragraph()
    
    add_heading(doc, '6.2 个人贡献说明', level=2)
    
    add_paragraph(doc, '本人独立完成了AI拍照错题本项目的全部开发工作，包括：')
    
    add_bullet(doc, '项目架构设计与技术选型')
    add_bullet(doc, '用户认证系统实现（注册、登录、SHA256加密）')
    add_bullet(doc, 'OCR引擎集成与错误处理')
    add_bullet(doc, '机器学习学科分类模型训练与集成')
    add_bullet(doc, '大模型API对接与配置管理')
    add_bullet(doc, '前端页面开发与美化')
    add_bullet(doc, '数据库设计与实现')
    add_bullet(doc, '统计分析图表实现')
    add_bullet(doc, '项目文档编写')
    
    doc.add_paragraph()
    
    add_heading(doc, '附录：项目文件结构', level=1)
    
    file_structure = [
        ['文件/目录', '说明'],
        ['app.py', 'Flask主程序，路由定义'],
        ['auth.py', '用户认证模块'],
        ['models.py', '数据库操作模块'],
        ['analyzer.py', 'AI分析模块（学科分类、难度评估等）'],
        ['ocr_engine.py', 'OCR引擎封装'],
        ['llm_client.py', '大模型客户端'],
        ['config.py', '配置文件'],
        ['train_model.py', '机器学习模型训练脚本'],
        ['data/train_data.py', '训练数据生成脚本'],
        ['templates/', 'HTML模板目录'],
        ['static/css/', 'CSS样式文件'],
        ['static/js/', 'JavaScript脚本'],
        ['uploads/', '上传图片存储目录'],
        ['models/bert_subject_classifier/', '训练好的BERT模型'],
        ['requirements.txt', '依赖列表'],
        ['start.bat', '启动脚本'],
        ['.gitignore', 'Git忽略文件配置']
    ]
    
    create_table(doc, file_structure, col_widths=[5, 10])
    
    doc.save('项目说明文档.docx')
    print('项目说明文档.docx 已生成！')

if __name__ == '__main__':
    generate_docx()
