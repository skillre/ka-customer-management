'use client';

import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { ProjectInput } from '@/lib/types';
import { STAGE_OPTIONS } from '@/lib/constants';

interface ProjectFormProps {
  onSubmit: (data: ProjectInput) => void;
  initialData?: Partial<ProjectInput>;
  isEditing?: boolean;
}

export function ProjectForm({ onSubmit, initialData, isEditing }: ProjectFormProps) {
  const { register, handleSubmit, setValue } = useForm<ProjectInput>({
    defaultValues: {
      ...initialData,
      stage: initialData?.stage ?? 1,
      health_rating: initialData?.health_rating ?? 'green',
    },
  });

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">
          {isEditing ? '编辑项目' : '新增项目'}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="client_id" className="text-foreground">客户ID</Label>
            <Input
              id="client_id"
              {...register('client_id', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入客户ID"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="name" className="text-foreground">项目名称</Label>
            <Input
              id="name"
              {...register('name', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入项目名称"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="stage" className="text-foreground">阶段</Label>
            <Select
              defaultValue={String(initialData?.stage ?? 1)}
              onValueChange={(value) => setValue('stage', Number(value))}
            >
              <SelectTrigger className="bg-secondary border-border">
                <SelectValue />
              </SelectTrigger>
              <SelectContent className="bg-card border-border">
                {STAGE_OPTIONS.map((option) => (
                  <SelectItem key={option.value} value={String(option.value)}>
                    {option.label}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>

          <div className="space-y-2">
            <Label htmlFor="health_rating" className="text-foreground">健康状态</Label>
            <Select
              defaultValue={initialData?.health_rating ?? 'green'}
              onValueChange={(value) => setValue('health_rating', value as 'green' | 'yellow' | 'red')}
            >
              <SelectTrigger className="bg-secondary border-border">
                <SelectValue />
              </SelectTrigger>
              <SelectContent className="bg-card border-border">
                <SelectItem value="green">健康</SelectItem>
                <SelectItem value="yellow">警告</SelectItem>
                <SelectItem value="red">危险</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div className="space-y-2">
            <Label htmlFor="owner" className="text-foreground">负责人</Label>
            <Input
              id="owner"
              {...register('owner')}
              className="bg-secondary border-border"
              placeholder="输入负责人"
            />
          </div>

          <Button type="submit" className="w-full">
            {isEditing ? '更新' : '创建'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}