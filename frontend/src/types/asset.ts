/**
 * Asset types based on spec ENT-003
 */

// Asset status enum
export type AssetStatus =
  | 'PLANNED'
  | 'ORDERED'
  | 'RECEIVED'
  | 'IN_STOCK'
  | 'RESERVED'
  | 'IN_USE'
  | 'BORROWED'
  | 'IN_TRANSIT'
  | 'UNDER_MAINTENANCE'
  | 'QUARANTINED'
  | 'RETIRED'
  | 'DISPOSED'
  | 'LOST'
  | 'STOLEN'

// Asset type enum
export type AssetType = 'HARDWARE' | 'SOFTWARE' | 'CLOUD' | 'GENERAL'

// Asset entity
export interface Asset {
  assetTag: string
  assetType: AssetType
  serialNumber?: string
  brand?: string
  model?: string
  purchaseDate?: string
  purchaseAmount?: number
  warrantyExpiry?: string
  location?: string
  description?: string
  status: AssetStatus
  departmentId?: string
  departmentName?: string
  responsibleId?: string
  responsibleName?: string
  createdAt: string
  updatedAt?: string
}

// Asset creation input
export interface AssetCreate {
  assetType: AssetType
  serialNumber?: string
  brand?: string
  model?: string
  purchaseDate?: string
  purchaseAmount?: number
  warrantyExpiry?: string
  location?: string
  description?: string
  departmentId?: string
  responsibleId?: string
}

// Asset update input
export interface AssetUpdate {
  brand?: string
  model?: string
  serialNumber?: string
  location?: string
  departmentId?: string
  responsibleId?: string
  description?: string
}

// Asset stock-in (入库) input
export interface AssetStockIn {
  acceptanceResult: 'pass' | 'fail'
  acceptanceComment?: string
  supplier?: string
}

// Asset query parameters
export interface AssetListQuery {
  assetType?: AssetType
  status?: AssetStatus
  departmentId?: string
  responsibleId?: string
  location?: string
  keyword?: string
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

// Asset status display labels
export const AssetStatusLabels: Record<AssetStatus, string> = {
  PLANNED: '计划采购',
  ORDERED: '已下单',
  RECEIVED: '已到货',
  IN_STOCK: '在库可用',
  RESERVED: '已预留',
  IN_USE: '使用中',
  BORROWED: '借用中',
  IN_TRANSIT: '调拨中',
  UNDER_MAINTENANCE: '维修中',
  QUARANTINED: '隔离中',
  RETIRED: '已退役',
  DISPOSED: '已处置',
  LOST: '丢失',
  STOLEN: '被盗',
}

// Asset type display labels
export const AssetTypeLabels: Record<AssetType, string> = {
  HARDWARE: '硬件资产',
  SOFTWARE: '软件资产',
  CLOUD: '云资产',
  GENERAL: '通用资产',
}
