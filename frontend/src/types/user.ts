/**
 * User types based on spec ENT-001
 */

// User entity
export interface User {
  id: string
  username: string
  displayName: string
  departmentId?: string
  departmentName?: string
  岗位?: string
  roles: RoleType[]
  isActive: boolean
  createdAt: string
  updatedAt?: string
}

// User creation input
export interface UserCreate {
  username: string
  password: string
  displayName: string
  departmentId?: string
  岗位?: string
  roles: RoleType[]
}

// User update input
export interface UserUpdate {
  displayName?: string
  departmentId?: string
  岗位?: string
  isActive?: boolean
}

// User login credentials
export interface UserLogin {
  username: string
  password: string
}

// JWT Token response
export interface TokenResponse {
  accessToken: string
  tokenType: string
  expiresIn: number
  user: User
}

// Role type enum
export type RoleType =
  | 'EMPLOYEE'
  | 'DEPT_MANAGER'
  | 'ASSET_ADMIN'
  | 'PROCUREMENT'
  | 'FINANCE'
  | 'SECURITY_OFFICER'
  | 'AUDITOR'
  | 'SYSTEM_ADMIN'

// Role display labels
export const RoleLabels: Record<RoleType, string> = {
  EMPLOYEE: '普通员工',
  DEPT_MANAGER: '部门经理',
  ASSET_ADMIN: '资产管理员',
  PROCUREMENT: '采购人员',
  FINANCE: '财务人员',
  SECURITY_OFFICER: '安全管理员',
  AUDITOR: '审计员',
  SYSTEM_ADMIN: '系统管理员',
}
