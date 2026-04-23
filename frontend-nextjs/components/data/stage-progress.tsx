import { cn } from '@/lib/utils';
import { STAGES, CHART_COLORS } from '@/lib/constants';

interface StageProgressProps {
  currentStage: number;
  className?: string;
}

export function StageProgress({ currentStage, className }: StageProgressProps) {
  return (
    <div className={cn('flex items-center gap-1', className)}>
      {Object.entries(STAGES).map(([stage], index) => (
        <div
          key={stage}
          className={cn(
            'h-2 w-8 rounded-full transition-all',
            Number(stage) <= currentStage
              ? 'bg-primary'
              : 'bg-secondary'
          )}
          style={{
            backgroundColor: Number(stage) <= currentStage
              ? CHART_COLORS[index % CHART_COLORS.length]
              : undefined,
          }}
        />
      ))}
    </div>
  );
}