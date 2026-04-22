# KA大客户经营系统 - Next.js + Vercel 前端改造设计规格

## 概述

将现有的 Streamlit 前端重构为 Next.js + shadcn/ui 现代化前端，部署到 Vercel，实现美观、现代化的用户体验。后端 FastAPI + LangGraph Agent 层保持部署在 Hugging Face Spaces，采用分离架构。

---

## 架构设计

### 系统架构图

```
┌─────────────────────────────────────────────────────────────────────┐
│                           用户访问                                  │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Vercel (前端托管)                                │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                    Next.js 14 应用                           │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │   │
│  │  │ App Router  │  │ shadcn/ui   │  │  Recharts   │         │   │
│  │  │  (路由)     │  │  (组件)     │  │  (图表)     │         │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘         │   │
│  │  ┌─────────────┐  ┌─────────────┐                          │   │
│  │  │ Tailwind    │  │ React Query │                          │   │
│  │  │  (样式)     │  │ (数据获取)  │                          │   │
│  │  └─────────────┘  └─────────────┘                          │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  访问地址: https://{project-name}.vercel.app                       │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ HTTP API 调用
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│              Hugging Face Spaces (后端托管)                         │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                    FastAPI 应用                              │   │
│  │  ┌─────────────┐  ┌─────────────┐                          │   │
│  │  │  REST API   │  │ LangGraph   │                          │   │
│  │  │  (路由)     │  │  (Agents)   │                          │   │
│  │  └─────────────┘  └─────────────┘                          │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  访问地址: https://{space-name}.hf.space                           │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ SQL + Vector
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    Supabase (数据层)                                │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐    │
│  │   PostgreSQL    │  │    pgvector     │  │   Storage       │    │
│  │   (关系数据)    │  │   (向量检索)    │  │   (文件存储)    │    │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘
```

### 技术选型

| 分层 | 技术选型 | 说明 |
|------|----------|------|
| **前端框架** | Next.js 14 (App Router) | Vercel 官方推荐，SSR/ISR 支持，最佳部署体验 |
| **UI 组件库** | shadcn/ui + Tailwind CSS | 现代简约风格，暗色主题友好，高度可定制 |
| **数据可视化** | Recharts | React 原生，轻量简洁，与 shadcn 配合最佳 |
| **状态管理** | React Query (TanStack Query) | 服务端状态管理、自动缓存、后台刷新 |
| **全局状态** | Zustand | 轻量级客户端状态（主题、用户偏好等） |
| **HTTP 客户端** | fetch + React Query | 内置 fetch，React Query 封装 |
| **表单处理** | React Hook Form + Zod | 表单验证与类型安全 |
| **前端托管** | Vercel | 免费、自动 CI/CD、全球 CDN |
| **后端托管** | Hugging Face Spaces | 保持现有部署，免费 |

---

## 页面结构

### 目录结构

```
frontend-nextjs/
├── app/                      # Next.js App Router
│   ├── layout.tsx            # 根布局（左侧边栏）
│   ├── page.tsx              # 驾驶舱首页
│   ├── clients/
│   │   └── page.tsx          # 客户管理页
│   ├── projects/
│   │   └── page.tsx          # 项目池管理页
│   ├── contacts/
│   │   └── page.tsx          # 干系人图谱页
│   ├── schedules/
│   │   └── page.tsx          # 日程规划页
│   ├── agents/
│   │   └── page.tsx          # Agent 动态页
│   └── settings/
│       └── page.tsx          # 系统设置页
│
├── components/
│   ├── ui/                   # shadcn/ui 组件
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── table.tsx
│   │   ├── input.tsx
│   │   ├── select.tsx
│   │   ├── badge.tsx
│   │   ├── skeleton.tsx
│   │   └── dialog.tsx
│   │
│   ├── layout/
│   │   ├── sidebar.tsx       # 左侧边栏导航
│   │   ├── header.tsx        # 顶部标题栏
│   │   └── nav-item.tsx      # 导航项组件
│   │
│   ├── dashboard/
│   │   ├── kpi-card.tsx      # KPI 数据卡片
│   │   ├── pipeline-view.tsx # 7阶段流水线视图
│   │   └── agent-timeline.tsx # Agent 动态时间轴
│   │
│   ├── charts/
│   │   ├── bar-chart.tsx     # 柱状图组件
│   │   ├── pie-chart.tsx     # 饼图组件
│   │   └── line-chart.tsx    # 折线图组件
│   │
│   └── data/
│   │   ├── data-table.tsx    # 数据表格
│   │   ├── status-badge.tsx  # 状态徽章
│   │   └── health-indicator.tsx # 健康
│   │   └── stage-progress.tsx    # 阶段进度条
│   │
│   └── forms/
│   │   ├── client-form.tsx   # 客户表单
│   │   ├── project-form.tsx  # 项目表单
│   │   ├── contact-form.tsx  # 干系人表单
│   │   └── schedule-form.tsx # 日程表单
│   │
│   └── shared/
│   │   ├── loading-skeleton.tsx # 加载骨架屏
│   │   ├── empty-state.tsx      # 空状态提示
│   │   ├── error-boundary.tsx   # 错误边界
│   │   └── theme-toggle.tsx     # 主题切换按钮
│   │
│   └── features/             # 功能组件（复杂交互）
│       ├── natural-language-input.tsx # 自然语言录入
│       ├── calendar-subscribe.tsx     # iCal订阅组件
│       └── relationship-graph.tsx     # 干系人关系图（未来）
│
├── lib/
│   ├── api.ts                # API 客户端封装
│   ├── utils.ts              # 工具函数
│   ├── constants.ts          # 常量定义（阶段名称等）
│   └── types.ts              # TypeScript 类型定义
│
├── hooks/
│   ├── use-clients.ts        # 客户数据 hook
│   ├── use-projects.ts       # 项目数据 hook
│   ├── use-contacts.ts       # 干系人数据 hook
│   ├── use-schedules.ts      # 日程数据 hook
│   └── use-theme.ts          # 主题切换 hook
│
├── stores/
│   └── theme-store.ts        # Zustand 主题状态
│
├── styles/
│   └── globals.css           # 全局样式（Tailwind 配置）
│
├── public/
│   ├── favicon.ico
│   └── logo.svg
│
├── tailwind.config.ts        # Tailwind 配置
├── components.json           # shadcn/ui 配置
├── next.config.js            # Next.js 配置
├── package.json
├── tsconfig.json
└── .env.local                # 环境变量（API URL）
```

