import axiosInstance from './axios'
import type { Role, RoleCreate, RoleUpdate } from '../types/role'

/**
 * List roles
 */
export async function listRoles(): Promise<Role[]> {
  const response = await axiosInstance.get<Role[]>('/roles/')
  return response.data
}

/**
 * Get role by ID
 */
export async function getRole(roleId: string): Promise<Role> {
  const response = await axiosInstance.get<Role>(`/roles/${roleId}`)
  return response.data
}

/**
 * Create role
 */
export async function createRole(data: RoleCreate): Promise<Role> {
  const response = await axiosInstance.post<Role>('/roles/', data)
  return response.data
}

/**
 * Update role
 */
export async function updateRole(roleId: string, data: RoleUpdate): Promise<Role> {
  const response = await axiosInstance.put<Role>(`/roles/${roleId}`, data)
  return response.data
}
