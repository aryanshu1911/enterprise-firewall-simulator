import { Link } from 'react-router-dom'
import { Compass } from 'lucide-react'
import { EmptyState } from '../components/ui'

export function NotFoundPage() {
  return (
    <div className="py-10">
      <EmptyState
        icon={Compass}
        title="Route not found"
        description="The requested console view does not exist. Return to the Security Overview to continue."
        action={
          <Link
            to="/"
            className="inline-flex items-center rounded-md border border-sky-500/35 bg-sky-500/10 px-3.5 py-2 text-xs font-medium text-sky-300 transition-colors hover:border-sky-400/50 hover:bg-sky-500/15"
          >
            Back to Overview
          </Link>
        }
      />
    </div>
  )
}
