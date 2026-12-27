import { Activity } from 'lucide-react'
import { Badge, Card, EmptyState, PageHeader } from '../components/ui'

const TRAFFIC_COLUMNS = [
  'Timestamp',
  'Protocol',
  'Source IP',
  'Destination IP',
  'Port',
  'Action',
  'Matched Rule',
] as const

export function TrafficMonitorPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Traffic Monitor"
        description="Inspect packet-level flows, endpoints, protocols, and firewall enforcement decisions."
        actions={<Badge tone="neutral">Not connected</Badge>}
      />

      <Card
        title="Packet Flow Log"
        subtitle="Table reserved for FastAPI traffic log records"
        contentClassName="p-0"
      >
        <div className="overflow-x-auto">
          <table className="w-full min-w-[720px] border-collapse text-left">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/50">
                {TRAFFIC_COLUMNS.map((column) => (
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
                <td colSpan={TRAFFIC_COLUMNS.length} className="p-6">
                  <EmptyState
                    icon={Activity}
                    title="No traffic records available"
                    description="Connect this view to the FastAPI traffic log endpoint to inspect packet entries."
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
