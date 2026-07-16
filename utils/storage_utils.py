"""
JSON持久化存储工具模块
用于管理聊天记录、提示词模板等数据的本地存储
"""

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime
import uuid


class StorageManager:
    """存储管理器类"""
    
    def __init__(self, storage_dir: str = "storage"):
        """
        初始化存储管理器
        
        Args:
            storage_dir: 存储目录路径
        """
        self.storage_dir = storage_dir
        self.prompts_file = os.path.join(storage_dir, "prompts.json")
        self.conversations_file = os.path.join(storage_dir, "conversations.json")
        
        # 确保存储目录存在
        os.makedirs(storage_dir, exist_ok=True)
        
        # 初始化默认文件
        self._init_default_files()
    
    def _init_default_files(self):
        """初始化默认的存储文件"""
        # 初始化提示词文件
        if not os.path.exists(self.prompts_file):
            default_prompts = {
                "default": {
                    "name": "默认助手",
                    "system_prompt": "你是一个有用的AI助手，请友好地回答用户的问题。",
                    "created_at": datetime.now().isoformat()
                }
            }
            self._write_json(self.prompts_file, default_prompts)
        
        # 初始化对话文件
        if not os.path.exists(self.conversations_file):
            default_conversation = {
                "current_session_id": None,
                "sessions": {}
            }
            self._write_json(self.conversations_file, default_conversation)
    
    def _read_json(self, file_path: str) -> Dict:
        """读取JSON文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _write_json(self, file_path: str, data: Dict):
        """写入JSON文件"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"写入文件失败 {file_path}: {e}")
            return False
    
    # 提示词模板相关方法
    def get_prompt_templates(self) -> Dict[str, Dict]:
        """获取所有提示词模板"""
        return self._read_json(self.prompts_file)
    
    def get_prompt_template(self, template_id: str) -> Optional[Dict]:
        """获取指定提示词模板"""
        templates = self.get_prompt_templates()
        return templates.get(template_id)
    
    def save_prompt_template(self, template_id: str, name: str, system_prompt: str) -> bool:
        """保存提示词模板"""
        templates = self.get_prompt_templates()
        templates[template_id] = {
            "name": name,
            "system_prompt": system_prompt,
            "created_at": datetime.now().isoformat()
        }
        return self._write_json(self.prompts_file, templates)
    
    def delete_prompt_template(self, template_id: str) -> bool:
        """删除提示词模板"""
        templates = self.get_prompt_templates()
        if template_id in templates and template_id != "default":
            del templates[template_id]
            return self._write_json(self.prompts_file, templates)
        return False
    
    # 会话相关方法
    def get_conversations(self) -> Dict:
        """获取所有会话数据"""
        return self._read_json(self.conversations_file)
    
    def get_current_session_id(self) -> Optional[str]:
        """获取当前会话ID"""
        conversations = self.get_conversations()
        return conversations.get("current_session_id")
    
    def set_current_session(self, session_id: str) -> bool:
        """设置当前会话"""
        conversations = self.get_conversations()
        conversations["current_session_id"] = session_id
        return self._write_json(self.conversations_file, conversations)
    
    def get_session(self, session_id: str) -> Optional[Dict]:
        """获取指定会话"""
        conversations = self.get_conversations()
        return conversations.get("sessions", {}).get(session_id)
    
    def create_session(self, name: str = None) -> str:
        """创建新会话"""
        session_id = str(uuid.uuid4())
        if not name:
            name = f"对话 {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        conversations = self.get_conversations()
        conversations["sessions"][session_id] = {
            "id": session_id,
            "name": name,
            "messages": [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        conversations["current_session_id"] = session_id
        
        self._write_json(self.conversations_file, conversations)
        return session_id
    
    def add_message(self, session_id: str, role: str, content: str) -> bool:
        """添加消息到会话"""
        conversations = self.get_conversations()
        if session_id not in conversations.get("sessions", {}):
            return False
        
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        }
        
        conversations["sessions"][session_id]["messages"].append(message)
        conversations["sessions"][session_id]["updated_at"] = datetime.now().isoformat()
        
        return self._write_json(self.conversations_file, conversations)
    
    def clear_session(self, session_id: str) -> bool:
        """清空指定会话的消息"""
        conversations = self.get_conversations()
        if session_id in conversations.get("sessions", {}):
            conversations["sessions"][session_id]["messages"] = []
            conversations["sessions"][session_id]["updated_at"] = datetime.now().isoformat()
            return self._write_json(self.conversations_file, conversations)
        return False
    
    def rename_session(self, session_id: str, new_name: str) -> bool:
        """重命名会话"""
        conversations = self.get_conversations()
        if session_id in conversations.get("sessions", {}):
            conversations["sessions"][session_id]["name"] = new_name
            conversations["sessions"][session_id]["updated_at"] = datetime.now().isoformat()
            return self._write_json(self.conversations_file, conversations)
        return False
    
    def delete_session(self, session_id: str) -> bool:
        """删除指定会话"""
        conversations = self.get_conversations()
        if session_id in conversations.get("sessions", {}):
            del conversations["sessions"][session_id]
            # 如果删除的是当前会话，重置当前会话
            if conversations.get("current_session_id") == session_id:
                conversations["current_session_id"] = None
            return self._write_json(self.conversations_file, conversations)
        return False
    
    def clear_all_sessions(self) -> bool:
        """清空所有会话"""
        conversations = {
            "current_session_id": None,
            "sessions": {}
        }
        return self._write_json(self.conversations_file, conversations)
    
    def clear_all_data(self) -> bool:
        """清除所有本地数据"""
        # 重置提示词文件
        default_prompts = {
            "default": {
                "name": "默认助手",
                "system_prompt": "你是一个有用的AI助手，请友好地回答用户的问题。",
                "created_at": datetime.now().isoformat()
            }
        }
        
        # 重置对话文件
        default_conversations = {
            "current_session_id": None,
            "sessions": {}
        }
        
        success1 = self._write_json(self.prompts_file, default_prompts)
        success2 = self._write_json(self.conversations_file, default_conversations)
        
        return success1 and success2


# 全局存储管理器实例
storage_manager = StorageManager()