import { NavLink } from 'react-router-dom'
import { PanelLeftClose, PanelLeftOpen, Shield, X } from 'lucide-react'
import { NAVIGATION_ITEMS } from './navigationConfig'

export interface SidebarProps {
  isCollapsed: boolean
  isMobileOpen: boolean
  onToggleCollapse: () => void
  onCloseMobile: () => void
}

export function Sidebar({
  isCollapsed,
  isMobileOpen,
  onToggleCollapse,
  onCloseMobile,
}: SidebarProps) {
  return (
    <>
      {/* Mobile backdrop */}
      {isMobileOpen && (
        <div
          className="fixed inset-0 z-30 bg-slate-950/70 backdrop-blur-[1px] lg:hidden"
          onClick={onCloseMobile}
          aria-hidden="true"
        />
      )}

      <aside
        aria-label="Primary navigation"
        className={`fixed inset-y-0 left-0 z-40 flex flex-col border-r border-slate-800 bg-soc-canvas transition-[width,transform] duration-200 ease-out lg:static lg:translate-x-0 ${
          isMobileOpen ? 'translate-x-0' : '-translate-x-full'
        } ${isCollapsed ? 'w-64 lg:w-[68px]' : 'w-64'}`}
      >
        {/* Brand Header */}
        <div
          className={`flex h-16 shrink-0 items-center justify-between border-b border-slate-800 px-4 ${
            isCollapsed ? 'lg:justify-center lg:px-0' : ''
          }`}
        >
          <div className="flex min-w-0 items-center gap-3">
            <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-md border border-sky-500/30 bg-sky-500/10 text-sky-400">
              <Shield className="h-4 w-4" strokeWidth={2} aria-hidden="true" />
            </div>
            <div
              className={`min-w-0 overflow-hidden transition-opacity ${
                isCollapsed ? 'lg:hidden' : ''
              }`}
            >
              <p className="truncate text-sm font-semibold tracking-tight text-slate-100">
                FW Simulator
              </p>
              <p className="truncate font-mono text-[10px] tracking-[0.14em] text-slate-500 uppercase">
                SOC Console
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onCloseMobile}
            className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-transparent text-slate-400 hover:border-slate-800 hover:bg-slate-900 hover:text-slate-100 focus-visible:outline-2 focus-visible:outline-sky-500 lg:hidden"
            aria-label="Close navigation menu"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </button>
        </div>

        {/* Navigation Links */}
        <nav className="flex-1 overflow-y-auto px-2.5 py-4">
          <p
            className={`mb-2 px-2.5 font-mono text-[10px] font-medium tracking-[0.14em] text-slate-500 uppercase ${
              isCollapsed ? 'lg:hidden' : ''
            }`}
          >
            Monitoring
          </p>
          <ul className="space-y-1">
            {NAVIGATION_ITEMS.map((item) => {
              const Icon = item.icon
              return (
                <li key={item.id}>
                  <NavLink
                    to={item.path}
                    end={item.path === '/'}
                    onClick={onCloseMobile}
                    title={isCollapsed ? item.label : undefined}
                    className={({ isActive }) =>
                      `group relative flex items-center gap-3 rounded-md px-2.5 py-2 text-sm font-medium transition-colors focus-visible:outline-2 focus-visible:outline-sky-500 ${
                        isActive
                          ? 'bg-slate-800/80 text-slate-100'
                          : 'text-slate-400 hover:bg-slate-900 hover:text-slate-200'
                      } ${isCollapsed ? 'lg:justify-center lg:px-0' : ''}`
                    }
                  >
                    {({ isActive }) => (
                      <>
                        {isActive && (
                          <span
                            className="absolute top-1.5 bottom-1.5 left-0 w-[2px] rounded-full bg-sky-400"
                            aria-hidden="true"
                          />
                        )}
                        <Icon
                          className={`h-[18px] w-[18px] shrink-0 ${
                            isActive
                              ? 'text-sky-400'
                              : 'text-slate-500 group-hover:text-slate-300'
                          }`}
                          strokeWidth={1.75}
                          aria-hidden="true"
                        />
                        <span
                          className={`truncate ${isCollapsed ? 'lg:hidden' : ''}`}
                        >
                          {item.label}
                        </span>
                      </>
                    )}
                  </NavLink>
                </li>
              )
            })}
          </ul>
        </nav>

        {/* Footer Collapse Control (Desktop) */}
        <div className="hidden shrink-0 border-t border-slate-800 p-2.5 lg:block">
          <button
            type="button"
            onClick={onToggleCollapse}
            className={`flex w-full items-center gap-2.5 rounded-md px-2.5 py-2 text-xs font-medium text-slate-400 transition-colors hover:bg-slate-900 hover:text-slate-200 focus-visible:outline-2 focus-visible:outline-sky-500 ${
              isCollapsed ? 'justify-center px-0' : ''
            }`}
            aria-label={isCollapsed ? 'Expand sidebar' : 'Collapse sidebar'}
            title={isCollapsed ? 'Expand sidebar' : 'Collapse sidebar'}
          >
            {isCollapsed ? (
              <PanelLeftOpen className="h-4 w-4 shrink-0" aria-hidden="true" />
            ) : (
              <>
                <PanelLeftClose
                  className="h-4 w-4 shrink-0"
                  aria-hidden="true"
                />
                <span className="truncate">Collapse sidebar</span>
              </>
            )}
          </button>
        </div>
      </aside>
    </>
  )
}
