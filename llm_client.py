import requests
import json
import os
import markdown
from config import LLM_PROVIDERS

class LLMClient:
    def __init__(self):
        self.provider_id = 'deepseek'
        self.api_key = os.environ.get('DEEPSEEK_API_KEY', '')
        self.model_name = 'deepseek-chat'
        self.api_url = 'https://api.deepseek.com/v1/chat/completions'
        
    def set_provider(self, provider_id, api_key, model_name=''):
        self.provider_id = provider_id
        
        for provider in LLM_PROVIDERS:
            if provider['id'] == provider_id:
                self.api_url = provider['api_url']
                break
        
        self.api_key = api_key
        
        if model_name:
            self.model_name = model_name
        else:
            model_map = {
                'deepseek': 'deepseek-chat',
                'glm': 'glm-4',
                'minimax': 'abab6.5-chat',
                'ollama': 'qwen2:7b'
            }
            self.model_name = model_map.get(provider_id, 'deepseek-chat')
    
    def generate_review_suggestion(self, mistake_data):
        if not self.api_key and self.provider_id != 'ollama':
            return '请在设置页面配置LLM API Key以启用AI复习建议功能'
        
        prompt = f'''
你是一个专业的学习助手，请根据以下错题信息生成个性化的复习建议：

错题信息：
- 学科：{mistake_data.get('subject', '未知')}
- 题型：{mistake_data.get('question_type', '未知')}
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
            'Content-Type': 'application/json'
        }
        
        if self.provider_id == 'ollama':
            payload = {
                'model': self.model_name,
                'messages': [
                    {'role': 'user', 'content': prompt}
                ],
                'stream': False
            }
        elif self.provider_id == 'glm':
            headers['Authorization'] = f'Bearer {self.api_key}'
            payload = {
                'model': self.model_name,
                'messages': [
                    {'role': 'user', 'content': prompt}
                ],
                'temperature': 0.7,
                'max_tokens': 1000
            }
        elif self.provider_id == 'minimax':
            headers['Authorization'] = f'Bearer {self.api_key}'
            headers['Content-Type'] = 'application/json'
            payload = {
                'model': self.model_name,
                'messages': [
                    {'role': 'user', 'content': prompt}
                ],
                'temperature': 0.7,
                'max_tokens': 1000
            }
        else:
            headers['Authorization'] = f'Bearer {self.api_key}'
            payload = {
                'model': self.model_name,
                'messages': [
                    {'role': 'system', 'content': '你是一个专业的学习助手，擅长分析错题并给出详细的复习建议。'},
                    {'role': 'user', 'content': prompt}
                ],
                'temperature': 0.7,
                'max_tokens': 1000
            }
        
        try:
            print(f"=== LLM API Request ===")
            print(f"Provider: {self.provider_id}")
            print(f"URL: {self.api_url}")
            print(f"API Key: {'***' if self.api_key else 'NONE'}")
            print(f"Model: {self.model_name}")
            print(f"Payload length: {len(json.dumps(payload))}")
            print(f"Payload (first 500 chars): {json.dumps(payload)[:500]}...")
            
            response = requests.post(self.api_url, headers=headers, json=payload, timeout=60)
            
            print(f"Response status: {response.status_code}")
            print(f"Response headers: {dict(response.headers) if len(response.headers) < 10 else 'Too many headers'}")
            
            if response.status_code != 200:
                try:
                    error_detail = response.json()
                    error_msg = error_detail.get('error', {}).get('message', str(error_detail))
                    print(f"Error detail: {error_detail}")
                except:
                    error_msg = response.text[:500]
                    print(f"Error text: {error_msg}")
                return f'API请求失败 [{response.status_code}]: {error_msg}'
            
            result = response.json()
            
            content = ''
            if self.provider_id == 'ollama':
                if 'message' in result and 'content' in result['message']:
                    content = result['message']['content']
            elif 'choices' in result and result['choices']:
                content = result['choices'][0]['message']['content']
            
            if not content:
                return 'AI生成失败，请稍后重试'
            
            return markdown.markdown(content, extensions=['extra'])
        except requests.exceptions.RequestException as e:
            return f'API请求失败: {str(e)}'
        except json.JSONDecodeError:
            return 'API响应解析失败'

llm_client = LLMClient()