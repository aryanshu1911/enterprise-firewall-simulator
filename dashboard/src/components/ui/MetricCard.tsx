import type { MetricSlotConfig, MetricTone } from '../../types'

const ICON_TONE_CLASSES: Record<MetricTone, string> = {
  neutral: 'text-slate-400 border-slate-800 bg-slate-950/60',
  info: 'text-sky-400 border-sky-500/20 bg-sky-500/10',
  success: 'text-emerald-400 border-emerald-500/20 bg-emerald-500/10',
  warning: 'text-amber-400 border-amber-500/20 bg-amber-500/10',
  danger: 'text-rose-400 border-rose-500/20 bg-rose-500/10',
}

export interface MetricCardProps {
  metric: MetricSlotConfig
}

export function MetricCard({ metric }: MetricCardProps) {
  const { label, value, unit, helperText, tone = 'neutral', icon: Icon } = metric
  const hasValue = value !== null && value !== undefined && value !== ''

  return (
    <article className="flex flex-col justify-between rounded-lg border border-slate-800 bg-slate-900/85 p-4 transition-colors hover:border-slate-700/90">
      <div className="flex items-start justify-between gap-3">
        <span className="text-xs font-medium tracking-wide text-slate-400">
          {label}
        </span>
        <div
          className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-md border ${ICON_TONE_CLASSES[tone]}`}
        >
          <Icon className="h-4 w-4" strokeWidth={1.75} aria-hidden="true" />
        </div>
      </div>

      <div className="mt-4 flex items-baseline gap-1.5">
        <span
          className={`tabular-nums text-2xl font-semibold tracking-tight ${
            hasValue ? 'text-slate-100' : 'text-slate-500'
          }`}
        >
          {hasValue ? value : '—'}
        </span>
        {unit && hasValue && (
          <span className="text-xs font-medium text-slate-400">{unit}</span>
        )}
      </div>

      <div className="mt-2.5 flex items-center justify-between gap-2 border-t border-slate-800/80 pt-2.5">
        <span className="truncate text-[11px] text-slate-500">{helperText}</span>
        {!hasValue && (
          <span className="shrink-0 font-mono text-[10px] tracking-wider text-slate-500 uppercase">
            No data
          </span>
        )}
      </div>
    </article>
  )
}
