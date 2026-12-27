import { useMemo } from 'react'
import { API_BASE_URL } from '../services'
import type { SystemStatus } from '../types'

/**
 * Provides the backend connection status displayed in the dashboard header.
 * Currently reports standby state without firing mock or unconfigured requests.
 * Wire this hook to the FastAPI health endpoint via `apiClient` when ready.
 */
export function useSystemStatus(): SystemStatus {
  return useMemo<SystemStatus>(
    () => ({
      status: 'standby',
      label: 'API Standby',
      detail: 'Backend telemetry not connected yet',
      apiBaseUrl: API_BASE_URL,
      lastCheckedAt: null,
    }),
    [],
  )
}
