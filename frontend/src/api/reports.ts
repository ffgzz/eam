import axiosInstance from './axios'

/**
 * Dashboard statistics
 */
export interface DashboardStats {
  totalAssets: number
  inStockCount: number
  borrowedCount: number
  underMaintenanceCount: number
  overdueBorrowCount: number
  statusDistribution: Record<string, number>
}

/**
 * Get dashboard statistics
 */
export async function getDashboardStats(): Promise<DashboardStats> {
  const response = await axiosInstance.get<DashboardStats>('/reports/dashboard')
  return response.data
}

/**
 * Get asset status distribution
 */
export async function getAssetStatusDistribution(): Promise<Record<string, number>> {
  const response = await axiosInstance.get<Record<string, number>>('/reports/asset-status-distribution')
  return response.data
}

/**
 * Get asset count by department
 */
export async function getDepartmentAssetCount(): Promise<Record<string, number>> {
  const response = await axiosInstance.get<Record<string, number>>('/reports/department-asset-count')
  return response.data
}

/**
 * Get overdue borrow rate
 */
export async function getOverdueRate(days: number = 30): Promise<{
  overdueCount: number
  totalCount: number
  overdueRate: number
}> {
  const response = await axiosInstance.get('/reports/overdue-rate', {
    params: { days },
  })
  return response.data
}
