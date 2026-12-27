import { useSyncExternalStore } from 'react'
import axios from 'axios'
import { API_BASE_URL, apiClient } from '../services'
import type { SystemStatus } from '../types'

const HEALTH_CHECK_INTERVAL_MS = 10000
const EXPECTED_HEALTH_STATUS = 'healthy'
const EXPECTED_SERVICE_NAME = 'firewall-monitoring-backend'

interface HealthResponse {
  status: string
  service: string
}

const INITIAL_STATUS: SystemStatus = {
  status: 'standby',
  label: 'Checking',
  detail: 'Checking backend health...',
  apiBaseUrl: API_BASE_URL,
  lastCheckedAt: null,
}

let currentStatus: SystemStatus = INITIAL_STATUS
let lastSuccessfulCheckAt: string | null = null
let intervalId: number | null = null
let activeController: AbortController | null = null
let isCheckInFlight = false
const listeners = new Set<() => void>()

function emitChange(): void {
  listeners.forEach((listener) => listener())
}

function setStatus(next: SystemStatus): void {
  currentStatus = next
  emitChange()
}

function formatCheckTime(date: Date): string {
  return date.toLocaleTimeString([], {
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hour12: false,
  })
}

function isHealthyResponse(data: unknown): data is HealthResponse {
  if (typeof data !== 'object' || data === null) {
    return false
  }
  const record = data as Record<string, unknown>
  return (
    record.status === EXPECTED_HEALTH_STATUS &&
    record.service === EXPECTED_SERVICE_NAME
  )
}

function formatErrorDetail(error: unknown): string {
  if (axios.isAxiosError(error)) {
    if (error.response) {
      return `Backend returned HTTP ${error.response.status}`
    }
    if (error.code === 'ECONNABORTED') {
      return 'Health check timed out'
    }
    return 'Unable to reach backend'
  }
  return 'Health check failed unexpectedly'
}

async function performHealthCheck(): Promise<void> {
  if (isCheckInFlight || listeners.size === 0) {
    return
  }

  isCheckInFlight = true
  const controller = new AbortController()
  activeController = controller

  try {
    const response = await apiClient.get<unknown>('/health', {
      signal: controller.signal,
    })

    if (controller.signal.aborted || listeners.size === 0) {
      return
    }

    if (isHealthyResponse(response.data)) {
      const checkedAt = formatCheckTime(new Date())
      lastSuccessfulCheckAt = checkedAt
      setStatus({
        status: 'connected',
        label: 'Online',
        detail: `Backend healthy (${EXPECTED_SERVICE_NAME}) — last successful check at ${checkedAt}`,
        apiBaseUrl: API_BASE_URL,
        lastCheckedAt: checkedAt,
      })
    } else {
      const detail = lastSuccessfulCheckAt
        ? `Unexpected health response — last successful check at ${lastSuccessfulCheckAt}`
        : 'Unexpected health response from backend'
      setStatus({
        status: 'disconnected',
        label: 'Offline',
        detail,
        apiBaseUrl: API_BASE_URL,
        lastCheckedAt: lastSuccessfulCheckAt,
      })
    }
  } catch (error) {
    if (axios.isCancel(error) || controller.signal.aborted || listeners.size === 0) {
      return
    }

    const reason = formatErrorDetail(error)
    const detail = lastSuccessfulCheckAt
      ? `${reason} — last successful check at ${lastSuccessfulCheckAt}`
      : reason

    setStatus({
      status: 'disconnected',
      label: 'Offline',
      detail,
      apiBaseUrl: API_BASE_URL,
      lastCheckedAt: lastSuccessfulCheckAt,
    })
  } finally {
    if (activeController === controller) {
      activeController = null
      isCheckInFlight = false
    }
  }
}

function startPolling(): void {
  if (intervalId !== null) {
    return
  }
  void performHealthCheck()
  intervalId = window.setInterval(() => {
    void performHealthCheck()
  }, HEALTH_CHECK_INTERVAL_MS)
}

function stopPolling(): void {
  if (intervalId !== null) {
    window.clearInterval(intervalId)
    intervalId = null
  }
  if (activeController !== null) {
    activeController.abort()
    activeController = null
  }
  isCheckInFlight = false
}

function subscribe(listener: () => void): () => void {
  listeners.add(listener)
  if (listeners.size === 1) {
    startPolling()
  }

  return () => {
    listeners.delete(listener)
    if (listeners.size === 0) {
      stopPolling()
    }
  }
}

function getSnapshot(): SystemStatus {
  return currentStatus
}

/**
 * Monitors backend health by polling `GET /health` via the shared Axios client.
 * Shares a single polling loop across all mounted consumers to avoid duplicate
 * or overlapping requests, and stops polling cleanly when the last consumer unmounts.
 */
export function useSystemStatus(): SystemStatus {
  return useSyncExternalStore(subscribe, getSnapshot, getSnapshot)
}
