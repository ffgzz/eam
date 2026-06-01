import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { User, RoleType } from '../types/user'

interface AuthState {
  user: User | null
  accessToken: string | null
  isAuthenticated: boolean

  // Actions
  setAuth: (user: User, accessToken: string) => void
  logout: () => void
  hasPermission: (permission: string) => boolean
  hasRole: (role: RoleType) => boolean
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      accessToken: null,
      isAuthenticated: false,

      setAuth: (user, accessToken) => {
        set({
          user,
          accessToken,
          isAuthenticated: true,
        })
        localStorage.setItem('accessToken', accessToken)
        localStorage.setItem('user', JSON.stringify(user))
      },

      logout: () => {
        set({
          user: null,
          accessToken: null,
          isAuthenticated: false,
        })
        localStorage.removeItem('accessToken')
        localStorage.removeItem('user')
      },

      hasPermission: (permission) => {
        const { user } = get()
        if (!user) return false

        // Role-based permission mapping
        const rolePermissions: Record<RoleType, string[]> = {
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

        // Check if any of user's roles have the permission
        return user.roles.some((role) => {
          const permissions = rolePermissions[role as RoleType] || []
          return permissions.includes(permission)
        })
      },

      hasRole: (role) => {
        const { user } = get()
        if (!user) return false
        return user.roles.includes(role)
      },
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({
        user: state.user,
        accessToken: state.accessToken,
        isAuthenticated: state.isAuthenticated,
      }),
    }
  )
)
