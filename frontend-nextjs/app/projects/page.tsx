'use client';

import { useState } from 'react';
import { DataTable } from '@/components/shared/data-table';
import { HealthIndicator } from '@/components/shared/health-indicator';
import { StageProgress } from '@/components/data/stage-progress';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ProjectForm } from '@/components/forms/project-form';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { useProjects, useCreateProject, useUpdateProject, useDeleteProject } from '@/hooks/use-projects';
import type { Project, ProjectInput } from '@/lib/types';
import { STAGES, STAGE_OPTIONS } from '@/lib/constants';
import { FolderKanban, Plus, Pencil, Trash2 } from 'lucide-react';

export default function ProjectsPage() {
  const { data: projects, isLoading } = useProjects();
  const createProject = useCreateProject();
  const updateProject = useUpdateProject();
  const deleteProject = useDeleteProject();

  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingProject, setEditingProject] = useState<Project | null>(null);
  const [stageFilter, setStageFilter] = useState<string>('all');

  const handleCreate = (data: ProjectInput) => {
    createProject.mutate(data);
    setDialogOpen(false);
  };

  const handleUpdate = (data: ProjectInput) => {
    if (editingProject) {
      updateProject.mutate({ id: editingProject.id, data });
      setEditingProject(null);
      setDialogOpen(false);
    }
  };

  const handleDelete = (id: string) => {
    if (confirm('确定要删除此项目吗？')) {
      deleteProject.mutate(id);
    }
  };

  const filteredProjects = stageFilter === 'all'
    ? projects
    : projects?.filter((p) => p.stage === Number(stageFilter));

  const columns = [
    { key: 'name', header: '项目名称' },
    {
      key: 'stage',
      header: '阶段',
      render: (item: Project) => (
        <div className="flex items-center gap-2">
          <StageProgress currentStage={item.stage} />
          <span className="text-sm text-muted-foreground">
            {STAGES[item.stage as keyof typeof STAGES]}
          </span>
        </div>
      ),
    },
    {
      key: 'health_rating',
      header: '健康',
      render: (item: Project) => (
        <HealthIndicator health={item.health_rating} />
      ),
    },
    { key: 'owner', header: '负责人' },
    {
      key: 'actions',
      header: '操作',
      render: (item: Project) => (
        <div className="flex gap-2">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => {
              setEditingProject(item);
              setDialogOpen(true);
            }}
          >
            <Pencil className="h-4 w-4" />
          </Button>
          <Button
            variant="ghost"
            size="sm"
            onClick={() => handleDelete(item.id)}
          >
            <Trash2 className="h-4 w-4 text-destructive" />
          </Button>
        </div>
      ),
    },
  ];

  if (isLoading) {
    return <TableSkeleton count={5} />;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-foreground">项目池</h1>
          <p className="text-muted-foreground">管理所有项目（7阶段流水线）</p>
        </div>

        <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
          <DialogTrigger>
            <Button onClick={() => setEditingProject(null)}>
              <Plus className="h-4 w-4 mr-2" />
              新增项目
            </Button>
          </DialogTrigger>
          <DialogContent className="bg-card border-border">
            <DialogHeader>
              <DialogTitle className="text-foreground">
                {editingProject ? '编辑项目' : '新增项目'}
              </DialogTitle>
            </DialogHeader>
            <ProjectForm
              onSubmit={editingProject ? handleUpdate : handleCreate}
              initialData={editingProject || undefined}
              isEditing={!!editingProject}
            />
          </DialogContent>
        </Dialog>
      </div>

      {/* Filter */}
      <div className="flex items-center gap-4">
        <span className="text-sm text-muted-foreground">阶段筛选：</span>
        <Select value={stageFilter} onValueChange={(value) => setStageFilter(value ?? 'all')}>
          <SelectTrigger className="w-32 bg-secondary border-border">
            <SelectValue />
          </SelectTrigger>
          <SelectContent className="bg-card border-border">
            <SelectItem value="all">全部</SelectItem>
            {STAGE_OPTIONS.map((option) => (
              <SelectItem key={option.value} value={String(option.value)}>
                {option.label}
              </SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>

      {filteredProjects && filteredProjects.length > 0 ? (
        <DataTable data={filteredProjects} columns={columns} />
      ) : (
        <EmptyState
          icon={FolderKanban}
          title="暂无项目"
          description="点击上方按钮添加第一个项目"
        />
      )}
    </div>
  );
}