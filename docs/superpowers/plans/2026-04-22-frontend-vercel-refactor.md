# Next.js + Vercel 前端改造实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将 Streamlit 前端重构为 Next.js + shadcn/ui 现代化前端，部署到 Vercel。

**Architecture:** 前端 Vercel + 后端 HF Spaces 分离架构，左侧边栏导航布局，暗色主题，React Query 数据管理。

**Tech Stack:** Next.js 14, shadcn/ui, Tailwind CSS, Recharts, React Query, Zustand

---

## Phase 1: 基础架构搭建

### Task 1: Next.js 项目初始化

**Files:**
- Create: `frontend-nextjs/package.json`
- Create: `frontend-nextjs/next.config.js`
- Create: `frontend-nextjs/tsconfig.json`
- Create: `frontend-nextjs/.env.example`
- Create: `frontend-nextjs/.gitignore`

- [ ] **Step 1: 创建项目目录并初始化 Next.js**

```bash
cd "/Users/skillre/claude/系统开发/Agent native customer management system"
mkdir -p frontend-nextjs
cd frontend-nextjs
npx create-next-app@latest . --typescript --tailwind --eslint --app --src-dir=false --import-alias="@/*" --use-npm
```

Expected: Next.js 项目创建成功，包含 app/、components/ 等目录

- [ ] **Step 2: 配置环境变量文件**

创建 `.env.example`:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

创建 `.env.local` (开发用):
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

- [ ] **Step 3: 配置 next.config.js 支持跨域 API**

```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: `${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api'}/:path*`,
      },
    ];
  },
};

module.exports = nextConfig;
```

- [ ] **Step 4: 验证项目可运行**

```bash
cd frontend-nextjs
npm run dev
```

Expected: 启动成功，访问 http://localhost:3000 显示 Next.js 默认页面

- [ ] **Step 5: 提交初始化代码**

```bash
git add frontend-nextjs/
git commit -m "feat: 初始化 Next.js 前端项目

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 2: 安装 shadcn/ui 和核心依赖

**Files:**
- Create: `frontend-nextjs/components.json`
- Modify: `frontend-nextjs/package.json`
- Modify: `frontend-nextjs/tailwind.config.ts`

- [ ] **Step 1: 安装核心依赖包**

```bash
cd frontend-nextjs
npm install @tanstack/react-query zustand recharts lucide-react clsx tailwind-merge class-variance-authority
```

- [ ] **Step 2: 初始化 shadcn/ui**

```bash
cd frontend-nextjs
npx shadcn@latest init -d
```

Expected: 创建 `components.json` 配置文件，创建 `components/ui/` 目录

- [ ] **Step 3: 安装常用 shadcn/ui 组件**

```bash
cd frontend-nextjs
npx shadcn@latest add button card table input select badge skeleton dialog dropdown-menu separator tooltip avatar tabs form label
```

Expected: 组件文件自动生成到 `components/ui/`

- [ ] **Step 4: 配置 Tailwind 暗色主题**

修改 `tailwind.config.ts`:
```typescript
import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
```

- [ ] **Step 5: 配置全局 CSS 暗色主题变量**

修改 `app/globals.css`:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --background: 240 10% 3.9%;
    --foreground: 0 0% 98%;
    --card: 240 10% 3.9%;
    --card-foreground: 0 0% 98%;
    --popover: 240 10% 3.9%;
    --popover-foreground: 0 0% 98%;
    --primary: 217 91% 60%;
    --primary-foreground: 0 0% 98%;
    --secondary: 240 5.9% 10%;
    --secondary-foreground: 0 0% 98%;
    --muted: 240 5.9% 10%;
    --muted-foreground: 240 5% 64.9%;
    --accent: 263 70% 50%;
    --accent-foreground: 0 0% 98%;
    --destructive: 0 62.8% 30.6%;
    --destructive-foreground: 0 0% 98%;
    --border: 240 5.9% 10%;
    --input: 240 5.9% 10%;
    --ring: 217 91% 60%;
    --radius: 0.5rem;
  }

  .light {
    --background: 0 0% 100%;
    --foreground: 240 10% 3.9%;
    --card: 0 0% 100%;
    --card-foreground: 240 10% 3.9%;
    --popover: 0 0% 100%;
    --popover-foreground: 240 10% 3.9%;
    --primary: 217 91% 60%;
    --primary-foreground: 0 100% 98%;
    --secondary: 240 4.8% 95.9%;
    --secondary-foreground: 240 5.9% 10%;
    --muted: 240 4.8% 95.9%;
    --muted-foreground: 240 5% 64.9%;
    --accent: 263 70% 50%;
    --accent-foreground: 240 5.9% 10%;
    --destructive: 0 84.2% 60.2%;
    --destructive-foreground: 0 0% 98%;
    --border: 240 5.9% 90%;
    --input: 240 5.9% 90%;
    --ring: 217 91% 60%;
  }
}

@layer base {
  * {
    @apply border-border;
  }
  body {
    @apply bg-background text-foreground;
  }
}
```

- [ ] **Step 6: 提交 shadcn/ui 配置**

```bash
git add frontend-nextjs/
git commit -m "feat: 安装 shadcn/ui 和配置暗色主题

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 3: 创建 TypeScript 类型定义

**Files:**
- Create: `frontend-nextjs/lib/types.ts`

- [ ] **Step 1: 定义数据类型**

创建 `lib/types.ts`:
```typescript
// 客户类型
export interface Client {
  id: string;
  name: string;
  industry?: string;
  region?: string;
  tags?: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

export interface ClientInput {
  name: string;
  industry?: string;
  region?: string;
  tags?: Record<string, unknown>;
}

// 干系人类型
export interface Contact {
  id: string;
  client_id: string;
  name: string;
  title?: string;
  department?: string;
  tech_preference?: string;
  bus_preference?: string;
  reports_to?: string;
  influence_level?: number;
  created_at: string;
  updated_at: string;
}

export interface ContactInput {
  client_id: string;
  name: string;
  title?: string;
  department?: string;
  tech_preference?: string;
  bus_preference?: string;
  reports_to?: string;
  influence_level?: number;
}

// 项目类型
export interface Project {
  id: string;
  client_id: string;
  name: string;
  stage: number;
  expected_value?: number;
  health_rating?: 'green' | 'yellow' | 'red';
  owner?: string;
  created_at: string;
  updated_at: string;
}

export interface ProjectInput {
  client_id: string;
  name: string;
  stage?: number;
  expected_value?: number;
  health_rating?: 'green' | 'yellow' | 'red';
  owner?: string;
}

// 日程类型
export interface Schedule {
  id: string;
  project_id: string;
  assignee: string;
  title: string;
  description?: string;
  start_time: string;
  end_time: string;
  status: 'pending' | 'in_progress' | 'completed' | 'cancelled';
  ics_uid?: string;
  created_at: string;
  updated_at: string;
}

export interface ScheduleInput {
  project_id: string;
  assignee: string;
  title: string;
  description?: string;
  start_time: string;
  end_time: string;
  status?: 'pending' | 'in_progress' | 'completed' | 'cancelled';
}

// API 响应类型
export interface ApiResponse<T> {
  data: T;
  error?: string;
}
```

- [ ] **Step 2: 提交类型定义**

```bash
git add frontend-nextjs/lib/types.ts
git commit -m "feat: 定义 TypeScript 数据类型

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 4: 创建 API 客户端和常量

**Files:**
- Create: `frontend-nextjs/lib/api.ts`
- Create: `frontend-nextjs/lib/constants.ts`
- Create: `frontend-nextjs/lib/utils.ts`

- [ ] **Step 1: 创建 API 客户端**

创建 `lib/api.ts`:
```typescript
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

export async function fetchApi<T>(
  endpoint: string,
  options?: RequestInit
): Promise<T> {
  const url = `${API_BASE_URL}/${endpoint}`;
  
  const response = await fetch(url, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
  });

  if (!response.ok) {
    throw new Error(`API Error: ${response.status} - ${response.statusText}`);
  }

  return response.json();
}

