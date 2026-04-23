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