'use client';

import { useState } from 'react';
import { DataTable } from '@/components/shared/data-table';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ClientForm } from '@/components/forms/client-form';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { useClients, useCreateClient, useUpdateClient, useDeleteClient } from '@/hooks/use-clients';
import type { Client, ClientInput } from '@/lib/types';
import { formatDate } from '@/lib/utils';
import { Users, Plus, Pencil, Trash2 } from 'lucide-react';

export default function ClientsPage() {
  const { data: clients, isLoading } = useClients();
  const createClient = useCreateClient();
  const updateClient = useUpdateClient();
  const deleteClient = useDeleteClient();

  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingClient, setEditingClient] = useState<Client | null>(null);

  const handleCreate = (data: ClientInput) => {
    createClient.mutate(data);
    setDialogOpen(false);
  };

  const handleUpdate = (data: ClientInput) => {
    if (editingClient) {
      updateClient.mutate({ id: editingClient.id, data });
      setEditingClient(null);
      setDialogOpen(false);
    }
  };

  const handleDelete = (id: string) => {
    if (confirm('确定要删除此客户吗？')) {
      deleteClient.mutate(id);
    }
  };

  const columns = [
    { key: 'name', header: '客户名称' },
    { key: 'industry', header: '行业' },
    { key: 'region', header: '地区' },
    {
      key: 'created_at',
      header: '创建时间',
      render: (item: Client) => formatDate(item.created_at),
    },
    {
      key: 'actions',
      header: '操作',
      render: (item: Client) => (
        <div className="flex gap-2">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => {
              setEditingClient(item);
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
          <h1 className="text-2xl font-bold text-foreground">客户管理</h1>
          <p className="text-muted-foreground">管理所有客户信息</p>
        </div>

        <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
          <DialogTrigger>
            <Button onClick={() => setEditingClient(null)}>
              <Plus className="h-4 w-4 mr-2" />
              新增客户
            </Button>
          </DialogTrigger>
          <DialogContent className="bg-card border-border">
            <DialogHeader>
              <DialogTitle className="text-foreground">
                {editingClient ? '编辑客户' : '新增客户'}
              </DialogTitle>
            </DialogHeader>
            <ClientForm
              onSubmit={editingClient ? handleUpdate : handleCreate}
              initialData={editingClient || undefined}
              isEditing={!!editingClient}
            />
          </DialogContent>
        </Dialog>
      </div>

      {clients && clients.length > 0 ? (
        <DataTable data={clients} columns={columns} />
      ) : (
        <EmptyState
          icon={Users}
          title="暂无客户"
          description="点击上方按钮添加第一个客户"
        />
      )}
    </div>
  );
}