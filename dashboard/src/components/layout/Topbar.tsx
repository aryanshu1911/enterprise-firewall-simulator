import { Menu, Server } from 'lucide-react'
import type { NavItem, SystemStatus } from '../../types'
import { StatusIndicator } from '../ui'

export interface TopbarProps {
  activeNav?: NavItem
  systemStatus: SystemStatus
  onOpenMobileMenu: () => void
}

export function Topbar({
  activeNav,
  systemStatus,
  onOpenMobileMenu,
}: TopbarProps) {
  return (
    <header className="flex h-16 shrink-0 items-center justify-between gap-4 border-b border-slate-800 bg-soc-surface/95 px-4 sm:px-6">
      <div className="flex min-w-0 items-center gap-3">
        <button
          type="button"
          onClick={onOpenMobileMenu}
          className="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-md border border-slate-800 bg-slate-900 text-slate-300 hover:border-slate-700 hover:text-slate-100 focus-visible:outline-2 focus-visible:outline-sky-500 lg:hidden"
          aria-label="Open navigation menu"
        >
          <Menu className="h-4 w-4" aria-hidden="true" />
        </button>

        <div className="min-w-0">
          <div className="flex items-center gap-2">
            <span className="hidden font-mono text-[11px] tracking-wider text-slate-500 uppercase sm:inline">
              Security Operations
            </span>
            <span
              className="hidden text-slate-700 sm:inline"
              aria-hidden="true"
            >
              /
            </span>
            <span className="truncate text-sm font-semibold text-slate-100">
              {activeNav?.label ?? 'Console'}
            </span>
          </div>
          {activeNav && (
            <p className="hidden truncate text-xs text-slate-500 md:block">
              {activeNav.description}
            </p>
          )}
        </div>
      </div>

      <div className="flex shrink-0 items-center gap-2.5 sm:gap-3">
        <div
          className="hidden items-center gap-1.5 rounded-md border border-slate-800 bg-slate-950/60 px-2.5 py-1.5 font-mono text-[11px] text-slate-400 md:inline-flex"
          title={`Configured API base URL: ${systemStatus.apiBaseUrl}`}
        >
          <Server className="h-3.5 w-3.5 text-slate-500" aria-hidden="true" />
          <span>{systemStatus.apiBaseUrl}</span>
        </div>

        <div className="flex flex-col items-end justify-center">
          <StatusIndicator
            status={systemStatus.status}
            label={systemStatus.label}
            detail={systemStatus.detail}
          />
          {systemStatus.lastCheckedAt && (
            <span
              className="mt-1 hidden font-mono text-[10px] leading-none text-slate-500 tabular-nums sm:block"
              title={`Last successful health check: ${systemStatus.lastCheckedAt}`}
            >
              Last OK {systemStatus.lastCheckedAt}
            </span>
          )}
        </div>
      </div>
    </header>
  )
}
