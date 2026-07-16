# 🤖 AI对话助手 - Streamlit版

一个基于Streamlit开发的简约风格AI对话应用，支持多种大语言模型，提供智能体管理和会话管理功能。

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ 功能特色

- **🎨 简约设计**: 仿Spring Letter风格的侧边栏界面
- **🤖 多模型支持**: 支持DeepSeek、OpenAI、Ollama等多种模型
- **💬 智能体管理**: 创建、保存、切换不同的AI角色设定
- **📚 会话管理**: 多会话支持，历史记录本地保存
- **⚡ 流式响应**: 实时显示AI回复内容
- **🔒 本地存储**: 所有数据保存在本地，保护隐私
- **📱 响应式设计**: 适配不同屏幕尺寸

## 🚀 快速开始

### 1. 克隆项目
```bash
git clone https://github.com/your-username/ai-chat-assistant.git
cd ai-chat-assistant
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 配置API密钥
```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填写您的API密钥
# 使用 DeepSeek (推荐)
nano .env
```

### 4. 运行应用
```bash
python3 -m streamlit run app.py
```

应用将在浏览器中打开：http://localhost:8501

## 🔑 API配置指南

### DeepSeek 配置 (推荐)
1. 访问 [DeepSeek平台](https://platform.deepseek.com/)
2. 注册账号并获取API密钥
3. 在 `.env` 文件中填写：
```
OPENAI_API_KEY=your_deepseek_api_key_here
OPENAI_BASE_URL=https://api.deepseek.com/v1
DEFAULT_MODEL=deepseek-chat
```

### OpenAI 配置
1. 访问 [OpenAI平台](https://platform.openai.com/)
2. 获取API密钥
3. 在 `.env` 文件中填写：
```
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
DEFAULT_MODEL=gpt-3.5-turbo
```

### Ollama 本地配置 (可选)
1. 安装 [Ollama](https://ollama.ai/)
2. 下载模型：`ollama pull llama2`
3. 在 `.env` 文件中配置：
```
OLLAMA_BASE_URL=http://localhost:11434
AVAILABLE_MODELS=llama2,llama3
```

## 📖 使用说明

### 🤖 智能体管理
- **创建智能体**: 点击"➕ 创建智能体"，设置名称和系统提示词
- **选择智能体**: 点击"📋 选择智能体"，从列表中选择已保存的智能体
- **删除智能体**: 在选择界面点击"🗑️ 删除"按钮

### 💬 会话管理
- **新建对话**: 点击"➕ 新建对话"创建新的聊天会话
- **切换会话**: 在侧边栏点击历史会话名称切换
- **重命名会话**: 点击会话旁边的"✏️"按钮
- **删除会话**: 点击会话旁边的"🗑️"按钮

### ⚙️ 设置选项
- **主题切换**: 支持浅色/深色主题
- **清除缓存**: 一键清除所有本地数据
- **模型信息**: 查看当前使用的模型信息

## 🏗️ 项目结构

```
ai-chat-assistant/
├── app.py                    # 主应用文件
├── requirements.txt          # Python依赖
├── .env.example              # 环境变量模板
├── README.md                 # 项目文档
├── utils/                    # 工具模块
│   ├── __init__.py
│   ├── llm_client.py        # LLM客户端
│   └── storage_utils.py     # 存储管理
└── storage/                  # 本地数据存储
    ├── conversations.json     # 会话数据
    └── prompts.json          # 智能体数据
```

## 🔧 环境变量配置

详细的配置选项请参考 `.env.example` 文件：

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `OPENAI_API_KEY` | API密钥 | 必填 |
| `OPENAI_BASE_URL` | API基础地址 | https://api.deepseek.com/v1 |
| `DEFAULT_MODEL` | 默认模型 | deepseek-chat |
| `AVAILABLE_MODELS` | 可用模型列表 | deepseek-chat,deepseek-coder |
| `OLLAMA_BASE_URL` | Ollama服务地址 | http://localhost:11434 |

## 🐛 常见问题

### Q: 应用启动失败怎么办？
A: 检查是否正确安装了依赖：`pip install -r requirements.txt`

### Q: API连接失败？
A: 确认API密钥是否正确填写，网络连接是否正常

### Q: 智能体设置不生效？
A: 检查是否正确应用了智能体，系统提示词是否保存成功

### Q: 如何备份数据？
A: 备份 `storage/` 文件夹中的所有JSON文件

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork 本项目
2. 创建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

## 📝 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## ⭐ 支持项目

如果这个项目对您有帮助，请给它一个星标！

## 📞 联系方式

- 项目Issues: [GitHub Issues](https://github.com/your-username/ai-chat-assistant/issues)

---

**🎉 祝您使用愉快！**