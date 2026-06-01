import axiosInstance from './axios'
import type { AuditLog, PaginatedResponse } from '../types/auditLog'

/**
 * Audit log query parameters
 */
export interface AuditLogQueryParams {
  operatorId?: string
  objectType?: string
  objectId?: string
  action?: string
  startTime?: string
  endTime?: string
  page?: number
  pageSize?: number
}

/**
 * List audit logs with filters
 */
export async function listAuditLogs(query: AuditLogQueryParams): Promise<PaginatedResponse<AuditLog>> {
  const params = new URLSearchParams()
  if (query.operatorId) params.append('operator_id', query.operatorId)
  if (query.objectType) params.append('object_type', query.objectType)
  if (query.objectId) params.append('object_id', query.objectId)
  if (query.action) params.append('action', query.action)
  if (query.startTime) params.append('start_time', query.startTime)
  if (query.endTime) params.append('end_time', query.endTime)
  params.append('page', String(query.page || 1))
  params.append('page_size', String(query.pageSize || 20))

  const response = await axiosInstance.get<PaginatedResponse<AuditLog>>(`/audit-logs/?${params.toString()}`)
  return response.data
}

/**
 * Get audit log by ID
 */
export async function getAuditLog(logId: string): Promise<AuditLog> {
  const response = await axiosInstance.get<AuditLog>(`/audit-logs/${logId}`)
  return response.data
}
