import {
  Activity,
  BarChart3,
  PieChart,
  ShieldAlert,
  ShieldBan,
  ShieldCheck,
} from 'lucide-react'
import { useSystemStatus } from '../hooks'
import type { MetricSlotConfig } from '../types'
import {
  Badge,
  Card,
  EmptyState,
  MetricCard,
  PageHeader,
  SectionHeader,
} from '../components/ui'

const OVERVIEW_METRIC_SLOTS: readonly MetricSlotConfig[] = [
  {
    id: 'total-packets',
    label: 'Total Packets Inspected',
    value: null,
    unit: 'pkts',
    helperText: 'Cumulative inspected packet volume',
    tone: 'info',
    icon: Activity,
  },
  {
    id: 'blocked-connections',
    label: 'Blocked Connections',
    value: null,
    unit: 'events',
    helperText: 'Traffic denied by active rules',
    tone: 'danger',
    icon: ShieldBan,
  },
  {
    id: 'active-rules',
    label: 'Active Firewall Rules',
    value: null,
    unit: 'rules',
    helperText: 'Enabled enforcement policies',
    tone: 'success',
    icon: ShieldCheck,
  },
  {
    id: 'open-alerts',
    label: 'Open Security Alerts',
    value: null,
    unit: 'alerts',
    helperText: 'Unresolved anomalies and violations',
    tone: 'warning',
    icon: ShieldAlert,
  },
] as const

const ALERT_PREVIEW_COLUMNS = [
  'Timestamp',
  'Severity',
  'Source',
  'Destination',
  'Event',
] as const

export function OverviewPage() {
  const systemStatus = useSystemStatus()

  return (
    <div className="space-y-6">
      <PageHeader
        title="Security Overview"
        description="Monitoring shell for firewall traffic, policy rules, and security alerts."
        actions={
          <>
            <Badge tone="neutral">Backend: {systemStatus.label}</Badge>
            <Badge tone="info">Awaiting data</Badge>
          </>
        }
      />

      {/* Key Metrics */}
      <section className="space-y-3" aria-label="Key security metrics">
        <SectionHeader
          title="Key Metrics"
          subtitle="Values populate once FastAPI endpoints are connected."
        />
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 xl:grid-cols-4">
          {OVERVIEW_METRIC_SLOTS.map((metric) => (
            <MetricCard key={metric.id} metric={metric} />
          ))}
        </div>
      </section>

      {/* Primary Charts Placeholder Row */}
      <section
        className="grid grid-cols-1 gap-4 xl:grid-cols-12"
        aria-label="Traffic analytics placeholders"
      >
        <Card
          title="Traffic Volume Over Time"
          subtitle="Allowed vs. blocked packet flow time series"
          action={<Badge tone="neutral">Recharts slot</Badge>}
          className="xl:col-span-8"
        >
          <EmptyState
            icon={BarChart3}
            title="No traffic time-series data yet"
            description="This panel will render allowed and blocked traffic trends using Recharts once connected to backend traffic metrics."
            sourceHint="Source: FastAPI traffic metrics endpoint"
            className="min-h-[260px]"
          />
        </Card>

        <Card
          title="Protocol Distribution"
          subtitle="Breakdown by transport protocol"
          action={<Badge tone="neutral">Recharts slot</Badge>}
          className="xl:col-span-4"
        >
          <EmptyState
            icon={PieChart}
            title="No protocol data yet"
            description="Protocol share across inspected traffic will appear here when backend aggregation is enabled."
            sourceHint="Source: FastAPI protocol summary"
            className="min-h-[260px]"
          />
        </Card>
      </section>

      {/* Operational Panels Row */}
      <section
        className="grid grid-cols-1 gap-4 xl:grid-cols-12"
        aria-label="Operational activity placeholders"
      >
        <Card
          title="Recent Security Alerts"
          subtitle="Placeholder for recent security event records"
          className="xl:col-span-7"
          contentClassName="p-0"
        >
          <div className="overflow-x-auto">
            <table className="w-full min-w-[540px] border-collapse text-left">
              <thead>
                <tr className="border-b border-slate-800 bg-slate-950/50">
                  {ALERT_PREVIEW_COLUMNS.map((column) => (
                    <th
                      key={column}
                      scope="col"
                      className="px-4 py-2.5 font-mono text-[10px] font-medium tracking-[0.12em] text-slate-500 uppercase"
                    >
                      {column}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td colSpan={ALERT_PREVIEW_COLUMNS.length} className="p-5">
                    <EmptyState
                      icon={ShieldAlert}
                      title="No security alerts loaded"
                      description="Security alert records from the backend will be listed here once API integration is complete."
                      sourceHint="Source: FastAPI alerts endpoint"
                      compact
                    />
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </Card>

        <Card
          title="Rule Enforcement & System Context"
          subtitle="Current dashboard configuration state"
          className="xl:col-span-5"
        >
          <div className="space-y-4">
            <EmptyState
              icon={ShieldCheck}
              title="No rule activity recorded"
              description="Top matched firewall rules and allow/deny ratios will display here after backend integration."
              compact
            />

            <dl className="divide-y divide-slate-800/80 rounded-md border border-slate-800 bg-slate-950/40 text-xs">
              <div className="flex items-center justify-between gap-4 px-3.5 py-2.5">
                <dt className="text-slate-400">API Client Target</dt>
                <dd className="truncate font-mono text-[11px] text-slate-200">
                  {systemStatus.apiBaseUrl}
                </dd>
              </div>
              <div className="flex items-center justify-between gap-4 px-3.5 py-2.5">
                <dt className="text-slate-400">API Status</dt>
                <dd className="text-slate-300">{systemStatus.label}</dd>
              </div>
              <div className="flex items-center justify-between gap-4 px-3.5 py-2.5">
                <dt className="text-slate-400">Last API Check</dt>
                <dd className="font-mono text-[11px] text-slate-500">
                  {systemStatus.lastCheckedAt ?? 'Not checked'}
                </dd>
              </div>
            </dl>
          </div>
        </Card>
      </section>
    </div>
  )
}
