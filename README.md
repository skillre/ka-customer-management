---
title: KA大客户经营多体智能协作系统
emoji: 🎯
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
license: mit
---

# KA大客户经营多体智能协作系统

纯云端、零部署成本、原生多 Agent 驱动的智能业务管理系统。

## 快速开始

本项目采用 **100% Serverless 架构**，所有开发和运行均在云端完成，禁止本地部署。

### 前置条件

1. [Hugging Face](https://huggingface.co) 账号
2. [Supabase](https://supabase.com) 项目
3. OpenAI 或 NVIDIA API Key

### 部署步骤

1. 创建 Hugging Face Space (Docker 类型)
2. 配置 Secrets (环境变量)
3. 推送代码触发自动构建
4. 访问 `https://{space-name}.hf.space`

详细部署指南见 [CLAUDE.md](./CLAUDE.md)

## 架构

```
Streamlit (前端) ──→ FastAPI (API) ──→ Supabase (数据库)
                          │
                          ↓
                    LangGraph (Agent编排)
                          │
                          ↓
                    云端LLM API (推理)
```

## 功能模块

- 📊 统一数据驾驶舱
- 👥 客户与干系人管理
- 📁 7阶段项目流水线
- 📅 iCal日程订阅
- 🤖 多Agent协作网络

## License

MIT