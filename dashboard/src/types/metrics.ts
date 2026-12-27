import type { LucideIcon } from 'lucide-react'

export type MetricTone = 'neutral' | 'info' | 'success' | 'warning' | 'danger'

export interface MetricSlotConfig {
  id: string
  label: string
  value: string | number | null
  unit?: string
  helperText: string
  tone?: MetricTone
  icon: LucideIcon
}
