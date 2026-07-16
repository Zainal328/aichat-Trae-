# 贡献指南

感谢您对AI对话助手项目的关注！我们欢迎各种形式的贡献。

## 🚀 如何贡献

### 1. Fork 项目
点击GitHub页面右上角的 "Fork" 按钮

### 2. 克隆您的Fork
```bash
git clone https://github.com/your-username/ai-chat-assistant.git
cd ai-chat-assistant
```

### 3. 创建功能分支
```bash
git checkout -b feature/AmazingFeature
# 或
git checkout -b fix/BugFix
```

### 4. 进行更改
- 确保您的代码符合项目风格
- 添加必要的注释
- 更新相关文档

### 5. 测试您的更改
```bash
# 运行应用确保正常工作
python3 -m streamlit run app.py
```

### 6. 提交更改
```bash
git add .
git commit -m "Add: 描述您的更改"
git push origin feature/AmazingFeature
```

### 7. 创建Pull Request
在GitHub上创建Pull Request，描述您的更改

## 📋 贡献类型

### 🐛 错误修复
- 描述清楚问题的复现步骤
- 提供修复方案
- 测试修复是否有效

### ✨ 新功能
- 先创建Issue讨论新功能
- 确保新功能符合项目目标
- 提供使用示例

### 📚 文档改进
- 修复拼写错误
- 改进说明清晰度
- 添加缺失的文档

### 🎨 UI/UX改进
- 保持简约设计风格
- 确保响应式布局
- 测试不同屏幕尺寸

## 📝 提交规范

### 提交信息格式
```
类型: 简短描述

详细说明（可选）

Fixes #123
```

### 提交类型
- `Add:` 添加新功能
- `Fix:` 修复错误
- `Update:` 更新现有功能
- `Docs:` 文档更改
- `Style:` 代码格式更改
- `Refactor:` 代码重构
- `Test:` 测试相关
- `Chore:` 构建过程或辅助工具的变动

## 🎯 开发指南

### 代码风格
- 使用清晰的变量命名
- 添加必要的注释
- 保持函数简洁
- 遵循Python PEP 8规范

### 文件结构
- `app.py`: 主应用逻辑
- `utils/`: 工具模块
- `storage/`: 数据存储
- 保持模块化设计

### 测试建议
- 测试不同模型的兼容性
- 验证智能体功能
- 检查会话管理
- 测试错误处理

## 💬 沟通方式

- 📧 **Issues**: 报告错误和请求功能
- 💬 **Discussions**: 讨论项目发展方向
- 📧 **Email**: 重要事项联系

## 🎉 感谢

感谢所有贡献者！您的每一份贡献都让这个项目变得更好。

---

**让我们一起构建更好的AI对话助手！** 🚀