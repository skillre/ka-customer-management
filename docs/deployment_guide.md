# 部署操作指南

本指南帮助你完成云端部署配置。

---

## 步骤 1: Supabase 项目创建与数据库初始化

### 1.1 创建 Supabase 项目

1. 访问 [supabase.com](https://supabase.com) 并登录
2. 点击 **New Project** 创建新项目
3. 设置项目名称: `ka-multi-agent-system` (或自定义)
4. 设置数据库密码 (请记录保存)
5. 选择区域: 推荐 **Singapore** 或 **Tokyo** (亚洲区域)
6. 点击 **Create new project**，等待约2分钟完成创建

### 1.2 获取 API 密钥

项目创建完成后：

1. 进入项目 Dashboard
2. 点击左侧 **Settings** → **API**
3. 记录以下信息:
   - **Project URL**: `https://xxx.supabase.co`
   - **anon public key**: 用于前端调用
   - **service_role key**: 用于后端调用 (⚠️ 保密!)

### 1.3 执行数据库初始化脚本

1. 点击左侧 **SQL Editor**
2. 点击 **New query**
3. 复制 `docs/supabase_init.sql` 的全部内容粘贴进去
4. 点击 **Run** 执行
5. 确认显示6张表创建成功: `audit_log, clients, contacts, interactions, projects, schedules`

### 1.4 验证表结构

在 SQL Editor 执行:

```sql
SELECT table_name FROM information_schema.tables
WHERE table_schema = 'public' AND table_type = 'BASE TABLE'
ORDER BY table_name;
```

应返回6张表名称。

---

## 步骤 2: Hugging Face Space 创建与配置

### 2.1 创建 HF Space

1. 访问 [huggingface.co](https://huggingface.co) 并登录
2. 点击右上角头像 → **New Space**
3. 设置:
   - **Space name**: `ka-multi-agent-system`
   - **SDK**: 选择 **Docker**
   - **Visibility**: **Public** (免费版) 或 **Private** (如有付费)
4. 点击 **Create Space**

### 2.2 配置 Secrets (环境变量)

创建完成后，进入 Space 页面:

1. 点击 **Settings** 标签页
2. 找到 **Repository Secrets** 部分
3. 点击 **New secret**，逐个添加以下变量:

| Secret Name | Value |
|-------------|-------|
| `SUPABASE_URL` | 你的 Supabase Project URL |
| `SUPABASE_KEY` | Supabase anon public key |
| `SUPABASE_SERVICE_KEY` | Supabase service_role key |
| `OPENAI_API_KEY` | 你的 OpenAI API Key |
| `OPENAI_MODEL` | `gpt-4-turbo-preview` |
| `APP_SECRET_KEY` | 随机32字符字符串 (用于加密) |
| `AUTH_WHITELIST` | 允许访问的用户邮箱，逗号分隔 |

4. 点击 **Save** 保存所有 Secrets

### 2.3 获取 Space Git 地址

Space 创建后会显示 Git 地址，格式为:

```
https://huggingface.co/spaces/{你的用户名}/{space名称}
```

记录此地址，用于步骤3推送代码。

---

## 步骤 3: 推送代码到 HF Space

### 3.1 添加 HF Git 远程仓库

在项目目录执行:

```bash
# 方式1: HTTPS (需要 HF Token)
git remote add space https://huggingface.co/spaces/{username}/{space-name}

# 方式2: 使用 Git 凭据管理器 (推荐 macOS)
git remote add space https://{username}@huggingface.co/spaces/{username}/{space-name}
```

### 3.2 获取 HF Access Token

1. 访问 [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. 点击 **New token**
3. 选择 **Write** 权限
4. 复制生成的 Token

### 3.3 推送代码

```bash
# 使用 Token 推送
git push space main --force

# 或设置凭据后直接推送
git push space main
```

推送后，HF Space 会自动触发 Docker 构建和部署。

### 3.4 验证部署

1. 访问 Space URL: `https://{username}-{space-name}.hf.space`
2. 查看 **Logs** 标签确认构建成功
3. Streamlit 前端应显示驾驶舱界面

---

## 步骤 4: 验证系统运行

### 4.1 检查 API 健康状态

访问: `https://{space-url}/health`

应返回:
```json
{"status": "healthy", "version": "0.1.0"}
```

### 4.2 查看 API 文档

访问: `https://{space-url}/docs`

应显示 FastAPI 自动生成的 Swagger 文档。

---

## 常见问题

### Q: HF Space 构建失败

查看 **Logs** 标签，常见原因:
- requirements.txt 依赖版本冲突
- Secrets 未正确配置
- Dockerfile 路径问题

### Q: Supabase 连接失败

检查:
- SUPABASE_URL 格式是否正确
- Service Key 是否有效
- 项目是否处于活跃状态

### Q: 如何调试

使用 HF Space Logs 查看实时日志输出。