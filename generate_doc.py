from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.graphics.shapes import Drawing, String, Rect, Line, Circle
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics import renderPDF

pdfmetrics.registerFont(TTFont('SimHei', 'C:/Windows/Fonts/simhei.ttf'))
pdfmetrics.registerFont(TTFont('SimSun', 'C:/Windows/Fonts/simsun.ttc'))
pdfmetrics.registerFont(TTFont('MicrosoftYaHei', 'C:/Windows/Fonts/msyh.ttc'))

styles = getSampleStyleSheet()
styles['Heading1'].fontName = 'SimHei'
styles['Heading2'].fontName = 'SimHei'
styles['Heading3'].fontName = 'SimHei'
styles['Normal'].fontName = 'MicrosoftYaHei'
styles['Normal'].fontSize = 11
styles['Normal'].leading = 18

custom_style = ParagraphStyle(
    'Custom',
    fontName='MicrosoftYaHei',
    fontSize=11,
    leading=18,
    firstLineIndent=22
)

def draw_system_architecture(canvas, width, height):
    draw = Drawing(width, height)
    
    y = height - 40
    draw.add(Rect(20, y-30, 140, 30, fillColor=colors.lightblue))
    draw.add(String(90, y-12, '用户界面', textAnchor='middle', fontName='SimHei', fontSize=10))
    
    y -= 60
    draw.add(Rect(20, y-30, 140, 30, fillColor=colors.lightgreen))
    draw.add(String(90, y-12, 'Flask Web框架', textAnchor='middle', fontName='SimHei', fontSize=10))
    
    y -= 50
    draw.add(Line(90, y, 90, y+10))
    
    y -= 40
    draw.add(Rect(20, y-30, 140, 30, fillColor=colors.pink))
    draw.add(String(90, y-12, 'AI分析模块', textAnchor='middle', fontName='SimHei', fontSize=10))
    
    y -= 60
    draw.add(Rect(20, y-30, 65, 30, fillColor=colors.orange))
    draw.add(String(52, y-12, 'PaddleOCR', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    draw.add(Rect(95, y-30, 65, 30, fillColor=colors.orange))
    draw.add(String(127, y-12, 'BERT分类', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    y -= 60
    draw.add(Rect(20, y-30, 65, 30, fillColor=colors.yellow))
    draw.add(String(52, y-12, 'DeepSeek', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    draw.add(Rect(95, y-30, 65, 30, fillColor=colors.yellow))
    draw.add(String(127, y-12, 'SQLite数据库', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    return draw

def draw_flow_chart(canvas, width, height):
    draw = Drawing(width, height)
    
    y = height - 30
    draw.add(Rect(50, y-25, 100, 25, fillColor=colors.lightblue))
    draw.add(String(100, y-12, '拍照/上传图片', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    y -= 45
    draw.add(Line(100, y+25, 100, y+35))
    draw.add(Rect(50, y-25, 100, 25, fillColor=colors.lightgreen))
    draw.add(String(100, y-12, 'OCR文字识别', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    y -= 45
    draw.add(Line(100, y+25, 100, y+35))
    draw.add(Rect(50, y-25, 100, 25, fillColor=colors.pink))
    draw.add(String(100, y-12, 'AI智能分析', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    y -= 45
    draw.add(Line(100, y+25, 100, y+35))
    draw.add(Rect(50, y-25, 100, 25, fillColor=colors.orange))
    draw.add(String(100, y-12, '分类与保存', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    y -= 45
    draw.add(Line(100, y+25, 100, y+35))
    draw.add(Rect(50, y-25, 100, 25, fillColor=colors.yellow))
    draw.add(String(100, y-12, '生成复习建议', textAnchor='middle', fontName='SimHei', fontSize=9))
    
    return draw

def generate_pdf():
    doc = SimpleDocTemplate('项目说明文档.pdf', pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
    elements = []
    
    elements.append(Paragraph('<b>AI拍照错题本</b>项目说明文档', styles['Heading1']))
    elements.append(Paragraph('项目版本：v1.0', styles['Normal']))
    elements.append(Paragraph('文档日期：2026年7月', styles['Normal']))
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>一、项目概述</b>', styles['Heading2']))
    elements.append(Paragraph(
        'AI拍照错题本是一款基于Python Flask框架开发的智能学习辅助Web应用，旨在帮助学生高效管理错题，'
        '通过人工智能技术实现错题的自动识别、分类和分析，提供个性化的复习建议。',
        custom_style
    ))
    elements.append(Paragraph(
        '该应用融合了光学字符识别（OCR）、机器学习（BERT）和大语言模型（DeepSeek）等多项AI技术，'
        '为学生提供从错题录入到智能复习的全流程服务。',
        custom_style
    ))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('<b>主要功能：</b>', styles['Heading3']))
    elements.append(Paragraph('• 用户认证系统：支持注册、登录、退出等功能，采用SHA256加密存储密码', custom_style))
    elements.append(Paragraph('• 拍照上传：支持图片上传，自动进行OCR文字识别', custom_style))
    elements.append(Paragraph('• AI智能分析：自动识别学科、题型、难度、关键词等信息', custom_style))
    elements.append(Paragraph('• 错题管理：支持错题的增删改查、筛选和分类', custom_style))
    elements.append(Paragraph('• 统计分析：提供学科分布、错误类型、趋势图表等数据可视化', custom_style))
    elements.append(Paragraph('• AI复习建议：基于大模型生成个性化复习建议', custom_style))
    elements.append(Paragraph('• 数据导出：支持CSV格式导出错题数据', custom_style))
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>二、模块功能简图</b>', styles['Heading2']))
    elements.append(Paragraph('2.1 系统架构图', styles['Heading3']))
    draw_arch = draw_system_architecture(0, 170, 400)
    elements.append(draw_arch)
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('2.2 业务流程图', styles['Heading3']))
    draw_flow = draw_flow_chart(0, 170, 280)
    elements.append(draw_flow)
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>三、关键技术选型</b>', styles['Heading2']))
    elements.append(Paragraph('3.1 核心框架', styles['Heading3']))
    
    tech_data = [
        ['技术组件', '版本', '用途'],
        ['Flask', '2.3.3', 'Web应用框架，处理HTTP请求和路由'],
        ['Flask-Session', '0.5.0', '会话管理，支持用户登录状态'],
        ['SQLite3', '内置', '轻量级数据库，存储用户和错题数据'],
        ['Bootstrap', '5.3.0', '前端UI框架，响应式设计'],
        ['Chart.js', '最新', '数据可视化图表库']
    ]
    tech_table = Table(tech_data, colWidths=[5*cm, 3*cm, 9*cm])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'SimHei'),
        ('FONTNAME', (0,1), (-1,-1), 'MicrosoftYaHei'),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ]))
    elements.append(tech_table)
    elements.append(Spacer(1, 15))
    
    elements.append(Paragraph('3.2 AI技术栈', styles['Heading3']))
    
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
    ai_table = Table(ai_data, colWidths=[5*cm, 3*cm, 9*cm])
    ai_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'SimHei'),
        ('FONTNAME', (0,1), (-1,-1), 'MicrosoftYaHei'),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ]))
    elements.append(ai_table)
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>四、特色功能实现原理</b>', styles['Heading2']))
    
    elements.append(Paragraph('4.1 OCR文字识别', styles['Heading3']))
    elements.append(Paragraph(
        '采用PaddleOCR作为主OCR引擎，EasyOCR作为备选方案。系统初始化时依次尝试加载两个引擎，'
        '优先使用PaddleOCR。当PaddleOCR加载失败时，自动切换到EasyOCR。如果两个引擎都不可用，'
        '则使用模拟数据作为兜底，确保系统正常运行。',
        custom_style
    ))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('4.2 机器学习学科分类', styles['Heading3']))
    elements.append(Paragraph(
        '使用BERT-base-chinese预训练模型进行学科分类，采用ML+规则的混合架构：',
        custom_style
    ))
    elements.append(Paragraph(
        '• 首先通过BERT模型进行推理，获取预测类别和置信度',
        custom_style
    ))
    elements.append(Paragraph(
        '• 如果置信度高于60%，使用机器学习结果',
        custom_style
    ))
    elements.append(Paragraph(
        '• 否则回退到规则匹配方法，基于关键词进行学科分类',
        custom_style
    ))
    elements.append(Paragraph(
        '训练数据包含155条各学科错题样本，覆盖数学、英语、物理、语文、化学、生物、历史、地理、政治、专业课等11个学科，'
        '模型在验证集上达到90.32%的准确率。',
        custom_style
    ))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('4.3 大模型复习建议', styles['Heading3']))
    elements.append(Paragraph(
        '支持多种大模型提供商：DeepSeek、GLM-4、MiniMax和Ollama（本地部署）。用户可在设置页面配置API Key，'
        '配置信息持久化存储到数据库。',
        custom_style
    ))
    elements.append(Paragraph(
        '复习建议生成流程：',
        custom_style
    ))
    elements.append(Paragraph(
        '1. 收集错题信息（学科、题型、错误类型、难度、关键词、题目内容）',
        custom_style
    ))
    elements.append(Paragraph(
        '2. 构建个性化Prompt，引导大模型生成针对性建议',
        custom_style
    ))
    elements.append(Paragraph(
        '3. 调用API获取Markdown格式的复习建议',
        custom_style
    ))
    elements.append(Paragraph(
        '4. 使用Python Markdown库将Markdown转换为HTML，美化显示',
        custom_style
    ))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('4.4 题型自动分类', styles['Heading3']))
    elements.append(Paragraph(
        '基于规则匹配自动识别题型，支持8种题型：选择题、填空题、判断题、简答题、计算题、证明题、应用题、其他。',
        custom_style
    ))
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>五、开发环境与运行指南</b>', styles['Heading2']))
    
    elements.append(Paragraph('5.1 环境要求', styles['Heading3']))
    elements.append(Paragraph('• 操作系统：Windows 10/11', custom_style))
    elements.append(Paragraph('• Python版本：3.8及以上', custom_style))
    elements.append(Paragraph('• 浏览器：Chrome、Edge等现代浏览器', custom_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('5.2 安装步骤', styles['Heading3']))
    elements.append(Paragraph('1. 克隆项目代码：', custom_style))
    elements.append(Paragraph('   git clone <仓库地址>', custom_style))
    elements.append(Paragraph('2. 安装依赖：', custom_style))
    elements.append(Paragraph('   pip install -r requirements.txt', custom_style))
    elements.append(Paragraph('3. 如需使用机器学习功能，安装额外依赖：', custom_style))
    elements.append(Paragraph('   pip install torch transformers scikit-learn', custom_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('5.3 启动方式', styles['Heading3']))
    elements.append(Paragraph('方式一：直接运行（开发模式）', custom_style))
    elements.append(Paragraph('   python app.py', custom_style))
    elements.append(Paragraph('方式二：使用启动脚本', custom_style))
    elements.append(Paragraph('   start.bat', custom_style))
    elements.append(Paragraph('方式三：使用Gunicorn（生产模式）', custom_style))
    elements.append(Paragraph('   gunicorn -w 4 -b 127.0.0.1:5000 app:app', custom_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('5.4 访问地址', styles['Heading3']))
    elements.append(Paragraph('• 本地访问：http://127.0.0.1:5000', custom_style))
    elements.append(Paragraph('• 外部访问：http://服务器IP:5000', custom_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('5.5 大模型配置', styles['Heading3']))
    elements.append(Paragraph('1. 登录系统后，点击右上角用户菜单 → 设置', custom_style))
    elements.append(Paragraph('2. 选择大模型提供商（DeepSeek/GLM/MiniMax/Ollama）', custom_style))
    elements.append(Paragraph('3. 填写API Key（Ollama本地部署无需API Key）', custom_style))
    elements.append(Paragraph('4. 保存配置即可使用AI复习建议功能', custom_style))
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>六、借鉴资源及个人贡献说明</b>', styles['Heading2']))
    
    elements.append(Paragraph('6.1 借鉴资源', styles['Heading3']))
    elements.append(Paragraph('• PaddleOCR官方文档：https://github.com/PaddlePaddle/PaddleOCR', custom_style))
    elements.append(Paragraph('• HuggingFace Transformers：https://huggingface.co/docs/transformers', custom_style))
    elements.append(Paragraph('• Flask官方文档：https://flask.palletsprojects.com', custom_style))
    elements.append(Paragraph('• Bootstrap官方文档：https://getbootstrap.com', custom_style))
    elements.append(Paragraph('• DeepSeek API文档：https://platform.deepseek.com/docs', custom_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph('6.2 个人贡献说明', styles['Heading3']))
    elements.append(Paragraph(
        '本人独立完成了AI拍照错题本项目的全部开发工作，包括：',
        custom_style
    ))
    elements.append(Paragraph('• 项目架构设计与技术选型', custom_style))
    elements.append(Paragraph('• 用户认证系统实现（注册、登录、SHA256加密）', custom_style))
    elements.append(Paragraph('• OCR引擎集成与错误处理', custom_style))
    elements.append(Paragraph('• 机器学习学科分类模型训练与集成', custom_style))
    elements.append(Paragraph('• 大模型API对接与配置管理', custom_style))
    elements.append(Paragraph('• 前端页面开发与美化', custom_style))
    elements.append(Paragraph('• 数据库设计与实现', custom_style))
    elements.append(Paragraph('• 统计分析图表实现', custom_style))
    elements.append(Paragraph('• 项目文档编写', custom_style))
    elements.append(Spacer(1, 20))
    
    elements.append(Paragraph('<b>附录：项目文件结构</b>', styles['Heading2']))
    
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
    file_table = Table(file_structure, colWidths=[6*cm, 11*cm])
    file_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('FONTNAME', (0,0), (-1,0), 'SimHei'),
        ('FONTNAME', (0,1), (-1,-1), 'MicrosoftYaHei'),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ]))
    elements.append(file_table)
    
    doc.build(elements)
    print('项目说明文档.pdf 已生成！')

if __name__ == '__main__':
    generate_pdf()
