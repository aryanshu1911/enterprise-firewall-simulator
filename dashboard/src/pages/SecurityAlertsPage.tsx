import { ShieldAlert } from 'lucide-react'
import { Badge, Card, EmptyState, PageHeader } from '../components/ui'

const ALERT_COLUMNS = [
  'Timestamp',
  'Severity',
  'Category',
  'Source',
  'Target',
  'Status',
] as const

export function SecurityAlertsPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Security Alerts"
        description="Investigate rule violations, suspicious scan activity, and infrastructure anomalies."
        actions={<Badge tone="neutral">Queue empty</Badge>}
      />

      <Card
        title="Alert Triage Queue"
        subtitle="Security event records reserved for backend integration"
        contentClassName="p-0"
      >
        <div className="overflow-x-auto">
          <table className="w-full min-w-[680px] border-collapse text-left">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/50">
                {ALERT_COLUMNS.map((column) => (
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
                <td colSpan={ALERT_COLUMNS.length} className="p-6">
                  <EmptyState
                    icon={ShieldAlert}
                    title="No security alerts available"
                    description="Security alert records returned by the backend will display here once API integration is complete."
                    sourceHint="Integration target: src/services/apiClient.ts"
                    className="min-h-[300px]"
                  />
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  )
}
