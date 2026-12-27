export type ConnectionStatus = 'connected' | 'degraded' | 'disconnected' | 'standby'

export interface SystemStatus {
  status: ConnectionStatus
  label: string
  detail: string
  apiBaseUrl: string
  lastCheckedAt: string | null
}
