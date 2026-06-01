import axios, { AxiosInstance, AxiosError, InternalAxiosRequestConfig } from 'axios'
import { message } from 'antd'

// Create axios instance with default config
const axiosInstance: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api/v1',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor to add auth token
axiosInstance.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('accessToken')
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor to handle common errors
axiosInstance.interceptors.response.use(
  (response) => {
    return response
  },
  async (error: AxiosError) => {
    if (error.response) {
      switch (error.response.status) {
        case 401:
          // Unauthorized - clear token and redirect to login
          localStorage.removeItem('accessToken')
          localStorage.removeItem('user')
          if (window.location.pathname !== '/login') {
            message.error('登录已过期，请重新登录')
            window.location.href = '/login'
          }
          break
        case 403:
          message.error('您没有权限执行此操作')
          break
        case 404:
          message.error('请求的资源不存在')
          break
        case 500:
          message.error('服务器错误，请稍后重试')
          break
        default:
          if (error.response.data && typeof error.response.data === 'object' && 'message' in error.response.data) {
            message.error((error.response.data as { message: string }).message)
          }
      }
    } else if (error.request) {
      message.error('网络错误，请检查您的网络连接')
    }

    return Promise.reject(error)
  }
)

export default axiosInstance
