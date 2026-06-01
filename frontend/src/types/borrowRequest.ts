/**
 * BorrowRequest types based on spec ENT-004
 */

// Borrow request status enum
export type BorrowRequestStatus =
  | 'PENDING'
  | 'DEPT_APPROVED'
  | 'ADMIN_APPROVED'
  | 'APPROVED'
  | 'REJECTED'
  | 'CLOSED'

// Approval info
export interface ApprovalInfo {
  approverId: string
  approverName: string
  result: 'APPROVED' | 'REJECTED'
  comment?: string
  timestamp: string
}

// Borrow request entity
export interface BorrowRequest {
  id: string
  applicantId: string
  applicantName: string
  assetId: string
  assetTag: string
  assetName: string
  reason: string
  expectedReturnDate: string
  status: BorrowRequestStatus
  approvalHistory: ApprovalInfo[]
  createdAt: string
  updatedAt?: string
}

// Borrow request creation input
export interface BorrowRequestCreate {
  assetId: string
  reason: string
  expectedReturnDate: string
}

// Borrow request update input
export interface BorrowRequestUpdate {
  reason?: string
  expectedReturnDate?: string
}

// Borrow request approval input
export interface BorrowRequestApproval {
  requestId: string
  result: 'APPROVED' | 'REJECTED'
  comment?: string
}

// Return acceptance result
export type ReturnAcceptanceResult = 'NORMAL' | 'DAMAGED' | 'MISSING' | 'LOST'

// Return acceptance input
export interface ReturnAcceptance {
  requestId: string
  result: ReturnAcceptanceResult
  comment: string
  damagedDescription?: string
}

// Borrow request query parameters
export interface BorrowRequestQuery {
  status?: BorrowRequestStatus
  applicantId?: string
  assetId?: string
  page?: number
  pageSize?: number
}

// Paginated response for borrow requests
export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  pageSize: number
  totalPages: number
}

// Borrow request status display labels
export const BorrowRequestStatusLabels: Record<BorrowRequestStatus, string> = {
  PENDING: '待审批',
  DEPT_APPROVED: '部门已审批',
  ADMIN_APPROVED: '资产管理员已审批',
  APPROVED: '已通过',
  REJECTED: '已驳回',
  CLOSED: '已关闭',
}

// Return acceptance result labels
export const ReturnAcceptanceLabels: Record<ReturnAcceptanceResult, string> = {
  NORMAL: '正常',
  DAMAGED: '损坏',
  MISSING: '缺失',
  LOST: '丢失',
}
