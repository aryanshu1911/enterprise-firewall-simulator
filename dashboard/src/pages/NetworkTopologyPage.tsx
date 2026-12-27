import { Network } from 'lucide-react'
import { Badge, Card, EmptyState, PageHeader } from '../components/ui'

export function NetworkTopologyPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Network Topology"
        description="Map simulated zones, firewall gateways, subnets, and host relationships."
        actions={<Badge tone="neutral">Canvas standby</Badge>}
      />

      <Card
        title="Infrastructure Map"
        subtitle="Reserved workspace for backend-driven zone and link visualization"
      >
        <div className="soc-grid-bg rounded-md border border-slate-800/80 p-6">
          <EmptyState
            icon={Network}
            title="No topology nodes loaded"
            description="Network zones, firewall interfaces, and simulated hosts will be plotted here once the topology schema is fetched from FastAPI."
            sourceHint="Integration target: src/services/apiClient.ts"
            className="min-h-[380px] border-slate-700/70 bg-slate-950/60"
          />
        </div>
      </Card>
    </div>
  )
}
