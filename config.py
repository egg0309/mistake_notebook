import os
import secrets

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = secrets.token_hex(16)

SQLITE_DB_PATH = os.path.join(BASE_DIR, 'data', 'mistakes.db')

UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

MAX_CONTENT_LENGTH = 16 * 1024 * 1024

DEEPSEEK_API_KEY = os.environ.get('DEEPSEEK_API_KEY', '')
DEEPSEEK_API_URL = 'https://api.deepseek.com/v1/chat/completions'

SUBJECTS = ['数学', '英语', '专业课', '物理', '语文', '化学', '生物', '历史', '地理', '政治', '其他']
ERROR_TYPES = ['计算错误', '概念不清', '审题失误', '方法不当', '其他']
DIFFICULTY_LEVELS = ['简单', '中等', '困难']
QUESTION_TYPES = ['选择题', '填空题', '判断题', '简答题', '计算题', '证明题', '应用题', '其他']

LLM_PROVIDERS = [
    {'id': 'deepseek', 'name': 'DeepSeek', 'api_url': 'https://api.deepseek.com/v1/chat/completions'},
    {'id': 'glm', 'name': 'GLM-4', 'api_url': 'https://open.bigmodel.cn/api/paas/v4/chat/completions'},
    {'id': 'minimax', 'name': 'MiniMax', 'api_url': 'https://api.minimax.chat/v1/text/chatcompletion'},
    {'id': 'ollama', 'name': 'Ollama (本地)', 'api_url': 'http://localhost:11434/api/chat'}
]

DEEPSEEK_API_KEY = os.environ.get('DEEPSEEK_API_KEY', '')
GLM_API_KEY = os.environ.get('GLM_API_KEY', '')
MINIMAX_API_KEY = os.environ.get('MINIMAX_API_KEY', '')