import type { ReactNode } from 'react'
import type { LucideIcon } from 'lucide-react'

export interface EmptyStateProps {
  icon: LucideIcon
  title: string
  description: string
  sourceHint?: string
  action?: ReactNode
  compact?: boolean
  className?: string
}

export function EmptyState({
  icon: Icon,
  title,
  description,
  sourceHint,
  action,
  compact = false,
  className = '',
}: EmptyStateProps) {
  return (
    <div
      className={`flex flex-col items-center justify-center rounded-md border border-dashed border-slate-700/80 bg-slate-950/35 text-center ${
        compact ? 'px-4 py-8' : 'px-6 py-12'
      } ${className}`}
    >
      <div className="flex h-10 w-10 items-center justify-center rounded-md border border-slate-800 bg-slate-900 text-slate-400">
        <Icon className="h-5 w-5" strokeWidth={1.6} aria-hidden="true" />
      </div>
      <p className="mt-3 text-sm font-medium text-slate-200">{title}</p>
      <p className="mt-1 max-w-md text-xs leading-relaxed text-slate-400">
        {description}
      </p>
      {sourceHint && (
        <code className="mt-3 rounded border border-slate-800 bg-slate-900/90 px-2.5 py-1 font-mono text-[11px] text-slate-400">
          {sourceHint}
        </code>
      )}
      {action && <div className="mt-4">{action}</div>}
    </div>
  )
}
