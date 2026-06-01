import axiosInstance from './axios'
import type { User, UserCreate, UserUpdate } from '../types/user'

/**
 * List users
 */
export async function listUsers(params: {
  page?: number
  pageSize?: number
} = {}): Promise<{ items: User[]; total: number }> {
  const response = await axiosInstance.get('/users/', {
    params: {
      page: params.page || 1,
      page_size: params.pageSize || 100,
    },
  })
  return response.data
}

/**
 * Get user by ID
 */
export async function getUser(userId: string): Promise<User> {
  const response = await axiosInstance.get<User>(`/users/${userId}`)
  return response.data
}

/**
 * Create user
 */
export async function createUser(data: UserCreate): Promise<User> {
  const response = await axiosInstance.post<User>('/users/', data)
  return response.data
}

/**
 * Update user
 */
export async function updateUser(userId: string, data: UserUpdate): Promise<User> {
  const response = await axiosInstance.put<User>(`/users/${userId}`, data)
  return response.data
}
