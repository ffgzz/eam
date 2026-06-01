import axiosInstance from './axios'
import type { Asset, AssetCreate, AssetUpdate, AssetStockIn, AssetListQuery, PaginatedResponse, AssetStatus, AssetType } from '../types/asset'

/**
 * List assets with filters and pagination
 */
export async function listAssets(query: AssetListQuery): Promise<PaginatedResponse<Asset>> {
  const params = new URLSearchParams()
  if (query.assetType) params.append('asset_type', query.assetType)
  if (query.status) params.append('status', query.status)
  if (query.departmentId) params.append('department_id', query.departmentId)
  if (query.responsibleId) params.append('responsible_id', query.responsibleId)
  if (query.location) params.append('location', query.location)
  if (query.keyword) params.append('keyword', query.keyword)
  params.append('page', String(query.page || 1))
  params.append('page_size', String(query.pageSize || 20))

  const response = await axiosInstance.get<PaginatedResponse<Asset>>(`/assets/?${params.toString()}`)
  return response.data
}

/**
 * Get asset by ID
 */
export async function getAsset(assetId: string): Promise<Asset> {
  const response = await axiosInstance.get<Asset>(`/assets/${assetId}`)
  return response.data
}

/**
 * Create new asset
 */
export async function createAsset(data: AssetCreate): Promise<Asset> {
  const response = await axiosInstance.post<Asset>('/assets/', data)
  return response.data
}

/**
 * Update asset
 */
export async function updateAsset(assetId: string, data: AssetUpdate): Promise<Asset> {
  const response = await axiosInstance.put<Asset>(`/assets/${assetId}`, data)
  return response.data
}

/**
 * Stock in asset (入库)
 */
export async function stockInAsset(assetId: string, data: AssetStockIn): Promise<Asset> {
  const response = await axiosInstance.post<Asset>(`/assets/${assetId}/stock-in`, data)
  return response.data
}

/**
 * Export assets to Excel
 */
export async function exportAssets(params: {
  assetType?: AssetType
  status?: AssetStatus
  departmentId?: string
}): Promise<Blob> {
  const response = await axiosInstance.get('/assets/export', {
    params,
    responseType: 'blob',
  })
  return response.data
}
