/**
 * AuditLog types based on spec ENT-009
 */

// Audit log entity
export interface AuditLog {
  id: string
  operatorId: string
  operatorName: string
  timestamp: string
  objectType: string
  objectId: string
  action: string
  beforeData?: Record<string, any>
  afterData?: Record<string, any>
  ip?: string
  userAgent?: string
}

// Audit log query parameters
export interface AuditLogQuery {
  operatorId?: string
  objectType?: string
  objectId?: string
  action?: string
  startTime?: string
  endTime?: string
  page?: number
  pageSize?: number
}

// Paginated response
export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  pageSize: number
  totalPages: number
}