### 页面详情

#### 1. 驾驶舱首页 (`app/page.tsx`)

**功能：**
- 全局 KPI 概览（活跃项目、客户总数、干系人数、待办任务）
- Agent 动态时间轴（最近活动）
- 项目流水线概览（各阶段分布）
- 快速操作入口

**组件：**
- `KPICards` - 4个数据卡片，带实时刷新和动画
- `AgentTimeline` - 垂直时间轴，显示 Agent 执行日志
- `PipelineOverview` - 7阶段分布柱状图/饼图
- `QuickActions` - 快捷操作按钮组

#### 2. 客户管理页 (`app/clients/page.tsx`)

**功能：**
- 客户列表表格（排序、筛选、分页）
- 客户详情弹窗
- 新增/编辑客户表单
- 按行业/地区筛选

**组件：**
- `DataTable` - shadcn Table 增强版
- `ClientForm` - 客户信息表单
- `ClientDetailDialog` - 详情弹窗
- `FilterBar` - 筛选工具栏

#### 3. 项目池管理页 (`app/projects/page.tsx`)

**功能：**
- 项目列表表格
- 7阶段流水线可视化
- 健康状态指示灯（绿/黄/红）
- 阶段筛选器
- 新增/编辑项目表单

**组件：**
- `DataTable` - 项目表格
- `StageProgress` - 7阶段进度条
- `HealthIndicator` - 彩色健康状态灯
- `StageFilter` - 阶段筛选下拉
- `ProjectForm` - 项目表单

#### 4. 干系人图谱页 (`app/contacts/page.tsx`)

**功能：**
- 干系人列表表格
- 组织架构树视图（未来）
- 关系网络图（未来，可引入 React Flow）
- 新增/编辑干系人表单

**组件：**
- `DataTable` - 干系人表格
- `ContactForm` - 干系人表单
- `OrgTree` - 组织架构树（Phase 2）
- `RelationGraph` - 关系网络图（Phase 2）

#### 5. 日程规划页 (`app/schedules/page.tsx`)

**功能：**
- 日程列表表格
- iCal 订阅链接生成
- 新增/编辑日程表单
- 状态标记（待办/进行中/完成）

**组件：**
- `DataTable` - 日程表格
- `ScheduleForm` - 日程表单
- `ICalSubscribe` - 订阅组件
- `StatusBadge` - 状态徽章

#### 6. Agent 动态页 (`app/agents/page.tsx`)

**功能：**
- Agent 执行历史列表
- 实时活动日志
- 各 Agent 状态概览
- 任务详情查看

**组件：**
- `AgentTimeline` - 活动时间轴
- `AgentStatusCards` - 6个 Agent 状态卡片
- `LogViewer` - 日志查看器

#### 7. 系统设置页 (`app/settings/page.tsx`)

**功能：**
- 主题切换（暗色/亮色）
- API 连接状态检查
- 用户偏好设置
- 系统信息展示

**组件：**
- `ThemeToggle` - 主题切换
- `ApiStatus` - API 健康检查
- `SettingsPanel` - 设置面板

---

## UI 设计规范

### 主题配置

**暗色主题（默认）：**
```css
/* Tailwind 配置 */
colors: {
  background: "#09090b",
  foreground: "#fafafa",
  card: "#18181b",
  card-foreground: "#fafafa",
  primary: "#3b82f6",       /* 蓝色 */
  secondary: "#27272a",
  muted: "#71717a",
  accent: "#8b5cf6",        /* 紫色 */
  border: "#27272a",
}
```

