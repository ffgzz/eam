import { Routes, Route, Navigate } from 'react-router-dom'
import { useAuthStore } from './store/authStore'
import AppLayout from './layouts/AppLayout'
import AuthLayout from './layouts/AuthLayout'
import LoginPage from './pages/LoginPage'
import DashboardPage from './pages/DashboardPage'
import AssetListPage from './pages/assets/AssetListPage'
import AssetDetailPage from './pages/assets/AssetDetailPage'
import AssetCreatePage from './pages/assets/AssetCreatePage'
import AssetCheckinPage from './pages/assets/AssetCheckinPage'
import BorrowRequestListPage from './pages/borrow/BorrowRequestListPage'
import BorrowRequestCreatePage from './pages/borrow/BorrowRequestCreatePage'
import BorrowApprovalPage from './pages/borrow/BorrowApprovalPage'
import ReturnAcceptancePage from './pages/borrow/ReturnAcceptancePage'
import AuditLogPage from './pages/audit/AuditLogPage'
import AssetReportPage from './pages/reports/AssetReportPage'
import UserListPage from './pages/users/UserListPage'
import RoleListPage from './pages/roles/RoleListPage'

// Permission guard component
const PermissionGuard: React.FC<{
  children: React.ReactNode
  requiredPermissions?: string[]
}> = ({ children, requiredPermissions }) => {
  const { hasPermission } = useAuthStore()

  if (requiredPermissions && requiredPermissions.length > 0) {
    const hasAccess = requiredPermissions.some(permission => hasPermission(permission))
    if (!hasAccess) {
      return <div>您没有权限访问此页面</div>
    }
  }

  return <>{children}</>
}

// Auth check component
const RequireAuth: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated } = useAuthStore()

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />
  }

  return <>{children}</>
}

function App() {
  return (
    <Routes>
      {/* Auth routes */}
      <Route element={<AuthLayout />}>
        <Route path="/login" element={<LoginPage />} />
      </Route>

      {/* Main app routes */}
      <Route element={
        <RequireAuth>
          <AppLayout />
        </RequireAuth>
      }>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/assets" element={<AssetListPage />} />
        <Route path="/assets/:id" element={<AssetDetailPage />} />
        <Route path="/assets/new" element={<AssetCreatePage />} />
        <Route path="/stock-in" element={<AssetCheckinPage />} />
        <Route path="/borrow" element={<BorrowRequestListPage />} />
        <Route path="/borrow/new" element={<BorrowRequestCreatePage />} />
        <Route path="/approvals" element={<BorrowApprovalPage />} />
        <Route path="/return" element={<ReturnAcceptancePage />} />
        <Route path="/audit-logs" element={<AuditLogPage />} />
        <Route path="/reports" element={<AssetReportPage />} />
        <Route path="/users" element={
          <PermissionGuard requiredPermissions={['system:config']}>
            <UserListPage />
          </PermissionGuard>
        } />
        <Route path="/roles" element={
          <PermissionGuard requiredPermissions={['system:config']}>
            <RoleListPage />
          </PermissionGuard>
        } />
      </Route>

      {/* Catch all */}
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}

export default App