// 便捷方法
export const api = {
  get: <T>(endpoint: string) => fetchApi<T>(endpoint),
  post: <T>(endpoint: string, data: unknown) =>
    fetchApi<T>(endpoint, {
      method: 'POST',
      body: JSON.stringify(data),
    }),
  put: <T>(endpoint: string, data: unknown) =>
    fetchApi<T>(endpoint, {
      method: 'PUT',
      body: JSON.stringify(data),
    }),
  delete: <T>(endpoint: string) =>
    fetchApi<T>(endpoint, { method: 'DELETE' }),
};
```

- [ ] **Step 2: 创建常量定义**

创建 `lib/constants.ts`:
```typescript
// 项目阶段定义
export const STAGES = {
  1: '线索',
  2: '商机',
  3: 'POC',
  4: '立项',
  5: '招投标',
  6: '交付',
  7: '维护',
} as const;

export const STAGE_OPTIONS = Object.entries(STAGES).map(([value, label]) => ({
  value: Number(value),
  label,
}));

// 健康状态颜色
export const HEALTH_COLORS = {
  green: '#10b981',
  yellow: '#f59e0b',
  red: '#ef4444',
} as const;

// 日程状态
export const SCHEDULE_STATUS = {
  pending: '待办',
  in_progress: '进行中',
  completed: '已完成',
  cancelled: '已取消',
} as const;

// Agent 名称
export const AGENTS = {
  manager: 'Manager Agent',
  intelligence: 'Intelligence Agent',
  crm: 'CRM Agent',
  project: 'Project Agent',
  strategy: 'Strategy Agent',
  planner: 'Planner Agent',
} as const;

// 图表颜色
export const CHART_COLORS = [
  '#3b82f6', // blue
  '#8b5cf6', // purple
  '#06b6d4', // cyan
  '#10b981', // green
  '#f59e0b', // orange
  '#ef4444', // red
];
```

- [ ] **Step 3: 创建工具函数**

创建 `lib/utils.ts`:
```typescript
import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

// 格式化日期
export function formatDate(date: string): string {
  return new Date(date).toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  });
}

// 格式化时间
export function formatDateTime(date: string): string {
  return new Date(date).toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  });
}

// 格式化金额
export function formatCurrency(value: number): string {
  return new Intl.NumberFormat('zh-CN', {
    style: 'currency',
    currency: 'CNY',
  }).format(value);
}

// 健康状态图标
export function getHealthIcon(health: 'green' | 'yellow' | 'red' | undefined): string {
  if (!health) return '⚪';
  return { green: '🟢', yellow: '🟡', red: '🔴' }[health];
}
```

- [ ] **Step 4: 提交 API 和常量**

```bash
git add frontend-nextjs/lib/
git commit -m "feat: 创建 API 客户端和常量定义

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 5: 配置 React Query 和 Zustand

**Files:**
- Create: `frontend-nextjs/lib/query-client.ts`
- Create: `frontend-nextjs/hooks/use-clients.ts`
- Create: `frontend-nextjs/hooks/use-projects.ts`
- Create: `frontend-nextjs/hooks/use-contacts.ts`
- Create: `frontend-nextjs/hooks/use-schedules.ts`
- Create: `frontend-nextjs/stores/theme-store.ts`

- [ ] **Step 1: 创建 React Query 客户端**

创建 `lib/query-client.ts`:
```typescript
import { QueryClient } from '@tanstack/react-query';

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

- [ ] **Step 2: 创建客户数据 Hook**

创建 `hooks/use-clients.ts`:
```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '@/lib/api';
import type { Client, ClientInput } from '@/lib/types';

export function useClients() {
  return useQuery({
    queryKey: ['clients'],
    queryFn: () => api.get<Client[]>('clients'),
  });
}

export function useClient(id: string) {
  return useQuery({
    queryKey: ['clients', id],
    queryFn: () => api.get<Client>(`clients/${id}`),
    enabled: !!id,
  });
}

export function useCreateClient() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: ClientInput) => api.post<Client>('clients', data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['clients'] });
    },
  });
}

export function useUpdateClient() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: ({ id, data }: { id: string; data: Partial<ClientInput> }) =>
      api.put<Client>(`clients/${id}`, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['clients'] });
    },
  });
}

export function useDeleteClient() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (id: string) => api.delete(`clients/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['clients'] });
    },
  });
}
```

- [ ] **Step 3: 创建项目数据 Hook**

创建 `hooks/use-projects.ts`:
```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '@/lib/api';
import type { Project, ProjectInput } from '@/lib/types';

export function useProjects() {
  return useQuery({
    queryKey: ['projects'],
    queryFn: () => api.get<Project[]>('projects'),
  });
}

export function useProject(id: string) {
  return useQuery({
    queryKey: ['projects', id],
    queryFn: () => api.get<Project>(`projects/${id}`),
    enabled: !!id,
  });
}

export function useCreateProject() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: ProjectInput) => api.post<Project>('projects', data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['projects'] });
    },
  });
}

export function useUpdateProject() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: ({ id, data }: { id: string; data: Partial<ProjectInput> }) =>
      api.put<Project>(`projects/${id}`, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['projects'] });
    },
  });
}

export function useDeleteProject() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (id: string) => api.delete(`projects/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['projects'] });
    },
  });
}
```

- [ ] **Step 4: 创建干系人和日程 Hook**

创建 `hooks/use-contacts.ts`:
```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '@/lib/api';
import type { Contact, ContactInput } from '@/lib/types';

export function useContacts() {
  return useQuery({
    queryKey: ['contacts'],
    queryFn: () => api.get<Contact[]>('contacts'),
  });
}

export function useCreateContact() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: ContactInput) => api.post<Contact>('contacts', data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['contacts'] });
    },
  });
}
```

创建 `hooks/use-schedules.ts`:
```typescript
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { api } from '@/lib/api';
import type { Schedule, ScheduleInput } from '@/lib/types';

export function useSchedules() {
  return useQuery({
    queryKey: ['schedules'],
    queryFn: () => api.get<Schedule[]>('schedules'),
  });
}

export function useCreateSchedule() {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: ScheduleInput) => api.post<Schedule>('schedules', data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['schedules'] });
    },
  });
}
```

- [ ] **Step 5: 创建主题状态 Store**

创建 `stores/theme-store.ts`:
```typescript
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

type Theme = 'dark' | 'light';

interface ThemeState {
  theme: Theme;
  setTheme: (theme: Theme) => void;
  toggleTheme: () => void;
}

export const useThemeStore = create<ThemeState>()(
  persist(
    (set) => ({
      theme: 'dark',
      setTheme: (theme) => set({ theme }),
      toggleTheme: () =>
        set((state) => ({ theme: state.theme === 'dark' ? 'light' : 'dark' })),
    }),
    {
      name: 'theme-storage',
    }
  )
);
```

- [ ] **Step 6: 提交数据层配置**

```bash
git add frontend-nextjs/lib/query-client.ts frontend-nextjs/hooks/ frontend-nextjs/stores/
git commit -m "feat: 配置 React Query 和 Zustand 数据管理

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 6: 创建左侧边栏布局

**Files:**
- Create: `frontend-nextjs/components/layout/sidebar.tsx`
- Create: `frontend-nextjs/components/layout/nav-item.tsx`
- Modify: `frontend-nextjs/app/layout.tsx`

- [ ] **Step 1: 创建导航项组件**

创建 `components/layout/nav-item.tsx`:
```typescript
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { cn } from '@/lib/utils';
import { LucideIcon } from 'lucide-react';

interface NavItemProps {
  href: string;
  icon: LucideIcon;
  label: string;
  collapsed?: boolean;
}

export function NavItem({ href, icon: Icon, label, collapsed }: NavItemProps) {
  const pathname = usePathname();
  const isActive = pathname === href || pathname.startsWith(`${href}/`);

  return (
    <Link
      href={href}
      className={cn(
        'flex items-center gap-3 rounded-lg px-3 py-2 transition-all hover:bg-secondary',
        isActive && 'bg-secondary text-primary',
        collapsed && 'justify-center px-2'
      )}
    >
      <Icon className="h-5 w-5 shrink-0" />
      {!collapsed && <span className="text-sm font-medium">{label}</span>}
    </Link>
  );
}
```