**亮色主题（可选）：**
```css
colors: {
  background: "#fafafa",
  foreground: "#09090b",
  card: "#ffffff",
  primary: "#3b82f6",
  ...
}
```

### 布局规范

**左侧边栏：**
- 宽度：240px（展开）/ 64px（折叠）
- 固定定位，不随页面滚动
- 包含：Logo、导航项、折叠按钮、主题切换
- 导航项：图标 + 文字，hover 高亮

**内容区：**
- 左侧边栏右侧
- 响应式：小屏幕时边栏自动折叠
- 内边距：24px

### 组件样式

**KPI 卡片：**
- 背景：渐变 + 磨砂玻璃效果
- 边框：细线 + 微光效果
- 数字：大字体 (text-3xl)、动态计数动画
- 标签：小字体、灰色
- 状态变化时闪烁提示

**数据表格：**
- shadcn/ui Table 组件
- 暗色背景、细边框
- 行 hover 高亮
- 列头固定
- 分页器样式统一

**图表：**
- Recharts 暗色主题适配
- 颜色方案：蓝、紫、青、绿、橙
- 渐变填充
- 动画过渡

**表单：**
- shadcn/ui Form 组件
- 暗色输入框
- Zod 验证 + 错误提示样式
- 提交按钮：primary 颜色

**加载状态：**
- Skeleton 骨架屏（shadcn/ui）
- 加载动画：脉冲效果
- 数据刷新：后台刷新 + 静默更新

### 动画效果

- **页面切换**：淡入淡出 (fade)
- **卡片 hover**：微升 + 边框发光
- **数据更新**：数字跳动动画
- **侧边栏折叠**：平滑宽度过渡
- **模态框**：淡入 + 缩放

---

## API 集成

### API 客户端配置

```typescript
// lib/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'https://{space-name}.hf.space/api';

export async function fetchApi<T>(endpoint: string): Promise<T> {
  const response = await fetch(`${API_BASE_URL}/${endpoint}`);
  if (!response.ok) throw new Error(`API Error: ${response.status}`);
  return response.json();
}
```

### React Query 配置

```typescript
// lib/query-client.ts
export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchOnWindowFocus: true,
      staleTime: 30000, // 30秒
      retry: 1,
    },
  },
});
```

### 数据 Hooks 示例

```typescript
// hooks/use-clients.ts
export function useClients() {
  return useQuery({
    queryKey: ['clients'],
    queryFn: () => fetchApi<Client[]>('clients'),
  });
}

export function useCreateClient() {
  return useMutation({
    mutationFn: (data: ClientInput) =>
      fetchApi<Client>('clients', { method: 'POST', body: JSON.stringify(data) }),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['clients'] }),
  });
}
```

---

## 部署配置

### Vercel 配置

**环境变量：**
```
NEXT_PUBLIC_API_URL=https://{space-name}.hf.space/api
```

**next.config.js：**
```javascript
module.exports = {
  // 允许访问 HF Spaces API
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: `${process.env.NEXT_PUBLIC_API_URL}/:path*`,
      },
    ];
  },
};
```

### 原 Streamlit 前端处理

- 保留 `frontend/` 目录（原 Streamlit 代码）作为备份
- 新建 `frontend-nextjs/` 目录存放 Next.js 代码
- 可选择性删除原 Streamlit 前端，或保留共存

---

## 开发阶段规划

### Phase 1: 基础架构搭建
- Next.js 项目初始化
- shadcn/ui 安装与配置
- Tailwind 暗色主题配置
- 左侧边栏布局组件
- API 客户端封装
- React Query 配置

### Phase 2: 核心页面开发
- 驾驶舱首页（KPI卡片 + 图表）
- 客户管理页（表格 + 表单）
- 项目池管理页（表格 + 阶段进度）
- 干系人页（表格）
- 日程规划页（表格 + iCal）

### Phase 3: 交互增强
- Agent 动态页（时间轴）
- 设置页（主题切换）
- 自然语言录入组件
- 加载骨架屏
- 错误处理与空状态

### Phase 4: 部署与优化
- Vercel 部署配置
- 环境变量设置
- 性能优化（图片、字体）
- SEO 基础配置
- 生产环境验证

---

## 成本估算

| 资源 | 平台 | 成本 |
|------|------|------|
| 前端托管 | Vercel | 免费（Hobby 计划） |
| 后端托管 | HF Spaces | 免费（保持现有） |
| 数据库 | Supabase | 免费（保持现有） |
| **总计** | | **¥0/月** |

---

## 成功标准

- ✅ 前端可访问 Vercel URL
- ✅ 所有 API 调用正常返回数据
- ✅ 暗色主题完整应用
- ✅ 所有页面加载响应 < 2秒
- ✅ 左侧边栏导航功能正常
- ✅ 数据表格支持排序、筛选
- ✅ 表单提交与数据刷新正常
- ✅ 移动端响应式适配