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