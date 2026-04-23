'use client';

import { DataTable } from '@/components/shared/data-table';
import { StatusBadge } from '@/components/shared/status-badge';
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