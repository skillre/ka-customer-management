# KA大客户经营多体智能协作系统

## 项目概述

构建一个**纯云端、零部署成本、原生多 Agent 驱动**的智能业务管理系统。通过自然语言的"隐形录入"自动结构化业务数据，实现从"人找事"到"事找人"的业务范式转变。

**核心用户**：大客户经营小组（销售负责人、售前解决方案专家、交付项目经理等）

---

## 技术架构 (100% Serverless)

| 分层 | 技术选型 | 说明 |
|------|----------|------|
| 交互呈现层 | Streamlit | 数据驾驶舱与人机协同界面 |
| 应用网关层 | FastAPI | Webhook、API路由、.ics日历分发 |
| AI编排层 | LangGraph | 多智能体状态机与协作网络 |
| 推理决策层 | 云端LLM API | 信息抽取、文本生成、逻辑推理 |
| 持久化数据层 | Supabase (PostgreSQL) | 关系型数据库 + 向量检索 |
| 云端托管层 | Hugging Face Spaces | 容器化托管运行环境 |

---

## 核心模块与实现优先级

### Phase 1: 基础架构 (P0)
1. 项目骨架搭建 (FastAPI + Streamlit)
2. Supabase 数据库初始化 (5张核心表)
3. 基础 CRUD API 开发
4. Streamlit 驾驶舱框架

### Phase 2: Agent 核心 (P0)
1. LangGraph 状态机框架搭建
2. Manager Agent (意图识别与任务分发)
3. CRM Agent (干系人图谱构建)
4. Project Agent (7阶段状态机)

### Phase 3: 功能闭环 (P1)
1. Intelligence Agent (情报监控)
2. Strategy Agent (文档生成 + RAG)
3. Planner Agent (日程调度 + iCal输出)
4. 自然语言录入通道

### Phase 4: 集成优化 (P2)
1. 智能日历订阅 (.ics RFC 5545)
2. 审批流与HITL覆写机制
3. Agent动态时间轴展示
4. 审计日志与灾备回滚

---

## 数据模型 (Supabase PostgreSQL)

