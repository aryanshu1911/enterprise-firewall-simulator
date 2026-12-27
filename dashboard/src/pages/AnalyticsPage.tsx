import { BarChart3, LineChart, PieChart } from 'lucide-react'
import { Badge, Card, EmptyState, PageHeader } from '../components/ui'

export function AnalyticsPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Analytics"
        description="Aggregate traffic behavior, top source/destination patterns, and rule effectiveness."
        actions={<Badge tone="neutral">Recharts ready</Badge>}
      />

      <div className="grid grid-cols-1 gap-4 xl:grid-cols-2">
        <Card
          title="Traffic Trend Analysis"
          subtitle="Time-bucketed packet and byte volume"
          className="xl:col-span-2"
        >
          <EmptyState
            icon={LineChart}
            title="Awaiting analytics data"
            description="Connect this chart to time-series aggregation endpoints to analyze network throughput and block trends."
            sourceHint="Library: recharts"
            className="min-h-[260px]"
          />
        </Card>

        <Card
          title="Top Blocked Sources"
          subtitle="Highest-frequency denied IP addresses"
        >
          <EmptyState
            icon={BarChart3}
            title="No blocked source aggregates"
            description="Ranked source addresses triggering deny rules will render here once backend analytics are wired."
            className="min-h-[240px]"
          />
        </Card>

        <Card
          title="Action & Protocol Ratio"
          subtitle="Proportion of allowed vs. dropped traffic"
        >
          <EmptyState
            icon={PieChart}
            title="No distribution metrics"
            description="Protocol and action distribution summaries will populate once connected to backend analytics endpoints."
            className="min-h-[240px]"
          />
        </Card>
      </div>
    </div>
  )
}
