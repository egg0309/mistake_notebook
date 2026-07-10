import hashlib
import re
from models import add_user, get_user_by_username, add_history

def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def validate_username(username):
    if not username:
        return False, '用户名不能为空'
    if len(username) < 3 or len(username) > 20:
        return False, '用户名长度需在3-20个字符之间'
    if not re.match('^[a-zA-Z0-9_]+$', username):
        return False, '用户名只能包含字母、数字和下划线'
    return True, ''

def validate_password(password):
    if not password:
        return False, '密码不能为空'
    if len(password) < 6:
        return False, '密码长度至少为6个字符'
    return True, ''

def register_user(username, password):
    valid, msg = validate_username(username)
    if not valid:
        return False, msg
    
    valid, msg = validate_password(password)
    if not valid:
        return False, msg
    
    password_hash = hash_password(password)
    user_id = add_user(username, password_hash)
    
    if user_id:
        return True, '注册成功'
    else:
        return False, '用户名已存在'

def login_user(username, password):
    user = get_user_by_username(username)
    if not user:
        return False, '用户名或密码错误'
    
    password_hash = hash_password(password)
    if user['password_hash'] == password_hash:
        add_history(user['id'], '登录', f'用户 {username} 登录成功')
        return True, user
    else:
        return False, '用户名或密码错误'