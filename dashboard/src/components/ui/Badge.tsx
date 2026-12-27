import type { ReactNode } from 'react'
import type { MetricTone } from '../../types'

export interface BadgeProps {
  children: ReactNode
  tone?: MetricTone
  className?: string
}

const TONE_CLASSES: Record<MetricTone, string> = {
  neutral: 'border-slate-700/80 bg-slate-800/70 text-slate-300',
  info: 'border-sky-500/30 bg-sky-500/10 text-sky-300',
  success: 'border-emerald-500/30 bg-emerald-500/10 text-emerald-300',
  warning: 'border-amber-500/30 bg-amber-500/10 text-amber-300',
  danger: 'border-rose-500/30 bg-rose-500/10 text-rose-300',
}

export function Badge({ children, tone = 'neutral', className = '' }: BadgeProps) {
  return (
    <span
      className={`inline-flex items-center gap-1.5 rounded border px-2 py-0.5 text-[11px] font-medium tracking-wide whitespace-nowrap ${TONE_CLASSES[tone]} ${className}`}
    >
      {children}
    </span>
  )
}
