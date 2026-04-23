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