### clients (客户主表)
```sql
CREATE TABLE clients (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  industry TEXT,
  region TEXT,
  tags JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

### contacts (干系人表)
```sql
CREATE TABLE contacts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id UUID REFERENCES clients(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  title TEXT,
  department TEXT,
  tech_preference TEXT,
  bus_preference TEXT,
  reports_to UUID REFERENCES contacts(id),
  influence_level INT DEFAULT 3,  -- 1-5
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

### projects (项目池表)
```sql
CREATE TABLE projects (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  client_id UUID REFERENCES clients(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  stage INT DEFAULT 1 CHECK (stage BETWEEN 1 AND 7),  -- 7阶段流水线
  expected_value DECIMAL,
  health_rating TEXT CHECK (health_rating IN ('green', 'yellow', 'red')),
  owner TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

### interactions (日志与知识表)
```sql
CREATE TABLE interactions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID REFERENCES projects(id) ON DELETE CASCADE,
  contact_id UUID REFERENCES contacts(id),
  type TEXT CHECK (type IN ('meeting', 'email', 'call', 'document', 'note')),
  raw_text TEXT,
  structured_data JSONB DEFAULT '{}',
  embedding VECTOR(1536),  -- OpenAI embedding维度
  created_at TIMESTAMPTZ DEFAULT NOW()
);
```

### schedules (日程规划表)
```sql
CREATE TABLE schedules (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  project_id UUID REFERENCES projects(id) ON DELETE CASCADE,
  assignee TEXT NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  start_time TIMESTAMPTZ NOT NULL,
  end_time TIMESTAMPTZ NOT NULL,
  status TEXT CHECK (status IN ('pending', 'in_progress', 'completed', 'cancelled')),
  ics_uid TEXT UNIQUE,  -- iCal唯一标识
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

### audit_log (审计日志表)
```sql
CREATE TABLE audit_log (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  table_name TEXT NOT NULL,
  record_id UUID NOT NULL,
  action TEXT CHECK (action IN ('INSERT', 'UPDATE', 'DELETE')),
  before_data JSONB,
  after_data JSONB,
  agent_name TEXT,
  user_id TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

## Agent 角色定义

### Manager Agent (总控路由)
- **职责**: 接收自然语言输入 → 意图识别 → 分发子任务
- **输入**: 用户白话文本/会议纪要
- **输出**: 任务分发指令

### Intelligence Agent (情报雷达)
- **职责**: 监控招投标平台、行业政策异动
- **触发**: 定时云端任务
- **输出**: 脱敏摘要 + 新线索卡片

### CRM Agent (客情专家)
- **职责**: 从交流纪要抽取实体，构建干系人图谱
- **能力**: 组织架构树、汇报关系、偏好画像
- **输出**: contacts 表结构化数据

### Project Agent (项目管家)
- **职责**: 7阶段生命周期控制塔
- **能力**: 阶段跃迁判定、指标偏差监测、卡点预警
- **输出**: projects 表状态更新 + 预警信号

### Strategy Agent (方案参谋)
- **职责**: 基于历史资产向量库生成文档初稿
- **能力**: 项目建议书、测试报告、立项材料
- **输出**: documents 表 (待扩展)

### Planner Agent (计划调度)
- **职责**: 任务拆解与日程排期
- **能力**: 工期倒排、小时级待办、iCal输出
- **输出**: schedules 表 + .ics订阅流

---

## 7阶段流水线定义

| 阶段 | 名称 | Agent职责 |
|------|------|-----------|
| 1 | Lead (线索) | Intelligence 捕获异动，建立待甄别卡片 |
| 2 | Opportunity (商机) | CRM 启动干系人图谱绘制 |
| 3 | POC (技术验证) | Project 追踪测试指标，偏离预警 |
| 4 | Initiation (立项) | Strategy 生成立项支撑材料初稿 |
| 5 | Bidding (招投标) | Planner 拆解标书制作工序 |
| 6 | Delivery (交付) | 自动记录过程资产，跟进分期节点 |
| 7 | Maintenance (维护) | 触发巡检模板，孵化下一周期商机 |

---

## 开发规范

### 目录结构
```
/
├── backend/              # FastAPI 应用
│   ├── main.py           # API入口
│   ├── routers/          # API路由模块
│   ├── models/           # Pydantic模型
│   ├── services/         # 业务逻辑层
│   └── db/               # Supabase连接
│
├── frontend/             # Streamlit 应用
│   ├── app.py            # 主入口
│   ├── pages/            # 多页面模块
│   └── components/       # UI组件
│
├── agents/               # LangGraph Agent实现
│   ├── graph.py          # 状态机定义
│   ├── manager.py        # Manager Agent
│   ├── crm.py            # CRM Agent
│   ├── project.py        # Project Agent
│   ├── strategy.py       # Strategy Agent
│   ├── planner.py        # Planner Agent
│   └── intelligence.py   # Intelligence Agent
│
├── shared/               # 共享模块
│   ├── prompts/          # LLM Prompt模板
│   ├── utils/            # 工具函数
│   └── config.py         # 配置管理
│
├── tests/                # 测试目录
├── docs/                 # 文档目录
├── requirements.txt      # Python依赖
├── Dockerfile            # HF Spaces容器配置
└── .env.example          # 环境变量模板
```

### 代码风格
- Python 3.11+
- 类型注解强制使用
- async/await 用于异步操作
- Pydantic v2 用于数据验证
- 无魔法数字，配置集中管理

### 安全要求
- API密钥通过环境变量注入
- LLM调用强制开启隐私模式 (opt-out)
- UPDATE/DELETE 操作必须写入 audit_log
- 白名单鉴权机制

---

## 实现检查清单

开始任何编码前，确认以下前提条件：
- [ ] Supabase 项目已创建
- [ ] 数据库表结构已初始化
- [ ] LLM API Key 已获取
- [ ] 环境变量已配置 (.env)

---

## 非功能需求

- **并发**: 支撑小组高频并发访问
- **可用性**: 前端容器自愈 + 健康检查
- **安全**: 白名单鉴权 + 隐私模式 + Secrets加密
- **容错**: audit_log 审计 + 秒级回滚能力

---

## 纯云端部署方案

**重要约束**: 本系统严格遵循 100% Serverless 架构原则。开发和运行均禁止本地部署，所有服务必须运行在云端托管环境。

### 部署平台: Hugging Face Spaces

Hugging Face Spaces 提供免费的 Docker 容器托管，适合本系统的纯云端运行需求。

#### 为什么选择 Hugging Face Spaces

| 特性 | 说明 |
|------|------|
| **零成本** | 免费 Docker 容器托管 (CPU版) |
| **自动HTTPS** | 提供 `.hf.space` 域名 + SSL证书 |
| **Secrets管理** | 安全的环境变量注入机制 |
| **持续运行** | 支持 7x24 小时后台服务 |
| **易于部署** | Git push 自动触发构建 |

#### 部署架构

```
┌─────────────────────────────────────────────────────────┐
│                  Hugging Face Spaces                    │
│  ┌─────────────────┐    ┌─────────────────────────┐    │
│  │  Docker容器     │    │  Secrets (环境变量)      │    │
│  │ ┌─────────────┐ │    │ - SUPABASE_URL          │    │
│  │ │ FastAPI     │ │    │ - SUPABASE_KEY          │    │
│  │ │ (Port 8000) │ │    │ - OPENAI_API_KEY        │    │
│  │ └─────────────┘ │    │ - APP_SECRET_KEY        │    │
│  │ ┌─────────────┐ │    └─────────────────────────┘    │
│  │ │ Streamlit   │ │                                    │
│  │ │ (Port 7860) │ │    ┌─────────────────────────┐    │
│  │ └─────────────┘ │    │  外部服务依赖            │    │
│  └─────────────────┘    │ - Supabase (数据库)      │    │
│                         │ - OpenAI/Anthropic (LLM) │    │
│  访问地址:              └─────────────────────────┘    │
│  https://{space-name}.hf.space                         │
└─────────────────────────────────────────────────────────┘
```

### 开发流程 (禁止本地运行)

#### 步骤 1: 创建 Hugging Face Space

1. 登录 [huggingface.co](https://huggingface.co)
2. 创建新 Space，选择 **Docker** 类型
3. Space名称: `ka-multi-agent-system` (自定义)

#### 步骤 2: 配置 Secrets

在 Space 设置页面添加以下 Secrets:

```
SUPABASE_URL = https://xxx.supabase.co
SUPABASE_KEY = eyJxxx...
SUPABASE_SERVICE_KEY = eyJxxx...
OPENAI_API_KEY = sk-xxx
APP_SECRET_KEY = random-32-char-string
AUTH_WHITELIST = user1@example.com,user2@example.com
```

#### 步骤 3: 推送代码

```bash
# 添加 HF Git远程仓库
git remote add space https://huggingface.co/spaces/{username}/{space-name}

# 推送触发自动构建部署
git push space main
```

#### 步骤 4: 验证部署

- 访问 `https://{space-name}.hf.space` 查看 Streamlit 前端
- 访问 `https://{space-name}.hf.space/docs` 查看 FastAPI 文档
- 检查 Space Logs 确认启动成功

### Supabase 云端数据库配置

#### 创建 Supabase 项目

1. 登录 [supabase.com](https://supabase.com)
2. 创建新项目 (免费版支持 500MB 数据库)
3. 获取项目 URL 和 API Keys

#### 初始化数据库表

在 Supabase SQL Editor 中执行建表语句 (见上方数据模型章节)。

#### 启用 pgvector 扩展 (用于RAG)

```sql
-- 启用向量扩展
CREATE EXTENSION IF NOT EXISTS vector;

-- interactions 表添加向量索引
CREATE INDEX ON interactions USING ivfflat (embedding vector_cosine_ops);
```

### 调试与监控

#### 查看日志

```bash
# HF Spaces 提供实时日志查看
# 在 Space 页面点击 "Logs" 标签
```

#### 远程调试替代方案

| 方案 | 用途 |
|------|------|
| **HF Spaces Logs** | 查看运行日志和错误信息 |
| **Supabase Dashboard** | 数据库状态、查询监控 |
| **API Health Check** | `/health` 端点状态检查 |
| **Postman/curl** | 远程 API 测试 |

#### 禁止的操作

- ❌ `python backend/main.py` (本地运行)
- ❌ `streamlit run frontend/app.py` (本地运行)
- ❌ 本地 PostgreSQL 安装
- ❌ 本地 Docker compose

### 云端资源清单

| 资源 | 平台 | 免费额度 |
|------|------|----------|
| 容器托管 | Hugging Face Spaces | 免费 (CPU实例) |
| 数据库 | Supabase | 500MB + 1GB 文件存储 |
| 向量检索 | Supabase pgvector | 包含在数据库内 |
| LLM API | OpenAI/Anthropic | 按量付费 (需API Key) |

### 成本预估

- **基础设施成本**: ¥0 (全部使用免费云服务)
- **LLM API成本**: 取决于调用频率，预估 ¥50-200/月
- **总计**: 低成本运行，适合小组规模使用