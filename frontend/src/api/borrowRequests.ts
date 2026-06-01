import axiosInstance from './axios'
import type { BorrowRequest, BorrowRequestCreate, BorrowRequestApproval, BorrowRequestQuery, PaginatedResponse, ReturnAcceptance } from '../types/borrowRequest'

/**
 * List borrow requests with filters
 */
export async function listBorrowRequests(query: BorrowRequestQuery): Promise<PaginatedResponse<BorrowRequest>> {
  const params = new URLSearchParams()
  if (query.status) params.append('status', query.status)
  if (query.applicantId) params.append('applicant_id', query.applicantId)
  if (query.assetId) params.append('asset_id', query.assetId)
  params.append('page', String(query.page || 1))
  params.append('page_size', String(query.pageSize || 20))

  const response = await axiosInstance.get<PaginatedResponse<BorrowRequest>>(`/borrow-requests/?${params.toString()}`)
  return response.data
}

/**
 * Get borrow request by ID
 */
export async function getBorrowRequest(requestId: string): Promise<BorrowRequest> {
  const response = await axiosInstance.get<BorrowRequest>(`/borrow-requests/${requestId}`)
  return response.data
}

/**
 * Create borrow request
 */
export async function createBorrowRequest(data: BorrowRequestCreate): Promise<BorrowRequest> {
  const response = await axiosInstance.post<BorrowRequest>('/borrow-requests/', data)
  return response.data
}

/**
 * Update borrow request
 */
export async function updateBorrowRequest(requestId: string, data: Partial<BorrowRequestCreate>): Promise<BorrowRequest> {
  const response = await axiosInstance.put<BorrowRequest>(`/borrow-requests/${requestId}`, data)
  return response.data
}

/**
 * Cancel borrow request
 */
export async function cancelBorrowRequest(requestId: string): Promise<void> {
  await axiosInstance.delete(`/borrow-requests/${requestId}`)
}

/**
 * List pending approvals for current user
 */
export async function listPendingApprovals(): Promise<BorrowRequest[]> {
  const response = await axiosInstance.get<BorrowRequest[]>('/approvals/pending')
  return response.data
}

/**
 * Approve borrow request
 */
export async function approveBorrowRequest(data: BorrowRequestApproval): Promise<BorrowRequest> {
  const response = await axiosInstance.post<BorrowRequest>('/approvals/approve', data)
  return response.data
}

/**
 * Reject borrow request
 */
export async function rejectBorrowRequest(data: BorrowRequestApproval): Promise<BorrowRequest> {
  const response = await axiosInstance.post<BorrowRequest>('/approvals/reject', data)
  return response.data
}

/**
 * List pending returns
 */
export async function listPendingReturns(): Promise<BorrowRequest[]> {
  const response = await axiosInstance.get<BorrowRequest[]>('/returns/pending')
  return response.data
}

/**
 * Accept return
 */
export async function acceptReturn(data: ReturnAcceptance): Promise<BorrowRequest> {
  const response = await axiosInstance.post<BorrowRequest>('/returns/accept', data)
  return response.data
}
