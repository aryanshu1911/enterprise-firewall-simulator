import { ShieldCheck } from 'lucide-react'
import { Badge, Card, EmptyState, PageHeader } from '../components/ui'

const RULE_COLUMNS = [
  'Priority',
  'Rule Name',
  'Direction',
  'Protocol',
  'Source',
  'Destination',
  'Action',
  'State',
] as const

export function FirewallRulesPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Firewall Rules"
        description="Review ordered firewall allow, deny, and inspection policy rules."
        actions={<Badge tone="neutral">Application policy</Badge>}
      />

      <Card
        title="Enforcement Policy Table"
        subtitle="Rule priority evaluation order from highest to lowest"
        contentClassName="p-0"
      >
        <div className="overflow-x-auto">
          <table className="w-full min-w-[780px] border-collapse text-left">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/50">
                {RULE_COLUMNS.map((column) => (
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
                <td colSpan={RULE_COLUMNS.length} className="p-6">
                  <EmptyState
                    icon={ShieldCheck}
                    title="No firewall rules loaded"
                    description="Firewall policy entries will appear here once connected to the backend rules endpoint."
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