- [ ] **Step 2: 创建侧边栏组件**

创建 `components/layout/sidebar.tsx`:
```typescript
'use client';

import { useState } from 'react';
import { cn } from '@/lib/utils';
import { NavItem } from './nav-item';
import { 
  LayoutDashboard, 
  Users, 
  FolderKanban, 
  UserCircle, 
  Calendar, 
  Bot, 
  Settings,
  ChevronLeft,
  ChevronRight,
  Target
} from 'lucide-react';

const navItems = [
  { href: '/', icon: LayoutDashboard, label: '驾驶舱' },
  { href: '/clients', icon: Users, label: '客户管理' },
  { href: '/projects', icon: FolderKanban, label: '项目池' },
  { href: '/contacts', icon: UserCircle, label: '干系人' },
  { href: '/schedules', icon: Calendar, label: '日程规划' },
  { href: '/agents', icon: Bot, label: 'Agent动态' },
  { href: '/settings', icon: Settings, label: '设置' },
];

export function Sidebar() {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <aside
      className={cn(
        'fixed left-0 top-0 z-40 h-screen border-r border-border bg-card transition-all duration-300',
        collapsed ? 'w-16' : 'w-60'
      )}
    >
      {/* Logo */}
      <div className={cn(
        'flex h-16 items-center border-b border-border px-4',
        collapsed && 'justify-center'
      )}>
        <Target className="h-6 w-6 text-primary" />
        {!collapsed && (
          <span className="ml-2 text-lg font-semibold text-foreground">
            KA系统
          </span>
        )}
      </div>

      {/* Navigation */}
      <nav className="flex flex-col gap-1 p-2">
        {navItems.map((item) => (
          <NavItem
            key={item.href}
            href={item.href}
            icon={item.icon}
            label={item.label}
            collapsed={collapsed}
          />
        ))}
      </nav>

      {/* Collapse Button */}
      <button
        onClick={() => setCollapsed(!collapsed)}
        className={cn(
          'absolute bottom-4 flex items-center justify-center rounded-lg bg-secondary p-2 transition-all hover:bg-secondary/80',
          collapsed ? 'left-2' : 'right-2'
        )}
      >
        {collapsed ? (
          <ChevronRight className="h-4 w-4" />
        ) : (
          <ChevronLeft className="h-4 w-4" />
        )}
      </button>
    </aside>
  );
}
```

- [ ] **Step 3: 修改根布局**

修改 `app/layout.tsx`:
```typescript
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { Sidebar } from "@/components/layout/sidebar";
import { cn } from "@/lib/utils";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "KA大客户经营系统",
  description: "多体智能协作平台",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN" className="dark">
      <body className={cn(inter.className, "min-h-screen bg-background")}>
        <div className="flex min-h-screen">
          <Sidebar />
          <main className="flex-1 ml-60 p-6 transition-all duration-300">
            {children}
          </main>
        </div>
      </body>
    </html>
  );
}
```

- [ ] **Step 4: 验证布局**

```bash
cd frontend-nextjs
npm run dev
```

访问 http://localhost:3000，确认左侧边栏显示，导航项可点击。

- [ ] **Step 5: 提交布局组件**

```bash
git add frontend-nextjs/components/layout/ frontend-nextjs/app/layout.tsx
git commit -m "feat: 创建左侧边栏导航布局

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 7: 配置 React Query Provider

**Files:**
- Create: `frontend-nextjs/components/providers/query-provider.tsx`
- Modify: `frontend-nextjs/app/layout.tsx`

- [ ] **Step 1: 创建 Query Provider**

创建 `components/providers/query-provider.tsx`:
```typescript
'use client';

import { QueryClientProvider } from '@tanstack/react-query';
import { queryClient } from '@/lib/query-client';

export function QueryProvider({ children }: { children: React.ReactNode }) {
  return (
    <QueryClientProvider client={queryClient}>
      {children}
    </QueryClientProvider>
  );
}
```

- [ ] **Step 2: 添加 Provider 到布局**

修改 `app/layout.tsx`:
```typescript
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { Sidebar } from "@/components/layout/sidebar";
import { QueryProvider } from "@/components/providers/query-provider";
import { cn } from "@/lib/utils";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "KA大客户经营系统",
  description: "多体智能协作平台",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN" className="dark">
      <body className={cn(inter.className, "min-h-screen bg-background")}>
        <QueryProvider>
          <div className="flex min-h-screen">
            <Sidebar />
            <main className="flex-1 ml-60 p-6 transition-all duration-300">
              {children}
            </main>
          </div>
        </QueryProvider>
      </body>
    </html>
  );
}
```

- [ ] **Step 3: 提交 Provider 配置**

```bash
git add frontend-nextjs/components/providers/ frontend-nextjs/app/layout.tsx
git commit -m "feat: 配置 React Query Provider

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Phase 2: 核心页面开发

### Task 8: 创建共享组件

**Files:**
- Create: `frontend-nextjs/components/shared/loading-skeleton.tsx`
- Create: `frontend-nextjs/components/shared/empty-state.tsx`
- Create: `frontend-nextjs/components/shared/error-boundary.tsx`
- Create: `frontend-nextjs/components/data/data-table.tsx`
- Create: `frontend-nextjs/components/data/status-badge.tsx`
- Create: `frontend-nextjs/components/data/health-indicator.tsx`

- [ ] **Step 1: 创建加载骨架屏**

创建 `components/shared/loading-skeleton.tsx`:
```typescript
import { Skeleton } from '@/components/ui/skeleton';
import { cn } from '@/lib/utils';

interface LoadingSkeletonProps {
  count?: number;
  className?: string;
}

export function TableSkeleton({ count = 5, className }: LoadingSkeletonProps) {
  return (
    <div className={cn('space-y-3', className)}>
      {Array.from({ length: count }).map((_, i) => (
        <Skeleton key={i} className="h-12 w-full" />
      ))}
    </div>
  );
}

export function CardSkeleton() {
  return (
    <div className="rounded-lg border border-border bg-card p-4">
      <Skeleton className="h-4 w-24 mb-2" />
      <Skeleton className="h-8 w-16" />
    </div>
  );
}

export function PageSkeleton() {
  return (
    <div className="space-y-6">
      <Skeleton className="h-8 w-48" />
      <div className="grid grid-cols-4 gap-4">
        {Array.from({ length: 4 }).map((_, i) => (
          <CardSkeleton key={i} />
        ))}
      </div>
      <Skeleton className="h-64 w-full" />
    </div>
  );
}
```

- [ ] **Step 2: 创建空状态提示**

创建 `components/shared/empty-state.tsx`:
```typescript
import { LucideIcon } from 'lucide-react';
import { cn } from '@/lib/utils';

interface EmptyStateProps {
  icon: LucideIcon;
  title: string;
  description?: string;
  action?: React.ReactNode;
  className?: string;
}

export function EmptyState({
  icon: Icon,
  title,
  description,
  action,
  className,
}: EmptyStateProps) {
  return (
    <div className={cn('flex flex-col items-center justify-center p-8', className)}>
      <Icon className="h-12 w-12 text-muted-foreground mb-4" />
      <h3 className="text-lg font-medium text-foreground mb-1">{title}</h3>
      {description && (
        <p className="text-sm text-muted-foreground mb-4">{description}</p>
      )}
      {action}
    </div>
  );
}
```

- [ ] **Step 3: 创建数据表格组件**

创建 `components/data/data-table.tsx`:
```typescript
'use client';

import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { cn } from '@/lib/utils';

interface Column<T> {
  key: string;
  header: string;
  render?: (item: T) => React.ReactNode;
  className?: string;
}

interface DataTableProps<T> {
  data: T[];
  columns: Column<T>[];
  onRowClick?: (item: T) => void;
  className?: string;
}

export function DataTable<T extends { id: string }>({
  data,
  columns,
  onRowClick,
  className,
}: DataTableProps<T>) {
  return (
    <div className={cn('rounded-lg border border-border', className)}>
      <Table>
        <TableHeader>
          <TableRow className="hover:bg-transparent">
            {columns.map((col) => (
              <TableHead key={col.key} className={col.className}>
                {col.header}
              </TableHead>
            ))}
          </TableRow>
        </TableHeader>
        <TableBody>
          {data.map((item) => (
            <TableRow
              key={item.id}
              onClick={() => onRowClick?.(item)}
              className={cn(onRowClick && 'cursor-pointer')}
            >
              {columns.map((col) => (
                <TableCell key={col.key} className={col.className}>
                  {col.render
                    ? col.render(item)
                    : String((item as Record<string, unknown>)[col.key] ?? '')}
                </TableCell>
              ))}
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </div>
  );
}
```

