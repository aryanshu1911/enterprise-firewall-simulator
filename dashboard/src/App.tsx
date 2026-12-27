import { BrowserRouter, Route, Routes } from 'react-router-dom'
import { AppShell } from './components/layout'
import {
  AnalyticsPage,
  FirewallRulesPage,
  NetworkTopologyPage,
  NotFoundPage,
  OverviewPage,
  SecurityAlertsPage,
  TrafficMonitorPage,
} from './pages'
import './App.css'

export function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AppShell />}>
          <Route index element={<OverviewPage />} />
          <Route path="traffic-monitor" element={<TrafficMonitorPage />} />
          <Route path="firewall-rules" element={<FirewallRulesPage />} />
          <Route path="analytics" element={<AnalyticsPage />} />
          <Route path="security-alerts" element={<SecurityAlertsPage />} />
          <Route path="network-topology" element={<NetworkTopologyPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
