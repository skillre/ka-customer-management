'use client';

import { KPICard } from '@/components/dashboard/kpi-card';
import { PipelineChart } from '@/components/dashboard/pipeline-chart';
import { PageSkeleton } from '@/components/shared/loading-skeleton';
import { useClients } from '@/hooks/use-clients';
import { useProjects } from '@/hooks/use-projects';
import { useContacts } from '@/hooks/use-contacts';
import { useSchedules } from '@/hooks/use-schedules';
import { Users, FolderKanban, Activity, Calendar } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { STAGES } from '@/lib/constants';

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