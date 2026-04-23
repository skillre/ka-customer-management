'use client';

import { useForm } from 'react-hook-form';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import type { ContactInput } from '@/lib/types';

interface ContactFormProps {
  onSubmit: (data: ContactInput) => void;
  initialData?: Partial<ContactInput>;
  isEditing?: boolean;
}

export function ContactForm({ onSubmit, initialData, isEditing }: ContactFormProps) {
  const { register, handleSubmit, setValue } = useForm<ContactInput>({
    defaultValues: {
      ...initialData,
      influence_level: initialData?.influence_level ?? 3,
    },
  });

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">
          {isEditing ? '编辑干系人' : '新增干系人'}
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
            <Label htmlFor="name" className="text-foreground">姓名</Label>
            <Input
              id="name"
              {...register('name', { required: true })}
              className="bg-secondary border-border"
              placeholder="输入姓名"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="title" className="text-foreground">职位</Label>
            <Input
              id="title"
              {...register('title')}
              className="bg-secondary border-border"
              placeholder="输入职位"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="department" className="text-foreground">部门</Label>
            <Input
              id="department"
              {...register('department')}
              className="bg-secondary border-border"
              placeholder="输入部门"
            />
          </div>

          <div className="space-y-2">
            <Label htmlFor="influence_level" className="text-foreground">影响力等级</Label>
            <Select
              defaultValue={String(initialData?.influence_level ?? 3)}
              onValueChange={(value) => setValue('influence_level', Number(value))}
            >
              <SelectTrigger className="bg-secondary border-border">
                <SelectValue />
              </SelectTrigger>
              <SelectContent className="bg-card border-border">
                <SelectItem value="1">1 - 低</SelectItem>
                <SelectItem value="2">2 - 较低</SelectItem>
                <SelectItem value="3">3 - 中等</SelectItem>
                <SelectItem value="4">4 - 较高</SelectItem>
                <SelectItem value="5">5 - 高</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <Button type="submit" className="w-full">
            {isEditing ? '更新' : '创建'}
          </Button>
        </form>
      </CardContent>
    </Card>
  );
}