import { HEALTH_COLORS } from '@/lib/constants';
import { cn } from '@/lib/utils';

interface HealthIndicatorProps {
  health?: 'green' | 'yellow' | 'red';
  size?: 'sm' | 'md' | 'lg';
  className?: string;
}

export function HealthIndicator({ health, size = 'md', className }: HealthIndicatorProps) {
  const sizeClasses = {
    sm: 'h-2 w-2',
    md: 'h-3 w-3',
    lg: 'h-4 w-4',
  };

  const color = health ? HEALTH_COLORS[health] : '#71717a';

  return (
    <span
      className={cn(
        'inline-block rounded-full',
        sizeClasses[size],
        className
      )}
      style={{ backgroundColor: color }}
    />
  );
}