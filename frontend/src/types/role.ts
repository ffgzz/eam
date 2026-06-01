/**
 * Role and permission types based on spec RBAC model
 */

// Permission type
export type Permission =
  | 'asset:view:own'
  | 'asset:view:department'
  | 'asset:view:all'
  | 'asset:create'
  | 'asset:update'
  | 'asset:stock-in'
  | 'asset:stock-out'
  | 'borrow:create'
  | 'borrow:view:own'
  | 'borrow:view:department'
  | 'borrow:view:all'
  | 'borrow:approve'
  | 'borrow:approve:department'
  | 'return:accept'
  | 'repair:create'
  | 'repair:create:own'
  | 'repair:update'
  | 'repair:approve:department'
  | 'return:apply:own'
  | 'return:approve:department'
  | 'inventory:create'
  | 'inventory:execute'
  | 'retire:create'
  | 'finance:view'
  | 'finance:review:retirement'
  | 'report:view'
  | 'report:financial'
  | 'security:quarantine'
  | 'security:unquarantine'
  | 'security:data-wipe'
  | 'audit:view'
  | 'system:config'
  | 'user:create'
  | 'user:update'
  | 'role:config'
  | 'procurement:create'
  | 'procurement:update'
  | 'supplier:create'
  | 'supplier:update'

// Role entity
export interface Role {
  id: string
  name: string
  code: string
  description: string
  permissions: Permission[]
  createdAt: string
  updatedAt?: string
}

// Role creation input
export interface RoleCreate {
  name: string
  code: string
  description: string
  permissions: Permission[]
}

// Role update input
export interface RoleUpdate {
  name?: string
  description?: string
  permissions?: Permission[]
}

// Permission group for UI display
export interface PermissionGroup {
  group: string
  permissions: Permission[]
}

// Permission display labels
export const PermissionLabels: Record<Permission, string> = {
  'asset:view:own': '查看自己名下的资产',
  'asset:view:department': '查看本部门资产',
  'asset:view:all': '查看所有资产',
  'asset:create': '创建资产',
  'asset:update': '更新资产',
  'asset:stock-in': '资产入库',
  'asset:stock-out': '资产出库',
  'borrow:create': '创建借用申请',
  'borrow:view:own': '查看自己的借用申请',
  'borrow:view:department': '查看本部门借用申请',
  'borrow:view:all': '查看所有借用申请',
  'borrow:approve': '审批借用申请',
  'return:accept': '归还验收',
  'repair:create': '创建维修工单',
  'repair:create:own': '创建自己的维修工单',
  'repair:update': '更新维修工单',
  'repair:approve:department': '审批本部门维修工单',
  'return:apply:own': '申请归还自己的资产',
  'return:approve:department': '审批本部门归还申请',
  'inventory:create': '创建盘点任务',
  'inventory:execute': '执行盘点',
  'retire:create': '发起报废申请',
  'finance:view': '查看财务数据',
  'finance:review:retirement': '报废财务复核',
  'report:view': '查看报表',
  'report:financial': '查看财务报表',
  'security:quarantine': '隔离资产',
  'security:unquarantine': '解除隔离',
  'security:data-wipe': '数据擦除',
  'audit:view': '查看审计日志',
  'system:config': '系统配置',
  'user:create': '创建用户',
  'user:update': '更新用户',
  'role:config': '角色配置',
  'borrow:approve:department': '审批本部门借用申请',
  'procurement:create': '创建采购订单',
  'procurement:update': '更新采购订单',
  'supplier:create': '创建供应商',
  'supplier:update': '更新供应商',
}
