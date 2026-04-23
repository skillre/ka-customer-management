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