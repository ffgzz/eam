import { ReactNode } from 'react'
import { useAuthStore } from '../store/authStore'

interface PermissionGuardProps {
  children: ReactNode
  requiredPermissions: string[]
  requireAll?: boolean
}

/**
 * PermissionGuard - Component to conditionally render based on permissions
 * @param requiredPermissions - Array of permission strings
 * @param requireAll - If true, user must have all permissions; if false, any one is sufficient
 */
const PermissionGuard: React.FC<PermissionGuardProps> = ({
  children,
  requiredPermissions,
  requireAll = false,
}) => {
  const { hasPermission, isAuthenticated } = useAuthStore()

  if (!isAuthenticated) {
    return null
  }

  const checkPermission = () => {
    if (requireAll) {
      return requiredPermissions.every((permission) => hasPermission(permission))
    }
    return requiredPermissions.some((permission) => hasPermission(permission))
  }

  if (!checkPermission()) {
    return null
  }

  return <>{children}</>
}

export default PermissionGuard
