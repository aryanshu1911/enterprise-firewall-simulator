import type { LucideIcon } from 'lucide-react'

export type NavRouteId =
  | 'overview'
  | 'traffic-monitor'
  | 'firewall-rules'
  | 'analytics'
  | 'security-alerts'
  | 'network-topology'

export interface NavItem {
  id: NavRouteId
  label: string
  path: string
  description: string
  icon: LucideIcon
}
