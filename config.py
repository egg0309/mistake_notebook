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

SUBJECTS = ['数学', '英语', '专业课', '物理', '语文', '其他']
ERROR_TYPES = ['计算错误', '概念不清', '审题失误', '方法不当', '其他']
DIFFICULTY_LEVELS = ['简单', '中等', '困难']