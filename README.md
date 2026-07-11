# AI拍照错题本

基于Python Flask + PaddleOCR开发的智能学习辅助Web应用，帮助学生高效管理错题，通过人工智能技术实现错题的自动识别、分类和分析，提供个性化的复习建议。

## 功能特性

- **用户认证系统**：支持注册、登录、退出，采用SHA256加密存储密码
- **拍照上传**：支持图片上传，自动进行OCR文字识别（PaddleOCR/EasyOCR双引擎）
- **AI智能分析**：自动识别学科、题型、难度、关键词等信息
- **错题管理**：支持错题的增删改查、筛选和分类
- **统计分析**：提供学科分布、错误类型、趋势图表等数据可视化
- **AI复习建议**：基于大模型（DeepSeek/GLM/MiniMax/Ollama）生成个性化复习建议
- **数据导出**：支持CSV格式导出错题数据

## 技术栈

### 核心框架
- Flask 2.3.3 - Web应用框架
- Flask-Session 0.5.0 - 会话管理
- SQLite3 - 轻量级数据库
- Bootstrap 5.3.0 - 前端UI框架
- Chart.js - 数据可视化图表库

### AI技术
- PaddleOCR 3.0.0 - 百度开源OCR引擎
- EasyOCR - 备选OCR引擎
- BERT-base-chinese - 预训练中文BERT模型（学科分类）
- PyTorch - 深度学习框架
- DeepSeek API - 云端大语言模型
- jieba 0.42.1 - 中文分词

## 快速开始

### 环境要求
- Python 3.8+
- Windows 10/11

### 安装步骤
```bash
# 克隆项目
git clone https://github.com/egg0309/mistake_notebook.git
cd mistake_notebook

# 安装依赖
pip install -r requirements.txt

# 如需使用机器学习功能
pip install torch transformers scikit-learn
```

### 启动服务
```bash
# 开发模式
python app.py

# 或使用启动脚本
start.bat
```

### 访问地址
- 本地：http://127.0.0.1:5000

## 项目结构
```
mistake_notebook/
├── app.py              # Flask主程序
├── auth.py             # 用户认证模块
├── models.py           # 数据库操作模块
├── analyzer.py         # AI分析模块
├── ocr_engine.py       # OCR引擎封装
├── llm_client.py       # 大模型客户端
├── config.py           # 配置文件
├── train_model.py      # ML模型训练脚本
├── requirements.txt    # 依赖列表
├── start.bat           # 启动脚本
├── data/
│   └── train_data.py   # 训练数据生成
├── templates/          # HTML模板
├── static/
│   ├── css/            # CSS样式
│   └── js/             # JavaScript脚本
└── uploads/            # 上传图片存储
```

## 大模型配置

1. 登录系统后，点击右上角用户菜单 → 设置
2. 选择大模型提供商（DeepSeek/GLM/MiniMax/Ollama）
3. 填写API Key（Ollama本地部署无需API Key）
4. 保存配置即可使用AI复习建议功能

## 机器学习

学科分类采用ML+规则的混合架构：
- 使用BERT-base-chinese预训练模型进行推理
- 置信度高于60%时使用机器学习结果
- 否则回退到规则匹配方法
- 训练数据：155条各学科错题样本，验证准确率90.32%

## 许可证

MIT License
