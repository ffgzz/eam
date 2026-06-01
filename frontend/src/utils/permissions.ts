import type { Permission } from '../types/role'
import type { RoleType } from '../types/user'

/**
 * Role-based permission mapping
 * Maps roles to their permissions based on spec
 */
export const rolePermissions: Record<RoleType, Permission[]> = {
  EMPLOYEE: [
    'asset:view:own',
    'borrow:create',
    'borrow:view:own',
    'repair:create:own',
    'return:apply:own',
  ],
  DEPT_MANAGER: [
    'asset:view:own',
    'asset:view:department',
    'borrow:approve:department',
    'borrow:view:department',
    'repair:approve:department',
    'return:approve:department',
  ],
  ASSET_ADMIN: [
    'asset:view:all',
    'asset:create',
    'asset:update',
    'asset:stock-in',
    'asset:stock-out',
    'borrow:approve',
    'borrow:view:all',
    'return:accept',
    'repair:create',
    'repair:update',
    'inventory:create',
    'inventory:execute',
    'retire:create',
  ],
  PROCUREMENT: [
    'asset:view:all',
    'procurement:create',
    'procurement:update',
    'supplier:create',
    'supplier:update',
  ],
  FINANCE: [
    'asset:view:all',
    'finance:view',
    'finance:review:retirement',
    'report:financial',
  ],
  SECURITY_OFFICER: [
    'asset:view:all',
    'security:quarantine',
    'security:unquarantine',
    'security:data-wipe',
    'audit:view',
  ],
  AUDITOR: [
    'asset:view:all',
    'audit:view',
    'report:view',
  ],
  SYSTEM_ADMIN: [
    'system:config',
    'user:create',
    'user:update',
    'role:config',
  ],
}

/**
 * Check if a role has a specific permission
 */
export function roleHasPermission(role: RoleType, permission: Permission): boolean {
  return rolePermissions[role]?.includes(permission) ?? false
}

/**
 * Get all permissions for a role
 */
export function getRolePermissions(role: RoleType): Permission[] {
  return rolePermissions[role] || []
}
