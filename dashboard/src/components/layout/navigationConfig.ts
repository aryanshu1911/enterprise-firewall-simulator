import {
  Activity,
  BarChart3,
  LayoutDashboard,
  Network,
  ShieldAlert,
  ShieldCheck,
} from 'lucide-react'
import type { NavItem } from '../../types'

export const NAVIGATION_ITEMS: readonly NavItem[] = [
  {
    id: 'overview',
    label: 'Overview',
    path: '/',
    description: 'Security monitoring overview.',
    icon: LayoutDashboard,
  },
  {
    id: 'traffic-monitor',
    label: 'Traffic Monitor',
    path: '/traffic-monitor',
    description: 'Inspect packet flows, source/destination pairs, and actions.',
    icon: Activity,
  },
  {
    id: 'firewall-rules',
    label: 'Firewall Rules',
    path: '/firewall-rules',
    description: 'Review firewall policy rules.',
    icon: ShieldCheck,
  },
  {
    id: 'analytics',
    label: 'Analytics',
    path: '/analytics',
    description: 'Historical traffic trends, protocol distribution, and rule hits.',
    icon: BarChart3,
  },
  {
    id: 'security-alerts',
    label: 'Security Alerts',
    path: '/security-alerts',
    description: 'Triage detected anomalies, policy violations, and threat events.',
    icon: ShieldAlert,
  },
  {
    id: 'network-topology',
    label: 'Network Topology',
    path: '/network-topology',
    description: 'Visualize firewall zones, subnets, and segmented host links.',
    icon: Network,
  },
] as const

export function findNavItemByPath(pathname: string): NavItem | undefined {
  if (pathname === '/') {
    return NAVIGATION_ITEMS[0]
  }
  return NAVIGATION_ITEMS.find(
    (item) => item.path !== '/' && pathname.startsWith(item.path),
  )
}
