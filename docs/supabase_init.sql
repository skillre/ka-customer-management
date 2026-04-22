-- =====================================================
-- KA大客户经营多体智能协作系统 - 数据库初始化脚本
-- 在 Supabase SQL Editor 中执行此脚本
-- =====================================================

-- 1. 启用 UUID 和向量扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS vector;

-- =====================================================
-- 2. 创建核心业务表
-- =====================================================

-- 客户主表
CREATE TABLE clients (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  name TEXT NOT NULL,
  industry TEXT,
  region TEXT,
  tags JSONB DEFAULT '{}',
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 干系人表
CREATE TABLE contacts (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  client_id UUID REFERENCES clients(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  title TEXT,
  department TEXT,
  tech_preference TEXT,
  bus_preference TEXT,
  reports_to UUID REFERENCES contacts(id),
  influence_level INT DEFAULT 3 CHECK (influence_level BETWEEN 1 AND 5),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 项目池表 (7阶段流水线)
CREATE TABLE projects (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  client_id UUID REFERENCES clients(id) ON DELETE CASCADE,
  name TEXT NOT NULL,
  stage INT DEFAULT 1 CHECK (stage BETWEEN 1 AND 7),
  expected_value DECIMAL(12, 2),
  health_rating TEXT CHECK (health_rating IN ('green', 'yellow', 'red')),
  owner TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 交互日志与知识表 (用于Agent RAG)
CREATE TABLE interactions (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  project_id UUID REFERENCES projects(id) ON DELETE CASCADE,
  contact_id UUID REFERENCES contacts(id),
  type TEXT CHECK (type IN ('meeting', 'email', 'call', 'document', 'note')),
  raw_text TEXT,
  structured_data JSONB DEFAULT '{}',
  embedding VECTOR(1536),  -- OpenAI embedding维度
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 日程规划表 (iCal映射)
CREATE TABLE schedules (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  project_id UUID REFERENCES projects(id) ON DELETE CASCADE,
  assignee TEXT NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  start_time TIMESTAMPTZ NOT NULL,
  end_time TIMESTAMPTZ NOT NULL,
  status TEXT DEFAULT 'pending' CHECK (status IN ('pending', 'in_progress', 'completed', 'cancelled')),
  ics_uid TEXT UNIQUE,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- =====================================================
-- 3. 创建审计日志表 (灾备回滚)
-- =====================================================

CREATE TABLE audit_log (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  table_name TEXT NOT NULL,
  record_id UUID NOT NULL,
  action TEXT CHECK (action IN ('INSERT', 'UPDATE', 'DELETE')),
  before_data JSONB,
  after_data JSONB,
  agent_name TEXT,
  user_id TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- =====================================================
-- 4. 创建向量索引 (用于RAG检索)
-- =====================================================

CREATE INDEX interactions_embedding_idx ON interactions
  USING ivfflat (embedding vector_cosine_ops)
  WITH (lists = 100);

-- =====================================================
-- 5. 创建更新时间自动触发器
-- =====================================================

CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_clients_updated_at BEFORE UPDATE ON clients
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_contacts_updated_at BEFORE UPDATE ON contacts
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_projects_updated_at BEFORE UPDATE ON projects
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_schedules_updated_at BEFORE UPDATE ON schedules
  FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- =====================================================
-- 6. 创建审计日志触发器 (自动记录变更)
-- =====================================================

CREATE OR REPLACE FUNCTION audit_trigger_func()
RETURNS TRIGGER AS $$
DECLARE
  before_data JSONB;
  after_data JSONB;
BEGIN
  IF TG_OP = 'DELETE' THEN
    before_data = to_jsonb(OLD);
    after_data = NULL;
  ELSIF TG_OP = 'UPDATE' THEN
    before_data = to_jsonb(OLD);
    after_data = to_jsonb(NEW);
  ELSIF TG_OP = 'INSERT' THEN
    before_data = NULL;
    after_data = to_jsonb(NEW);
  END IF;

  INSERT INTO audit_log (table_name, record_id, action, before_data, after_data)
  VALUES (TG_TABLE_NAME, COALESCE(NEW.id, OLD.id), TG_OP, before_data, after_data);

  IF TG_OP = 'DELETE' THEN
    RETURN OLD;
  ELSE
    RETURN NEW;
  END IF;
END;
$$ LANGUAGE plpgsql;

-- 为关键表添加审计触发器
CREATE TRIGGER audit_clients AFTER INSERT OR UPDATE OR DELETE ON clients
  FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_contacts AFTER INSERT OR UPDATE OR DELETE ON contacts
  FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_projects AFTER INSERT OR UPDATE OR DELETE ON projects
  FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_schedules AFTER INSERT OR UPDATE OR DELETE ON schedules
  FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

-- =====================================================
-- 7. 创建阶段枚举视图 (便于查询)
-- =====================================================

CREATE VIEW project_stage_summary AS
SELECT
  stage,
  CASE stage
    WHEN 1 THEN 'Lead (线索)'
    WHEN 2 THEN 'Opportunity (商机)'
    WHEN 3 THEN 'POC (技术验证)'
    WHEN 4 THEN 'Initiation (立项)'
    WHEN 5 THEN 'Bidding (招投标)'
    WHEN 6 THEN 'Delivery (交付)'
    WHEN 7 THEN 'Maintenance (维护)'
  END as stage_name,
  COUNT(*) as project_count,
  AVG(expected_value) as avg_value
FROM projects
GROUP BY stage
ORDER BY stage;

-- =====================================================
-- 完成！验证表创建
-- =====================================================

SELECT table_name FROM information_schema.tables
WHERE table_schema = 'public' AND table_type = 'BASE TABLE'
ORDER BY table_name;