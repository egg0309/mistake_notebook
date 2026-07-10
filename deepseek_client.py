import requests
import json
from config import DEEPSEEK_API_KEY, DEEPSEEK_API_URL

class DeepSeekClient:
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.api_url = DEEPSEEK_API_URL
    
    def generate_review_suggestion(self, mistake_data):
        if not self.api_key:
            return '请配置DeepSeek API Key以启用AI复习建议功能'
        
        prompt = f'''
你是一个专业的学习助手，请根据以下错题信息生成个性化的复习建议：

错题信息：
- 学科：{mistake_data.get('subject', '未知')}
- 错误类型：{mistake_data.get('error_type', '未知')}
- 难度：{mistake_data.get('difficulty', '未知')}
- 关键词：{mistake_data.get('keywords', '无')}
- 题目内容：{mistake_data.get('ocr_text', '无')}

请生成一份详细的复习建议，包括：
1. 知识点回顾：该题涉及的核心知识点
2. 错误分析：可能出错的原因
3. 复习计划：针对该知识点的学习建议和练习方法
4. 拓展建议：推荐相关的学习资源或练习方向

请用中文回复，语气友好且专业。
'''
        
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}'
        }
        
        payload = {
            'model': 'deepseek-chat',
            'messages': [
                {'role': 'user', 'content': prompt}
            ],
            'temperature': 0.7,
            'max_tokens': 1000
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()
            
            if 'choices' in result and result['choices']:
                return result['choices'][0]['message']['content']
            
            return 'AI生成失败，请稍后重试'
        except requests.exceptions.RequestException as e:
            return f'API请求失败: {str(e)}'
        except json.JSONDecodeError:
            return 'API响应解析失败'

deepseek_client = DeepSeekClient()