import axios, { type AxiosInstance } from 'axios'

/**
 * Base URL for the FastAPI backend.
 * Configure via VITE_API_BASE_URL in a local .env file when connecting the backend.
 */
export const API_BASE_URL: string =
  import.meta.env.VITE_API_BASE_URL?.trim() || 'http://localhost:8000'

/**
 * Pre-configured Axios client instance reserved for FastAPI integration.
 * No endpoints are called automatically until backend integration is wired.
 */
export const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    Accept: 'application/json',
    'Content-Type': 'application/json',
  },
})
