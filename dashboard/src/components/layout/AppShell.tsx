import { useEffect } from 'react'
import { Outlet, useLocation } from 'react-router-dom'
import { useSidebar, useSystemStatus } from '../../hooks'
import { findNavItemByPath } from './navigationConfig'
import { Sidebar } from './Sidebar'
import { Topbar } from './Topbar'

export function AppShell() {
  const location = useLocation()
  const systemStatus = useSystemStatus()
  const {
    isCollapsed,
    isMobileOpen,
    toggleCollapse,
    openMobile,
    closeMobile,
  } = useSidebar()

  const activeNav = findNavItemByPath(location.pathname)

  useEffect(() => {
    closeMobile()
  }, [location.pathname, closeMobile])

  useEffect(() => {
    if (!isMobileOpen) return
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        closeMobile()
      }
    }
    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [isMobileOpen, closeMobile])

  return (
    <div className="flex h-screen w-full overflow-hidden bg-soc-base text-soc-text">
      <Sidebar
        isCollapsed={isCollapsed}
        isMobileOpen={isMobileOpen}
        onToggleCollapse={toggleCollapse}
        onCloseMobile={closeMobile}
      />

      <div className="flex min-w-0 flex-1 flex-col overflow-hidden">
        <Topbar
          activeNav={activeNav}
          systemStatus={systemStatus}
          onOpenMobileMenu={openMobile}
        />

        <main className="flex-1 overflow-y-auto px-4 py-6 sm:px-6 lg:px-8">
          <div className="mx-auto w-full max-w-[1440px]">
            <Outlet />
          </div>
        </main>
      </div>
    </div>
  )
}
