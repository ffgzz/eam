import { Tag } from 'antd'
import { AssetStatus } from '../types/asset'
import { BorrowRequestStatus } from '../types/borrowRequest'

interface StatusTagProps {
  status: AssetStatus | BorrowRequestStatus | string
}

/**
 * StatusTag - Renders status as colored tag
 * Maps status codes to Ant Design tag colors
 */
const StatusTag: React.FC<StatusTagProps> = ({ status }) => {
  const getColor = (status: string): string => {
    const colorMap: Record<string, string> = {
      // Asset statuses
      PLANNED: 'default',
      ORDERED: 'blue',
      RECEIVED: 'cyan',
      IN_STOCK: 'green',
      RESERVED: 'orange',
      IN_USE: 'processing',
      BORROWED: 'purple',
      IN_TRANSIT: 'gold',
      UNDER_MAINTENANCE: 'warning',
      QUARANTINED: 'error',
      RETIRED: 'default',
      DISPOSED: 'default',
      LOST: 'error',
      STOLEN: 'error',
      // Borrow request statuses
      PENDING: 'orange',
      DEPT_APPROVED: 'blue',
      ADMIN_APPROVED: 'processing',
      APPROVED: 'green',
      REJECTED: 'red',
      CLOSED: 'default',
    }
    return colorMap[status] || 'default'
  }

  const getLabel = (status: string): string => {
    const labelMap: Record<string, string> = {
      // Asset statuses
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
      // Borrow request statuses
      PENDING: '待审批',
      DEPT_APPROVED: '部门已审批',
      ADMIN_APPROVED: '资产管理员已审批',
      APPROVED: '已通过',
      REJECTED: '已驳回',
      CLOSED: '已关闭',
    }
    return labelMap[status] || status
  }

  return (
    <Tag color={getColor(status)}>
      {getLabel(status)}
    </Tag>
  )
}

export default StatusTag
