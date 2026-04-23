# KA大客户经营系统 - Next.js 前端

基于 Next.js 14 (App Router) 构建的现代化驾驶舱前端，配合 shadcn/ui 组件库和 Tailwind CSS，实现零部署成本的云端托管方案。

## 页面列表

| 路径 | 名称 | 功能 |
|------|------|------|
| `/` | 驾驶舱 | 业务全景概览、关键指标仪表板 |
| `/clients` | 客户管理 | 客户列表、详情、CRUD操作 |
| `/projects` | 项目池 | 7阶段流水线追踪、健康状态监控 |
| `/contacts` | 干系人图谱 | 组织架构树、偏好画像管理 |
| `/schedules` | 日程规划 | 任务日历、iCal订阅导出 |
| `/agents` | Agent状态 | 多智能体协作网络可视化 |
| `/settings` | 系统设置 | 配置管理、环境参数调整 |

## 技术栈

| 技术 | 用途 |
|------|------|
| Next.js 14 | App Router、服务端渲染 |
| shadcn/ui | 高质量React组件库 |
| Tailwind CSS | 原子化CSS样式 |
| React Query | 数据获取与缓存 |
| Recharts | 图表可视化 |
| Zustand | 轻量状态管理 |

## 部署到 Vercel

### 步骤 1: 准备代码

确保代码已推送到 GitHub 仓库:

```bash
git add .
git commit -m "feat: 完成 Next.js 前端开发"
git push origin main
```

### 步骤 2: 在 Vercel 创建项目

1. 登录 [vercel.com](https://vercel.com)
2. 点击 "New Project"
3. 导入 GitHub 仓库
4. **Root Directory 设置为 `frontend-nextjs`** (重要!)
5. Framework Preset: Next.js (自动识别)

### 步骤 3: 配置环境变量

在 Vercel 项目设置 > Environment Variables 中添加:

| 变量名 | 值 | 说明 |
|--------|-----|------|
| `NEXT_PUBLIC_API_URL` | `https://your-space.hf.space/api` | 后端 API 地址 |

**注意**: 替换 `your-space` 为实际的 Hugging Face Space 名称。

### 步骤 4: 部署

点击 "Deploy" 开始部署。首次部署约需 2-3 分钟。

部署完成后，访问 Vercel 提供的域名 (如 `https://your-project.vercel.app`)。

### 步骤 5: 绑定自定义域名 (可选)

在 Vercel 项目设置 > Domains 中添加自定义域名。

## 本地开发

### 安装依赖

```bash
npm install
```

### 配置环境变量

复制 `.env.example` 到 `.env.local`:

```bash
cp .env.example .env.local
```

### 启动开发服务器

```bash
npm run dev
```

访问 http://localhost:3000

### 构建验证

```bash
npm run build
npm run start
```

## 目录结构

```
frontend-nextjs/
├── app/                    # Next.js App Router
│   ├── page.tsx            # 驾驶舱首页
│   ├── layout.tsx          # 全局布局
│   ├── clients/            # 客户管理页面
│   ├── projects/           # 项目池页面
│   ├── contacts/           # 干系人页面
│   ├── schedules/          # 日程页面
│   ├── agents/             # Agent状态页面
│   └── settings/           # 设置页面
│
├── components/             # React组件
│   ├── ui/                 # shadcn/ui 基础组件
│   ├── dashboard/          # 驾驶舱专用组件
│   └── charts/             # 图表组件
│
├── hooks/                  # 自定义React Hooks
├── lib/                    # 工具函数与API客户端
├── stores/                 # Zustand状态存储
├── public/                 # 静态资源
│
├── vercel.json             # Vercel部署配置
├── next.config.ts          # Next.js配置
├── tailwind.config.ts      # Tailwind配置
└── .env.example            # 环境变量模板
```

## 后端 API 依赖

前端依赖 Hugging Face Spaces 上运行的 FastAPI 后端:

- **后端地址**: `https://your-space.hf.space/api`
- **健康检查**: `/health`
- **数据接口**: `/clients`, `/projects`, `/contacts`, `/schedules`, `/interactions`

详见项目根目录 CLAUDE.md 中的后端部署说明。

## License

MIT