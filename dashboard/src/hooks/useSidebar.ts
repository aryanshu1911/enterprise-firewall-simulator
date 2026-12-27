import { useCallback, useEffect, useState } from 'react'

const STORAGE_KEY = 'soc.sidebar.collapsed'

function readStoredCollapseState(): boolean {
  try {
    return window.localStorage.getItem(STORAGE_KEY) === 'true'
  } catch {
    return false
  }
}

export interface UseSidebarResult {
  isCollapsed: boolean
  isMobileOpen: boolean
  toggleCollapse: () => void
  openMobile: () => void
  closeMobile: () => void
}

export function useSidebar(): UseSidebarResult {
  const [isCollapsed, setIsCollapsed] = useState<boolean>(readStoredCollapseState)
  const [isMobileOpen, setIsMobileOpen] = useState<boolean>(false)

  useEffect(() => {
    try {
      window.localStorage.setItem(STORAGE_KEY, String(isCollapsed))
    } catch {
      // Ignore storage access errors in restricted browser contexts.
    }
  }, [isCollapsed])

  const toggleCollapse = useCallback(() => {
    setIsCollapsed((prev) => !prev)
  }, [])

  const openMobile = useCallback(() => {
    setIsMobileOpen(true)
  }, [])

  const closeMobile = useCallback(() => {
    setIsMobileOpen(false)
  }, [])

  return {
    isCollapsed,
    isMobileOpen,
    toggleCollapse,
    openMobile,
    closeMobile,
  }
}
