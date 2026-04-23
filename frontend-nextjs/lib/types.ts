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