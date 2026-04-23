'use client';

import { useState, useEffect } from 'react';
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

  // Set CSS variable for main content margin
  useEffect(() => {
    document.documentElement.style.setProperty(
      '--sidebar-width',
      collapsed ? '64px' : '240px'
    );
  }, [collapsed]);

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