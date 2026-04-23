'use client';

import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { ClientInput } from '@/lib/types';

interface ClientFormProps {
  onSubmit: (data: ClientInput) => void;
  initialData?: Partial<ClientInput>;
  isEditing?: boolean;
}

export function ClientForm({ onSubmit, initialData, isEditing }: ClientFormProps) {
  const { register, handleSubmit } = useForm<ClientInput>({
    defaultValues: initialData,
  });

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">
          {isEditing ? '编辑客户' : '新增客户'}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="name" className="text-foreground">客户名称</Label>
            <Input
              id="name"
              {...register('name', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入客户名称"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="industry" className="text-foreground">行业</Label>
            <Input
              id="industry"
              {...register('industry')}
              className="bg-secondary border-border"
              placeholder="输入行业"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="region" className="text-foreground">地区</Label>
            <Input
              id="region"
              {...register('region')}
              className="bg-secondary border-border"
              placeholder="输入地区"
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