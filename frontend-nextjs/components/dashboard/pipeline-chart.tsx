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