import type { ConnectionStatus } from '../../types'

export interface StatusIndicatorProps {
  status: ConnectionStatus
  label: string
  detail?: string
}

const DOT_CLASSES: Record<ConnectionStatus, string> = {
  connected: 'bg-emerald-400',
  degraded: 'bg-amber-400',
  disconnected: 'bg-rose-400',
  standby: 'bg-slate-400',
}

const CONTAINER_CLASSES: Record<ConnectionStatus, string> = {
  connected: 'border-emerald-500/25 bg-emerald-500/10 text-emerald-300',
  degraded: 'border-amber-500/25 bg-amber-500/10 text-amber-300',
  disconnected: 'border-rose-500/25 bg-rose-500/10 text-rose-300',
  standby: 'border-slate-700/80 bg-slate-800/60 text-slate-300',
}

export function StatusIndicator({
  status,
  label,
  detail,
}: StatusIndicatorProps) {
  return (
    <div
      className={`inline-flex items-center gap-2 rounded-md border px-2.5 py-1.5 text-xs font-medium ${CONTAINER_CLASSES[status]}`}
      title={detail ?? label}
      role="status"
      aria-live="polite"
    >
      <span
        className={`h-2 w-2 shrink-0 rounded-full ${DOT_CLASSES[status]}`}
        aria-hidden="true"
      />
      <span className="whitespace-nowrap">{label}</span>
    </div>
  )
}
