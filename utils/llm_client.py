"""
LLM客户端模块
支持OpenAI标准接口和Ollama本地接口的流式请求
"""

import os
import json
import requests
from typing import Iterator, Dict, Any, Optional
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class LLMClient:
    """LLM客户端类，支持多种模型接口"""
    
    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.openai_base_url = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
        self.ollama_base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
        self.default_model = os.getenv('DEFAULT_MODEL', 'gpt-3.5-turbo')
        
        # 初始化OpenAI客户端
        if self.openai_api_key:
            self.openai_client = OpenAI(
                api_key=self.openai_api_key,
                base_url=self.openai_base_url
            )
        else:
            self.openai_client = None
    
    def get_available_models(self) -> list:
        """获取可用的模型列表"""
        available_models = []
        
        # 从环境变量获取模型列表
        models_str = os.getenv('AVAILABLE_MODELS', 'gpt-3.5-turbo,gpt-4')
        if models_str:
            available_models.extend([model.strip() for model in models_str.split(',')])
        
        # 检查Ollama模型
        try:
            response = requests.get(f"{self.ollama_base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                ollama_models = response.json().get('models', [])
                available_models.extend([model['name'] for model in ollama_models])
        except Exception:
            pass  # Ollama未运行或不可用
        
        return list(set(available_models))  # 去重
    
    def stream_chat(self, messages: list, model: str = None, temperature: float = 0.7, 
                   max_tokens: int = 2000, system_prompt: str = None) -> Iterator[str]:
        """
        流式聊天接口
        
        Args:
            messages: 消息列表，格式为 [{'role': 'user', 'content': '消息内容'}]
            model: 模型名称
            temperature: 温度参数
            max_tokens: 最大token数
            system_prompt: 系统提示词
            
        Yields:
            str: 流式返回的内容片段
        """
        if not model:
            model = self.default_model
        
        # 如果提供了系统提示词，添加到消息列表开头
        if system_prompt:
            # 特殊处理DeepSeek模型 - 将系统消息转换为用户消息
            if 'deepseek' in model.lower():
                # DeepSeek可能更好地处理系统提示词作为第一条用户消息
                system_message = {
                    'role': 'user', 
                    'content': f"系统设定：{system_prompt}\n\n请基于以上设定回答后续问题。"
                }
                messages = [system_message] + messages
            else:
                # 标准OpenAI格式
                messages = [{'role': 'system', 'content': system_prompt}] + messages
        
        # 判断使用哪个接口
        # 支持OpenAI格式API的模型（包括DeepSeek等）
        if (model.startswith('gpt-') or model.startswith('text-') or 
            'deepseek' in model.lower() or 'claude' in model.lower()):
            # OpenAI兼容接口
            if not self.openai_client:
                yield "错误：未配置OpenAI API密钥"
                return
            
            try:
                response = self.openai_client.chat.completions.create(
                    model=model,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    stream=True
                )
                
                for chunk in response:
                    if chunk.choices[0].delta.content:
                        yield chunk.choices[0].delta.content
                        
            except Exception as e:
                yield f"API错误：{str(e)}"
        
        else:
            # Ollama接口
            try:
                ollama_messages = messages.copy()
                payload = {
                    "model": model,
                    "messages": ollama_messages,
                    "stream": True,
                    "options": {
                        "temperature": temperature,
                        "num_predict": max_tokens
                    }
                }
                
                response = requests.post(
                    f"{self.ollama_base_url}/api/chat",
                    json=payload,
                    stream=True,
                    timeout=60
                )
                
                if response.status_code != 200:
                    yield f"Ollama API错误：HTTP {response.status_code}"
                    return
                
                for line in response.iter_lines():
                    if line:
                        try:
                            data = json.loads(line.decode('utf-8'))
                            if 'message' in data and 'content' in data['message']:
                                yield data['message']['content']
                            if data.get('done', False):
                                break
                        except json.JSONDecodeError:
                            continue
                            
            except Exception as e:
                yield f"Ollama API错误：{str(e)}"


# 全局LLM客户端实例
llm_client = LLMClient()