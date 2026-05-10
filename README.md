
# Claude Code + Qwen Agent Workflow

一个用于 Claude Code / Cursor / Cline 的多模型 AI Agent 示例项目。

## 功能

- 使用 OpenAI Compatible API 接入阿里通义千问
- 支持 Claude Code / Cursor 工作流
- 支持多轮上下文
- 可扩展为多 Agent 架构
- 支持代码分析与自动生成

## 环境要求

- Python 3.10+
- OpenAI SDK

## 安装

```bash
pip install -r requirements.txt
```

## 配置环境变量

创建 `.env` 文件：

```env
DASHSCOPE_API_KEY=你的阿里云百炼API_KEY
```

## 运行

```bash
python main.py
```

## 项目结构

```txt
claude-code-qwen-agent/
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## 示例能力

- AI 代码解释
- Bug 修复建议
- Prompt 工作流
- 自动代码生成
- Agent 开发实验

## API

本项目使用阿里云 DashScope OpenAI Compatible API：

https://dashscope.aliyun.com/compatible-mode