- [ ] **Step 4: 创建状态徽章组件**

创建 `components/data/status-badge.tsx`:
```typescript
import { Badge } from '@/components/ui/badge';
import { cn } from '@/lib/utils';
import { SCHEDULE_STATUS } from '@/lib/constants';

interface StatusBadgeProps {
  status: keyof typeof SCHEDULE_STATUS;
  className?: string;
}

export function StatusBadge({ status, className }: StatusBadgeProps) {
  const statusConfig = {
    pending: { label: SCHEDULE_STATUS.pending, variant: 'secondary' },
    in_progress: { label: SCHEDULE_STATUS.in_progress, variant: 'default' },
    completed: { label: SCHEDULE_STATUS.completed, variant: 'outline' },
    cancelled: { label: SCHEDULE_STATUS.cancelled, variant: 'destructive' },
  };

  const config = statusConfig[status];

  return (
    <Badge variant={config.variant as 'default' | 'secondary' | 'outline' | 'destructive'} className={className}>
      {config.label}
    </Badge>
  );
}
```

- [ ] **Step 5: 创建健康状态指示器**

创建 `components/data/health-indicator.tsx`:
```typescript
import { HEALTH_COLORS } from '@/lib/constants';
import { cn } from '@/lib/utils';

interface HealthIndicatorProps {
  health?: 'green' | 'yellow' | 'red';
  size?: 'sm' | 'md' | 'lg';
  className?: string;
}

export function HealthIndicator({ health, size = 'md', className }: HealthIndicatorProps) {
  const sizeClasses = {
    sm: 'h-2 w-2',
    md: 'h-3 w-3',
    lg: 'h-4 w-4',
  };

  const color = health ? HEALTH_COLORS[health] : '#71717a';

  return (
    <span
      className={cn(
        'inline-block rounded-full',
        sizeClasses[size],
        className
      )}
      style={{ backgroundColor: color }}
    />
  );
}
```

- [ ] **Step 6: 提交共享组件**

```bash
git add frontend-nextjs/components/shared/ frontend-nextjs/components/data/
git commit -m "feat: 创建共享组件（骨架屏、空状态、数据表格、状态徽章）

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 9: 创建驾驶舱首页

**Files:**
- Create: `frontend-nextjs/components/dashboard/kpi-card.tsx`
- Create: `frontend-nextjs/components/dashboard/pipeline-chart.tsx`
- Modify: `frontend-nextjs/app/page.tsx`

- [ ] **Step 1: 创建 KPI 卡片组件**

创建 `components/dashboard/kpi-card.tsx`:
```typescript
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { LucideIcon } from 'lucide-react';
import { Skeleton } from '@/components/ui/skeleton';
import { cn } from '@/lib/utils';

interface KPICardProps {
  title: string;
  value: number | string;
  icon: LucideIcon;
  description?: string;
  loading?: boolean;
  className?: string;
}

export function KPICard({ title, value, icon: Icon, description, loading, className }: KPICardProps) {
  return (
    <Card className={cn('bg-card border-border', className)}>
      <CardHeader className="flex flex-row items-center justify-between pb-2">
        <CardTitle className="text-sm font-medium text-muted-foreground">
          {title}
        </CardTitle>
        <Icon className="h-5 w-5 text-primary" />
      </CardHeader>
      <CardContent>
        {loading ? (
          <Skeleton className="h-7 w-16" />
        ) : (
          <div className="text-2xl font-bold text-foreground">{value}</div>
        )}
        {description && !loading && (
          <p className="text-xs text-muted-foreground mt-1">{description}</p>
        )}
      </CardContent>
    </Card>
  );
}
```

- [ ] **Step 2: 创建阶段分布图表**

创建 `components/dashboard/pipeline-chart.tsx`:
```typescript
'use client';

import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import type { Project } from '@/lib/types';
import { STAGES, CHART_COLORS } from '@/lib/constants';

interface PipelineChartProps {
  projects: Project[];
}

export function PipelineChart({ projects }: PipelineChartProps) {
  // 统计各阶段项目数量
  const stageCounts = Object.entries(STAGES).map(([stage, label], index) => ({
    stage: label,
    count: projects.filter((p) => p.stage === Number(stage)).length,
    fill: CHART_COLORS[index % CHART_COLORS.length],
  }));

  return (
    <ResponsiveContainer width="100%" height={300}>
      <BarChart data={stageCounts}>
        <XAxis 
          dataKey="stage" 
          tick={{ fill: '#71717a', fontSize: 12 }}
          axisLine={{ stroke: '#27272a' }}
        />
        <YAxis 
          tick={{ fill: '#71717a', fontSize: 12 }}
          axisLine={{ stroke: '#27272a' }}
        />
        <Tooltip
          contentStyle={{
            backgroundColor: '#18181b',
            border: '1px solid #27272a',
            borderRadius: '8px',
          }}
          labelStyle={{ color: '#fafafa' }}
          itemStyle={{ color: '#a1a1aa' }}
        />
        <Bar dataKey="count" fill="#3b82f6" radius={[4, 4, 0, 0]} />
      </BarChart>
    </ResponsiveContainer>
  );
}
```

- [ ] **Step 3: 创建驾驶舱首页**

修改 `app/page.tsx`:
```typescript
'use client';

import { KPICard } from '@/components/dashboard/kpi-card';
import { PipelineChart } from '@/components/dashboard/pipeline-chart';
import { PageSkeleton } from '@/components/shared/loading-skeleton';
import { useClients } from '@/hooks/use-clients';
import { useProjects } from '@/hooks/use-projects';
import { useContacts } from '@/hooks/use-contacts';
import { useSchedules } from '@/hooks/use-schedules';
import { LayoutDashboard, Users, FolderKanban, Calendar, Activity } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

