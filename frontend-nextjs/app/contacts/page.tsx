'use client';

import { useState } from 'react';
import { DataTable } from '@/components/shared/data-table';
import { EmptyState } from '@/components/shared/empty-state';
import { TableSkeleton } from '@/components/shared/loading-skeleton';
import { ContactForm } from '@/components/forms/contact-form';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { useContacts, useCreateContact, useUpdateContact, useDeleteContact } from '@/hooks/use-contacts';
import type { Contact, ContactInput } from '@/lib/types';
import { UserCircle, Plus, Pencil, Trash2 } from 'lucide-react';

export default function ContactsPage() {
  const { data: contacts, isLoading } = useContacts();
  const createContact = useCreateContact();
  const updateContact = useUpdateContact();
  const deleteContact = useDeleteContact();

  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingContact, setEditingContact] = useState<Contact | null>(null);

  const handleCreate = (data: ContactInput) => {
    createContact.mutate(data);
    setDialogOpen(false);
  };

  const handleUpdate = (data: ContactInput) => {
    if (editingContact) {
      updateContact.mutate({ id: editingContact.id, data });
      setEditingContact(null);
      setDialogOpen(false);
    }
  };

  const handleDelete = (id: string) => {
    if (confirm('确定要删除此干系人吗？')) {
      deleteContact.mutate(id);
    }
  };

  const columns = [
    { key: 'name', header: '姓名' },
    { key: 'title', header: '职位' },
    { key: 'department', header: '部门' },
    {
      key: 'influence_level',
      header: '影响力',
      render: (item: Contact) => item.influence_level ? `${item.influence_level}/5` : '-',
    },
    {
      key: 'actions',
      header: '操作',
      render: (item: Contact) => (
        <div className="flex gap-2">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => {
              setEditingContact(item);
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
          <h1 className="text-2xl font-bold text-foreground">干系人图谱</h1>
          <p className="text-muted-foreground">管理客户干系人信息</p>
        </div>

        <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
          <DialogTrigger>
            <Button onClick={() => setEditingContact(null)}>
              <Plus className="h-4 w-4 mr-2" />
              新增干系人
            </Button>
          </DialogTrigger>
          <DialogContent className="bg-card border-border">
            <DialogHeader>
              <DialogTitle className="text-foreground">
                {editingContact ? '编辑干系人' : '新增干系人'}
              </DialogTitle>
            </DialogHeader>
            <ContactForm
              onSubmit={editingContact ? handleUpdate : handleCreate}
              initialData={editingContact || undefined}
              isEditing={!!editingContact}
            />
          </DialogContent>
        </Dialog>
      </div>

      {contacts && contacts.length > 0 ? (
        <DataTable data={contacts} columns={columns} />
      ) : (
        <EmptyState
          icon={UserCircle}
          title="暂无干系人"
          description="点击上方按钮添加干系人"
        />
      )}
    </div>
  );
}