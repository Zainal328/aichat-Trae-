# 🚀 快速开始指南

本指南将帮助您在5分钟内快速启动AI对话助手。

## 📦 步骤1：获取项目

### 方式A：GitHub克隆（推荐）
```bash
git clone https://github.com/your-username/ai-chat-assistant.git
cd ai-chat-assistant
```

### 方式B：下载压缩包
1. 点击GitHub页面的 "Code" → "Download ZIP"
2. 解压到您喜欢的目录
3. 进入项目目录

## ⚙️ 步骤2：安装依赖

确保您已安装Python 3.8+，然后运行：
```bash
pip install -r requirements.txt
```

如果遇到权限问题，尝试：
```bash
pip install --user -r requirements.txt
```

## 🔑 步骤3：获取API密钥

### 推荐：DeepSeek（免费额度充足）
1. 访问 [DeepSeek官网](https://platform.deepseek.com/)
2. 注册账号
3. 进入API管理页面
4. 创建API密钥
5. 复制密钥备用

### 备选：OpenAI
1. 访问 [OpenAI平台](https://platform.openai.com/)
2. 注册账号
3. 进入API Keys页面
4. 创建新的API密钥

## 📝 步骤4：配置API

### 4.1 复制环境模板
```bash
# Linux/Mac
cp .env.example .env

# Windows
copy .env.example .env
```

### 4.2 编辑配置文件

#### 使用DeepSeek（推荐）
编辑 `.env` 文件，填入您的密钥：
```
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_BASE_URL=https://api.deepseek.com/v1
DEFAULT_MODEL=deepseek-chat
```

#### 使用OpenAI
```
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
DEFAULT_MODEL=gpt-3.5-turbo
```

### 4.3 保存文件
- 确保删除所有的 `#` 注释行
- 确保没有多余的空格
- 保存并关闭编辑器

## 🚀 步骤5：启动应用

```bash
python3 -m streamlit run app.py
```

应用将自动在浏览器中打开：http://localhost:8501

如果端口被占用，可以指定其他端口：
```bash
python3 -m streamlit run app.py --server.port 8502
```

## 🎯 步骤6：开始使用

### 创建您的第一个智能体
1. 点击侧边栏的"➕ 创建智能体"
2. 输入名称，例如："代码助手"
3. 设置系统提示词，例如：
   ```
   你是一个专业的编程助手，擅长Python、JavaScript等语言。
   请提供清晰、准确的代码建议和解释。
   ```
4. 点击"保存"

### 开始对话
1. 点击"📋 选择智能体"，选择您创建的智能体
2. 在主界面输入框中输入问题
3. 按Enter或点击发送按钮

## ✅ 验证安装成功

问AI："你是谁？"
- 如果AI按照您设定的角色回答，说明配置成功
- 如果回答很通用，检查智能体是否正确应用

## 🆘 常见问题快速解决

### ❌ "Module not found" 错误
```bash
# 重新安装依赖
pip install --upgrade -r requirements.txt
```

### ❌ "API错误" 或 "连接失败"
1. 检查网络连接
2. 确认API密钥正确
3. 检查 `.env` 文件格式
4. 查看终端错误信息

### ❌ 端口被占用
```bash
# 使用其他端口
python3 -m streamlit run app.py --server.port 8503
```

### ❌ 智能体不生效
1. 确认已选择智能体
2. 检查系统提示词是否保存
3. 重启应用试试

## 📞 获取帮助

- 📖 查看完整的 [README.md](README.md)
- 🐛 提交 [Issue](https://github.com/your-username/ai-chat-assistant/issues)
- 💬 加入讨论

---

**🎉 恭喜！您已成功启动AI对话助手！**

接下来可以：
- 探索更多智能体设定
- 尝试不同的模型
- 自定义界面主题
- 分享您的使用体验