export default function DashboardPage() {
  const { data: clients, isLoading: clientsLoading } = useClients();
  const { data: projects, isLoading: projectsLoading } = useProjects();
  const { data: contacts, isLoading: contactsLoading } = useContacts();
  const { data: schedules, isLoading: schedulesLoading } = useSchedules();

  const isLoading = clientsLoading || projectsLoading || contactsLoading || schedulesLoading;

  if (isLoading) {
    return <PageSkeleton />;
  }

  const activeProjects = projects?.filter((p) => p.stage <= 6).length ?? 0;
  const pendingTasks = schedules?.filter((s) => s.status === 'pending').length ?? 0;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-foreground">数据驾驶舱</h1>
        <p className="text-muted-foreground">KA大客户经营系统全局概览</p>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <KPICard
          title="活跃项目"
          value={activeProjects}
          icon={FolderKanban}
          description="阶段1-6的项目"
        />
        <KPICard
          title="客户总数"
          value={clients?.length ?? 0}
          icon={Users}
        />
        <KPICard
          title="干系人"
          value={contacts?.length ?? 0}
          icon={Activity}
        />
        <KPICard
          title="待办任务"
          value={pendingTasks}
          icon={Calendar}
        />
      </div>

      {/* Pipeline Chart */}
      <Card className="bg-card border-border">
        <CardHeader>
          <CardTitle className="text-foreground">项目阶段分布</CardTitle>
        </CardHeader>
        <CardContent>
          {projects && <PipelineChart projects={projects} />}
        </CardContent>
      </Card>

      {/* Recent Projects */}
      <Card className="bg-card border-border">
        <CardHeader>
          <CardTitle className="text-foreground">最近项目</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {projects?.slice(0, 5).map((project) => (
              <div key={project.id} className="flex items-center justify-between p-3 rounded-lg bg-secondary">
                <span className="font-medium text-foreground">{project.name}</span>
                <span className="text-sm text-muted-foreground">
                  {STAGES[project.stage as keyof typeof STAGES]}阶段
                </span>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
```

- [ ] **Step 4: 提交驾驶舱页面**

```bash
git add frontend-nextjs/components/dashboard/ frontend-nextjs/app/page.tsx
git commit -m "feat: 创建驾驶舱首页（KPI卡片 + 阶段分布图表）

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 10: 创建客户管理页

**Files:**
- Create: `frontend-nextjs/app/clients/page.tsx`
- Create: `frontend-nextjs/components/forms/client-form.tsx`

- [ ] **Step 1: 创建客户表单组件**

创建 `components/forms/client-form.tsx`:
```typescript
'use client';

import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { ClientInput } from '@/lib/types';

interface ClientFormProps {
  onSubmit: (data: ClientInput) => void;
  initialData?: Partial<ClientInput>;
  isEditing?: boolean;
}

export function ClientForm({ onSubmit, initialData, isEditing }: ClientFormProps) {
  const { register, handleSubmit } = useForm<ClientInput>({
    defaultValues: initialData,
  });

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">
          {isEditing ? '编辑客户' : '新增客户'}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="name" className="text-foreground">客户名称</Label>
            <Input
              id="name"
              {...register('name', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入客户名称"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="industry" className="text-foreground">行业</Label>
            <Input
              id="industry"
              {...register('industry')}
              className="bg-secondary border-border"
              placeholder="输入行业"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="region" className="text-foreground">地区</Label>
            <Input
              id="region"
              {...register('region')}
              className="bg-secondary border-border"
              placeholder="输入地区"
            />
          </div>

          <Button type="submit" className="w-full">
            {isEditing ? '更新' : '创建'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
```

- [ ] **Step 2: 创建客户管理页面**

创建 `app/clients/page.tsx`:
```typescript
'use client';

import { useState } from 'react';
import { DataTable } from '@/components/data/data-table';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ClientForm } from '@/components/forms/client-form';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { useClients, useCreateClient, useUpdateClient, useDeleteClient } from '@/hooks/use-clients';
import type { Client, ClientInput } from '@/lib/types';
import { formatDate } from '@/lib/utils';
import { Users, Plus, Pencil, Trash2 } from 'lucide-react';

export default function ClientsPage() {
  const { data: clients, isLoading } = useClients();
  const createClient = useCreateClient();
  const updateClient = useUpdateClient();
  const deleteClient = useDeleteClient();
  
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingClient, setEditingClient] = useState<Client | null>(null);

  const handleCreate = (data: ClientInput) => {
    createClient.mutate(data);
    setDialogOpen(false);
  };

  const handleUpdate = (data: ClientInput) => {
    if (editingClient) {
      updateClient.mutate({ id: editingClient.id, data });
      setEditingClient(null);
      setDialogOpen(false);
    }
  };

  const handleDelete = (id: string) => {
    if (confirm('确定要删除此客户吗？')) {
      deleteClient.mutate(id);
    }
  };

  const columns = [
    { key: 'name', header: '客户名称' },
    { key: 'industry', header: '行业' },
    { key: 'region', header: '地区' },
    {
      key: 'created_at',
      header: '创建时间',
      render: (item: Client) => formatDate(item.created_at),
    },
    {
      key: 'actions',
      header: '操作',
      render: (item: Client) => (
        <div className="flex gap-2">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => {
              setEditingClient(item);
              setDialogOpen(true);
            }}
          >
            <Pencil className="h-4 w-4" />
          </Button>
          <Button
            variant="ghost"
            size="sm"
            onClick={() => handleDelete(item.id)}
          >
            <Trash2 className="h-4 w-4 text-destructive" />
          </Button>
        </div>
      ),
    },
  ];

  if (isLoading) {
    return <TableSkeleton count={5} />;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-foreground">客户管理</h1>
          <p className="text-muted-foreground">管理所有客户信息</p>
        </div>

        <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
          <DialogTrigger asChild>
            <Button onClick={() => setEditingClient(null)}>
              <Plus className="h-4 w-4 mr-2" />
              新增客户
            </Button>
          </DialogTrigger>
          <DialogContent className="bg-card border-border">
            <DialogHeader>
              <DialogTitle className="text-foreground">
                {editingClient ? '编辑客户' : '新增客户'}
              </DialogTitle>
            </DialogHeader>
            <ClientForm
              onSubmit={editingClient ? handleUpdate : handleCreate}
              initialData={editingClient}
              isEditing={!!editingClient}
            />
          </DialogContent>
        </Dialog>
      </div>

      {clients && clients.length > 0 ? (
        <DataTable data={clients} columns={columns} />
      ) : (
        <EmptyState
          icon={Users}
          title="暂无客户"
          description="点击上方按钮添加第一个客户"
        />
      )}
    </div>
  );
}
```

- [ ] **Step 3: 提交客户管理页**

```bash
git add frontend-nextjs/app/clients/ frontend-nextjs/components/forms/client-form.tsx
git commit -m "feat: 创建客户管理页（表格 + 表单 + CRUD操作）

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 11: 创建项目池管理页

**Files:**
- Create: `frontend-nextjs/app/projects/page.tsx`
- Create: `frontend-nextjs/components/data/stage-progress.tsx`
- Create: `frontend-nextjs/components/forms/project-form.tsx`

- [ ] **Step 1: 创建阶段进度条组件**

创建 `components/data/stage-progress.tsx`:
```typescript
import { cn } from '@/lib/utils';
import { STAGES, CHART_COLORS } from '@/lib/constants';

interface StageProgressProps {
  currentStage: number;
  className?: string;
}

export function StageProgress({ currentStage, className }: StageProgressProps) {
  return (
    <div className={cn('flex items-center gap-1', className)}>
      {Object.entries(STAGES).map(([stage], index) => (
        <div
          key={stage}
          className={cn(
            'h-2 w-8 rounded-full transition-all',
            Number(stage) <= currentStage
              ? 'bg-primary'
              : 'bg-secondary'
          )}
          style={{
            backgroundColor: Number(stage) <= currentStage
              ? CHART_COLORS[index % CHART_COLORS.length]
              : undefined,
          }}
        />
      ))}
    </div>
  );
}
```

- [ ] **Step 2: 创建项目表单组件**

创建 `components/forms/project-form.tsx`:
```typescript
'use client';

import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { ProjectInput } from '@/lib/types';
import { STAGE_OPTIONS } from '@/lib/constants';

interface ProjectFormProps {
  onSubmit: (data: ProjectInput) => void;
  initialData?: Partial<ProjectInput>;
  isEditing?: boolean;
}

export function ProjectForm({ onSubmit, initialData, isEditing }: ProjectFormProps) {
  const { register, handleSubmit, setValue } = useForm<ProjectInput>({
    defaultValues: {
      ...initialData,
      stage: initialData?.stage ?? 1,
      health_rating: initialData?.health_rating ?? 'green',
    },
  });

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">
          {isEditing ? '编辑项目' : '新增项目'}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="name" className="text-foreground">项目名称</Label>
            <Input
              id="name"
              {...register('name', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入项目名称"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="stage" className="text-foreground">阶段</Label>
            <Select
              defaultValue={String(initialData?.stage ?? 1)}
              onValueChange={(value) => setValue('stage', Number(value))}
            >
              <SelectTrigger className="bg-secondary border-border">
                <SelectValue />
              </SelectTrigger>
              <SelectContent className="bg-card border-border">
                {STAGE_OPTIONS.map((option) => (
                  <SelectItem key={option.value} value={String(option.value)}>
                    {option.label}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>

          <div className="space-y-2">
            <Label htmlFor="health_rating" className="text-foreground">健康状态</Label>
            <Select
              defaultValue={initialData?.health_rating ?? 'green'}
              onValueChange={(value) => setValue('health_rating', value as 'green' | 'yellow' | 'red')}
            >
              <SelectTrigger className="bg-secondary border-border">
                <SelectValue />
              </SelectTrigger>
              <SelectContent className="bg-card border-border">
                <SelectItem value="green">🟢 健康</SelectItem>
                <SelectItem value="yellow">🟡 警告</SelectItem>
                <SelectItem value="red">🔴 危险</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div className="space-y-2">
            <Label htmlFor="owner" className="text-foreground">负责人</Label>
            <Input
              id="owner"
              {...register('owner')}
              className="bg-secondary border-border"
              placeholder="输入负责人"
            />
          </div>

          <Button type="submit" className="w-full">
            {isEditing ? '更新' : '创建'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
```

- [ ] **Step 3: 创建项目池管理页面**

创建 `app/projects/page.tsx`:
```typescript
'use client';

import { useState } from 'react';
import { DataTable } from '@/components/data/data-table';
import { HealthIndicator } from '@/components/data/health-indicator';
import { StageProgress } from '@/components/data/stage-progress';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ProjectForm } from '@/components/forms/project-form';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { useProjects, useCreateProject, useUpdateProject, useDeleteProject } from '@/hooks/use-projects';
import type { Project, ProjectInput } from '@/lib/types';
import { STAGES, STAGE_OPTIONS } from '@/lib/constants';
import { FolderKanban, Plus, Pencil, Trash2 } from 'lucide-react';

export default function ProjectsPage() {
  const { data: projects, isLoading } = useProjects();
  const createProject = useCreateProject();
  const updateProject = useUpdateProject();
  const deleteProject = useDeleteProject();
  
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingProject, setEditingProject] = useState<Project | null>(null);
  const [stageFilter, setStageFilter] = useState<string>('all');

  const handleCreate = (data: ProjectInput) => {
    createProject.mutate(data);
    setDialogOpen(false);
  };

  const handleUpdate = (data: ProjectInput) => {
    if (editingProject) {
      updateProject.mutate({ id: editingProject.id, data });
      setEditingProject(null);
      setDialogOpen(false);
    }
  };

  const handleDelete = (id: string) => {
    if (confirm('确定要删除此项目吗？')) {
      deleteProject.mutate(id);
    }
  };

  const filteredProjects = stageFilter === 'all'
    ? projects
    : projects?.filter((p) => p.stage === Number(stageFilter));

  const columns = [
    { key: 'name', header: '项目名称' },
    {
      key: 'stage',
      header: '阶段',
      render: (item: Project) => (
        <div className="flex items-center gap-2">
          <StageProgress currentStage={item.stage} />
          <span className="text-sm text-muted-foreground">
            {STAGES[item.stage as keyof typeof STAGES]}
          </span>
        </div>
      ),
    },
    {
      key: 'health_rating',
      header: '健康',
      render: (item: Project) => (
        <HealthIndicator health={item.health_rating} />
      ),
    },
    { key: 'owner', header: '负责人' },
    {
      key: 'actions',
      header: '操作',
      render: (item: Project) => (
        <div className="flex gap-2">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => {
              setEditingProject(item);
              setDialogOpen(true);
            }}
          >
            <Pencil className="h-4 w-4" />
          </Button>
          <Button
            variant="ghost"
            size="sm"
            onClick={() => handleDelete(item.id)}
          >
            <Trash2 className="h-4 w-4 text-destructive" />
          </Button>
        </div>
      ),
    },
  ];

  if (isLoading) {
    return <TableSkeleton count={5} />;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-foreground">项目池</h1>
          <p className="text-muted-foreground">管理所有项目（7阶段流水线）</p>
        </div>

        <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
          <DialogTrigger asChild>
            <Button onClick={() => setEditingProject(null)}>
              <Plus className="h-4 w-4 mr-2" />
              新增项目
            </Button>
          </DialogTrigger>
          <DialogContent className="bg-card border-border">
            <DialogHeader>
              <DialogTitle className="text-foreground">
                {editingProject ? '编辑项目' : '新增项目'}
              </DialogTitle>
            </DialogHeader>
            <ProjectForm
              onSubmit={editingProject ? handleUpdate : handleCreate}
              initialData={editingProject}
              isEditing={!!editingProject}
            />
          </DialogContent>
        </Dialog>
      </div>

      {/* Filter */}
      <div className="flex items-center gap-4">
        <span className="text-sm text-muted-foreground">阶段筛选：</span>
        <Select value={stageFilter} onValueChange={setStageFilter}>
          <SelectTrigger className="w-32 bg-secondary border-border">
            <SelectValue />
          </SelectTrigger>
          <SelectContent className="bg-card border-border">
            <SelectItem value="all">全部</SelectItem>
            {STAGE_OPTIONS.map((option) => (
              <SelectItem key={option.value} value={String(option.value)}>
                {option.label}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>

      {filteredProjects && filteredProjects.length > 0 ? (
        <DataTable data={filteredProjects} columns={columns} />
      ) : (
        <EmptyState
          icon={FolderKanban}
          title="暂无项目"
          description="点击上方按钮添加第一个项目"
        />
      )}
    </div>
  );
}
```

- [ ] **Step 4: 提交项目池管理页**

```bash
git add frontend-nextjs/app/projects/ frontend-nextjs/components/data/stage-progress.tsx frontend-nextjs/components/forms/project-form.tsx
git commit -m "feat: 创建项目池管理页（7阶段流水线 + 健康状态）

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 12: 创建干系人页和日程规划页

**Files:**
- Create: `frontend-nextjs/app/contacts/page.tsx`
- Create: `frontend-nextjs/app/schedules/page.tsx`
- Create: `frontend-nextjs/components/forms/contact-form.tsx`
- Create: `frontend-nextjs/components/forms/schedule-form.tsx`
- Create: `frontend-nextjs/components/features/ical-subscribe.tsx`

- [ ] **Step 1: 创建干系人表单**

创建 `components/forms/contact-form.tsx`:
```typescript
'use client';

import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { ContactInput } from '@/lib/types';

interface ContactFormProps {
  onSubmit: (data: ContactInput) => void;
  initialData?: Partial<ContactInput>;
  isEditing?: boolean;
}

export function ContactForm({ onSubmit, initialData, isEditing }: ContactFormProps) {
  const { register, handleSubmit } = useForm<ContactInput>({
    defaultValues: initialData,
  });

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">
          {isEditing ? '编辑干系人' : '新增干系人'}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="name" className="text-foreground">姓名</Label>
            <Input
              id="name"
              {...register('name', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入姓名"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="title" className="text-foreground">职位</Label>
            <Input
              id="title"
              {...register('title')}
              className="bg-secondary border-border"
              placeholder="输入职位"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="department" className="text-foreground">部门</Label>
            <Input
              id="department"
              {...register('department')}
              className="bg-secondary border-border"
              placeholder="输入部门"
            />
          </div>

          <Button type="submit" className="w-full">
            {isEditing ? '更新' : '创建'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}
```

- [ ] **Step 2: 创建干系人页面**

创建 `app/contacts/page.tsx`:
```typescript
'use client';

import { useState } from 'react';
import { DataTable } from '@/components/data/data-table';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ContactForm } from '@/components/forms/contact-form';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { useContacts, useCreateContact } from '@/hooks/use-contacts';
import type { Contact, ContactInput } from '@/lib/types';
import { UserCircle, Plus } from 'lucide-react';

export default function ContactsPage() {
  const { data: contacts, isLoading } = useContacts();
  const createContact = useCreateContact();
  
  const [dialogOpen, setDialogOpen] = useState(false);

  const handleCreate = (data: ContactInput) => {
    createContact.mutate(data);
    setDialogOpen(false);
  };

  const columns = [
    { key: 'name', header: '姓名' },
    { key: 'title', header: '职位' },
    { key: 'department', header: '部门' },
    {
      key: 'influence_level',
      header: '影响力',
      render: (item: Contact) => item.influence_level ? `${item.influence_level}/5` : '-',
    },
  ];

  if (isLoading) {
    return <TableSkeleton count={5} />;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-foreground">干系人图谱</h1>
          <p className="text-muted-foreground">管理客户干系人信息</p>
        </div>

        <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
          <DialogTrigger asChild>
            <Button>
              <Plus className="h-4 w-4 mr-2" />
              新增干系人
            </Button>
          </DialogTrigger>
          <DialogContent className="bg-card border-border">
            <DialogHeader>
              <DialogTitle className="text-foreground">新增干系人</DialogTitle>
            </DialogHeader>
            <ContactForm onSubmit={handleCreate} />
          </DialogContent>
        </Dialog>
      </div>

      {contacts && contacts.length > 0 ? (
        <DataTable data={contacts} columns={columns} />
      ) : (
        <EmptyState
          icon={UserCircle}
          title="暂无干系人"
          description="点击上方按钮添加干系人"
        />
      )}
    </div>
  );
}
```

- [ ] **Step 3: 创建 iCal 订阅组件**

创建 `components/features/ical-subscribe.tsx`:
```typescript
'use client';

import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Copy, ExternalLink } from 'lucide-react';

interface ICalSubscribeProps {
  assignee?: string;
}

export function ICalSubscribe({ assignee }: ICalSubscribeProps) {
  const baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';
  const subscribeUrl = assignee
    ? `${baseUrl}/schedules/ical/${assignee}`
    : `${baseUrl}/schedules/ical`;

  const handleCopy = () => {
    navigator.clipboard.writeText(subscribeUrl);
  };

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">iCal 订阅</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-sm text-muted-foreground">
          将此链接复制到日历应用（macOS/iOS、Outlook、Google Calendar 等）即可订阅日程。
        </p>
        
        <div className="flex items-center gap-2">
          <Input
            value={subscribeUrl}
            readOnly
            className="bg-secondary border-border"
          />
          <Button variant="outline" size="sm" onClick={handleCopy}>
            <Copy className="h-4 w-4" />
          </Button>
        </div>

        <Button variant="outline" className="w-full" asChild>
          <a href={subscribeUrl} target="_blank" rel="noopener noreferrer">
            <ExternalLink className="h-4 w-4 mr-2" />
            打开订阅链接
          </a>
        </Button>
      </CardContent>
    </Card>
  );
}
```

- [ ] **Step 4: 创建日程规划页面**

创建 `app/schedules/page.tsx`:
```typescript
'use client';

import { useState } from 'react';
import { DataTable } from '@/components/data/data-table';
import { StatusBadge } from '@/components/data/status-badge';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ICalSubscribe } from '@/components/features/ical-subscribe';
import { useSchedules } from '@/hooks/use-schedules';
import type { Schedule } from '@/lib/types';
import { formatDateTime } from '@/lib/utils';
import { Calendar } from 'lucide-react';

export default function SchedulesPage() {
  const { data: schedules, isLoading } = useSchedules();

  const columns = [
    { key: 'title', header: '任务标题' },
    { key: 'assignee', header: '负责人' },
    {
      key: 'start_time',
      header: '开始时间',
      render: (item: Schedule) => formatDateTime(item.start_time),
    },
    {
      key: 'end_time',
      header: '结束时间',
      render: (item: Schedule) => formatDateTime(item.end_time),
    },
    {
      key: 'status',
      header: '状态',
      render: (item: Schedule) => <StatusBadge status={item.status} />,
    },
  ];

  if (isLoading) {
    return <TableSkeleton count={5} />;
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-foreground">日程规划</h1>
        <p className="text-muted-foreground">管理任务日程与iCal订阅</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          {schedules && schedules.length > 0 ? (
            <DataTable data={schedules} columns={columns} />
          ) : (
            <EmptyState
              icon={Calendar}
              title="暂无日程"
              description="日程数据将在这里显示"
            />
          )}
        </div>

        <div>
          <ICalSubscribe />
        </div>
      </div>
    </div>
  );
}
```

- [ ] **Step 5: 提交干系人和日程页**

```bash
git add frontend-nextjs/app/contacts/ frontend-nextjs/app/schedules/ frontend-nextjs/components/forms/contact-form.tsx frontend-nextjs/components/features/ical-subscribe.tsx
git commit -m "feat: 创建干系人和日程规划页

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Phase 3: 交互增强

### Task 13: 创建 Agent 动态页

**Files:**
- Create: `frontend-nextjs/app/agents/page.tsx`
- Create: `frontend-nextjs/components/dashboard/agent-timeline.tsx`

- [ ] **Step 1: 创建 Agent 时间轴组件**

创建 `components/dashboard/agent-timeline.tsx`:
```typescript
'use client';

import { Card, CardContent } from '@/components/ui/card';
import { AGENTS } from '@/lib/constants';
import { Bot, Activity, Users, FolderKanban, FileText, Calendar } from 'lucide-react';
import { cn } from '@/lib/utils';

const agentIcons = {
  manager: Bot,
  intelligence: Activity,
  crm: Users,
  project: FolderKanban,
  strategy: FileText,
  planner: Calendar,
};

interface AgentTimelineItem {
  id: string;
  agent: keyof typeof AGENTS;
  action: string;
  timestamp: string;
  status: 'success' | 'processing' | 'error';
}

interface AgentTimelineProps {
  items: AgentTimelineItem[];
}

export function AgentTimeline({ items }: AgentTimelineProps) {
  return (
    <div className="space-y-4">
      {items.map((item) => {
        const Icon = agentIcons[item.agent] || Bot;
        
        return (
          <div
            key={item.id}
            className="flex items-start gap-4 p-4 rounded-lg bg-card border border-border"
          >
            <div className={cn(
              'flex items-center justify-center h-10 w-10 rounded-full',
              item.status === 'success' ? 'bg-primary/20 text-primary' :
              item.status === 'processing' ? 'bg-accent/20 text-accent' :
              'bg-destructive/20 text-destructive'
            )}>
              <Icon className="h-5 w-5" />
            </div>
            
            <div className="flex-1">
              <div className="flex items-center justify-between">
                <span className="font-medium text-foreground">
                  {AGENTS[item.agent]}
                </span>
                <span className="text-xs text-muted-foreground">
                  {item.timestamp}
                </span>
              </div>
              <p className="text-sm text-muted-foreground mt-1">
                {item.action}
              </p>
            </div>
            
            <div className={cn(
              'h-2 w-2 rounded-full',
              item.status === 'success' ? 'bg-primary' :
              item.status === 'processing' ? 'bg-accent animate-pulse' :
              'bg-destructive'
            )} />
          </div>
        );
      })}
    </div>
  );
}

// 临时模拟数据
export function AgentTimelineDemo() {
  const mockItems: AgentTimelineItem[] = [
    {
      id: '1',
      agent: 'manager',
      action: '识别用户意图，分发任务到 CRM Agent',
      timestamp: '10:30:15',
      status: 'success',
    },
    {
      id: '2',
      agent: 'crm',
      action: '从会议纪要抽取干系人实体：张总（CTO）、李经理（采购部）',
      timestamp: '10:30:20',
      status: 'success',
    },
    {
      id: '3',
      agent: 'project',
      action: '更新项目「华为云POC」阶段：商机 → POC',
      timestamp: '10:31:05',
      status: 'processing',
    },
  ];

  return <AgentTimeline items={mockItems} />;
}
```

- [ ] **Step 2: 创建 Agent 动态页面**

创建 `app/agents/page.tsx`:
```typescript
'use client';

import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { AgentTimelineDemo } from '@/components/dashboard/agent-timeline';
import { AGENTS } from '@/lib/constants';
import { Bot, Activity, Users, FolderKanban, FileText, Calendar } from 'lucide-react';

const agentCards = [
  { key: 'manager', icon: Bot, label: AGENTS.manager, description: '意图识别与任务分发' },
  { key: 'intelligence', icon: Activity, label: AGENTS.intelligence, description: '情报监控与线索捕获' },
  { key: 'crm', icon: Users, label: AGENTS.crm, description: '干系人图谱构建' },
  { key: 'project', icon: FolderKanban, label: AGENTS.project, description: '7阶段生命周期控制' },
  { key: 'strategy', icon: FileText, label: AGENTS.strategy, description: '文档生成与RAG' },
  { key: 'planner', icon: Calendar, label: AGENTS.planner, description: '日程调度与iCal输出' },
];

export default function AgentsPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-foreground">Agent 动态</h1>
        <p className="text-muted-foreground">多智能体协作状态与活动日志</p>
      </div>

      {/* Agent Status Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {agentCards.map((agent) => (
          <Card key={agent.key} className="bg-card border-border">
            <CardHeader className="flex flex-row items-center justify-between pb-2">
              <CardTitle className="text-sm font-medium text-muted-foreground">
                {agent.label}
              </CardTitle>
              <agent.icon className="h-5 w-5 text-primary" />
            </CardHeader>
            <CardContent>
              <p className="text-xs text-muted-foreground">{agent.description}</p>
              <div className="flex items-center gap-2 mt-2">
                <span className="h-2 w-2 rounded-full bg-primary animate-pulse" />
                <span className="text-xs text-primary">运行中</span>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Timeline */}
      <Card className="bg-card border-border">
        <CardHeader>
          <CardTitle className="text-foreground">活动日志</CardTitle>
        </CardHeader>
        <CardContent>
          <AgentTimelineDemo />
        </CardContent>
      </Card>
    </div>
  );
}
```

- [ ] **Step 3: 提交 Agent 动态页**

```bash
git add frontend-nextjs/app/agents/ frontend-nextjs/components/dashboard/agent-timeline.tsx
git commit -m "feat: 创建 Agent 动态页（时间轴 + 状态卡片）

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 14: 创建设置页和主题切换

**Files:**
- Create: `frontend-nextjs/app/settings/page.tsx`
- Create: `frontend-nextjs/components/shared/theme-toggle.tsx`

- [ ] **Step 1: 创建主题切换组件**

创建 `components/shared/theme-toggle.tsx`:
```typescript
'use client';

import { Button } from '@/components/ui/button';
import { Moon, Sun } from 'lucide-react';
import { useThemeStore } from '@/stores/theme-store';

export function ThemeToggle() {
  const { theme, toggleTheme } = useThemeStore();

  return (
    <Button
      variant="outline"
      size="sm"
      onClick={toggleTheme}
      className="gap-2"
    >
      {theme === 'dark' ? (
        <Sun className="h-4 w-4" />
      ) : (
        <Moon className="h-4 w-4" />
      )}
      {theme === 'dark' ? '亮色' : '暗色'}
    </Button>
  );
}
```

- [ ] **Step 2: 创建设置页面**

创建 `app/settings/page.tsx`:
```typescript
'use client';

import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { ThemeToggle } from '@/components/shared/theme-toggle';
import { Settings, Server } from 'lucide-react';
import { useEffect, useState } from 'react';

export default function SettingsPage() {
  const [apiStatus, setApiStatus] = useState<'checking' | 'online' | 'offline'>('checking');

  useEffect(() => {
    const checkApi = async () => {
      try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/health`);
        if (response.ok) {
          setApiStatus('online');
        } else {
          setApiStatus('offline');
        }
      } catch {
        setApiStatus('offline');
      }
    };
    checkApi();
  }, []);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-foreground">系统设置</h1>
        <p className="text-muted-foreground">配置系统参数和偏好</p>
      </div>

      {/* Theme */}
      <Card className="bg-card border-border">
        <CardHeader className="flex flex-row items-center justify-between">
          <CardTitle className="text-foreground flex items-center gap-2">
            <Settings className="h-5 w-5" />
            主题设置
          </CardTitle>
          <ThemeToggle />
        </CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">
            切换系统的外观主题（暗色/亮色）
          </p>
        </CardContent>
      </Card>

      {/* API Status */}
      <Card className="bg-card border-border">
        <CardHeader className="flex flex-row items-center justify-between">
          <CardTitle className="text-foreground flex items-center gap-2">
            <Server className="h-5 w-5" />
            API 连接状态
          </CardTitle>
          <div className="flex items-center gap-2">
            {apiStatus === 'checking' && (
              <span className="h-2 w-2 rounded-full bg-muted animate-pulse" />
            )}
            {apiStatus === 'online' && (
              <span className="h-2 w-2 rounded-full bg-primary" />
            )}
            {apiStatus === 'offline' && (
              <span className="h-2 w-2 rounded-full bg-destructive" />
            )}
            <span className="text-sm text-muted-foreground">
              {apiStatus === 'checking' ? '检查中...' :
               apiStatus === 'online' ? '在线' : '离线'}
            </span>
          </div>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">
            API 地址：{process.env.NEXT_PUBLIC_API_URL}
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
```

- [ ] **Step 3: 提交设置页**

```bash
git add frontend-nextjs/app/settings/ frontend-nextjs/components/shared/theme-toggle.tsx
git commit -m "feat: 创建设置页（主题切换 + API状态检查）

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## Phase 4: 部署与优化

### Task 15: Vercel 部署配置

**Files:**
- Create: `frontend-nextjs/vercel.json`
- Modify: `frontend-nextjs/.env.example`

- [ ] **Step 1: 创建 Vercel 配置文件**

创建 `vercel.json`:
```json
{
  "buildCommand": "npm run build",
  "devCommand": "npm run dev",
  "installCommand": "npm install",
  "framework": "nextjs",
  "regions": ["hkg1"]
}
```

- [ ] **Step 2: 更新环境变量示例**

更新 `.env.example`:
```
# 后端 API 地址（部署时替换为实际 HF Spaces 地址）
NEXT_PUBLIC_API_URL=https://your-space-name.hf.space/api
```

- [ ] **Step 3: 验证项目可构建**

```bash
cd frontend-nextjs
npm run build
```

Expected: 构建成功，无错误

- [ ] **Step 4: 提交部署配置**

```bash
git add frontend-nextjs/vercel.json frontend-nextjs/.env.example
git commit -m "feat: 配置 Vercel 部署

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

### Task 16: 最终验证与部署

- [ ] **Step 1: 本地完整测试**

```bash
cd frontend-nextjs
npm run dev
```

访问 http://localhost:3000，验证：
- 左侧边栏导航正常
- 驾驶舱显示 KPI 卡片
- 各页面可正常切换
- 暗色主题应用正确

- [ ] **Step 2: 部署到 Vercel**

```bash
# 方式1: 通过 Vercel CLI
cd frontend-nextjs
npm install -g vercel
vercel

# 方式2: 通过 GitHub 自动部署
# 在 Vercel Dashboard 导入 GitHub 项目
```

- [ ] **Step 3: 配置 Vercel 环境变量**

在 Vercel Dashboard 设置环境变量：
```
NEXT_PUBLIC_API_URL = https://your-space-name.hf.space/api
```

- [ ] **Step 4: 验证生产环境**

访问 Vercel 部署 URL，验证所有功能正常。

- [ ] **Step 5: 提交最终代码**

```bash
git add frontend-nextjs/
git commit -m "feat: 完成 Next.js 前端改造

- 左侧边栏导航布局
- 暗色主题 shadcn/ui
- 驾驶舱 KPI 卡片 + 阶段图表
- 客户/项目/干系人/日程管理页
- Agent 动态时间轴
- 设置页主题切换
- Vercel 部署配置

Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>"
```

---

## 任务完成清单

| Task | 描述 | 验收标准 |
|------|------|----------|
| Task 1 | Next.js 项目初始化 | 项目可运行 |
| Task 2 | shadcn/ui 安装 | UI 组件可用 |
| Task 3 | TypeScript 类型定义 | 类型完整 |
| Task 4 | API 客户端和常量 | API 可调用 |
| Task 5 | React Query + Zustand | 数据层配置 |
| Task 6 | 左侧边栏布局 | 导航正常 |
| Task 7 | React Query Provider | 数据获取正常 |
| Task 8 | 共享组件 | 骨架屏/表格等可用 |
| Task 9 | 驾驶舱首页 | KPI + 图表显示 |
| Task 10 | 客户管理页 | CRUD 正常 |
| Task 11 | 项目池管理页 | 7阶段 + 健康状态 |
| Task 12 | 干系人/日程页 | 表格 + iCal |
| Task 13 | Agent 动态页 | 时间轴显示 |
| Task 14 | 设置页 | 主题切换 |
| Task 15 | Vercel 配置 | 构建成功 |
| Task 16 | 最终部署 | 生产环境正常 |