import { Badge } from '@/components/ui/badge';
import { SCHEDULE_STATUS } from '@/lib/constants';

interface StatusBadgeProps {
  status: keyof typeof SCHEDULE_STATUS;
  className?: string;
}

export function StatusBadge({ status, className }: StatusBadgeProps) {
  const statusConfig = {
    pending: { label: SCHEDULE_STATUS.pending, variant: 'secondary' },
    in_progress: { label: SCHEDULE_STATUS.in_progress, variant: 'default' },
    completed: { label: SCHEDULE_STATUS.completed, variant: 'outline' },
    cancelled: { label: SCHEDULE_STATUS.cancelled, variant: 'destructive' },
  };

  const config = statusConfig[status];

  return (
    <Badge variant={config.variant as 'default' | 'secondary' | 'outline' | 'destructive'} className={className}>
      {config.label}
    </Badge>
  );
}