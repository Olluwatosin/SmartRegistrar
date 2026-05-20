import axios, { AxiosError, AxiosInstance } from 'axios'
import toast from 'react-hot-toast'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

class ApiClient {
  private client: AxiosInstance

  constructor() {
    this.client = axios.create({
      baseURL: `${API_URL}/api/v1`,
      headers: {
        'Content-Type': 'application/json',
      },
    })

    // Request interceptor to add auth token
    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('access_token')
        if (token) {
          config.headers.Authorization = `Bearer ${token}`
        }
        return config
      },
      (error) => Promise.reject(error)
    )

    // Response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response.data,
      async (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Try to refresh token
          const refreshToken = localStorage.getItem('refresh_token')
          if (refreshToken) {
            try {
              const data = await axios.post(`${API_URL}/api/v1/auth/refresh`, null, {
                params: { refresh_token: refreshToken },
              })
              localStorage.setItem('access_token', data.data.access_token)
              localStorage.setItem('refresh_token', data.data.refresh_token)
              
              // Retry original request
              error.config!.headers.Authorization = `Bearer ${data.data.access_token}`
              return axios(error.config!)
            } catch (refreshError) {
              // Refresh failed, logout
              localStorage.removeItem('access_token')
              localStorage.removeItem('refresh_token')
              window.location.href = '/login'
            }
          } else {
            window.location.href = '/login'
          }
        }

        if (error.response) {
          const message = error.response.data?.detail || 'An error occurred'
          toast.error(message)
        } else if (error.request) {
          toast.error('Network error. Please check your connection.')
        }

        return Promise.reject(error)
      }
    )
  }

  async get<T = any>(url: string, config = {}): Promise<T> {
    return this.client.get(url, config)
  }

  async post<T = any>(url: string, data = {}, config = {}): Promise<T> {
    return this.client.post(url, data, config)
  }

  async put<T = any>(url: string, data = {}, config = {}): Promise<T> {
    return this.client.put(url, data, config)
  }

  async patch<T = any>(url: string, data = {}, config = {}): Promise<T> {
    return this.client.patch(url, data, config)
  }

  async delete<T = any>(url: string, config = {}): Promise<T> {
    return this.client.delete(url, config)
  }
}

export const apiClient = new ApiClient()

