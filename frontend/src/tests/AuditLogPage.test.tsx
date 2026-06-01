import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import AuditLogPage from '../pages/audit/AuditLogPage'

// Mock the auth store
vi.mock('../store/authStore', () => ({
  useAuthStore: () => ({
    user: { id: '1', username: 'admin', displayName: 'Admin User', roles: ['ASSET_ADMIN'] },
    hasPermission: vi.fn(() => true),
    hasRole: vi.fn(() => true),
    isAuthenticated: true,
  }),
}))

// Mock the audit logs API
vi.mock('../api/auditLogs', () => ({
  listAuditLogs: vi.fn().mockResolvedValue({
    items: [
      {
        id: 'LOG-001',
        timestamp: '2026-06-01T10:00:00Z',
        operatorName: '张三',
        objectType: 'Asset',
        objectId: 'ASSET-001',
        action: 'CREATE',
      },
      {
        id: 'LOG-002',
        timestamp: '2026-06-01T11:00:00Z',
        operatorName: '李四',
        objectType: 'BorrowRequest',
        objectId: 'BR-001',
        action: 'APPROVE',
      },
    ],
    total: 2,
    page: 1,
    pageSize: 20,
    totalPages: 1,
  }),
}))

// Mock react-router-dom
vi.mock('react-router-dom', async () => {
  const actual = await vi.importActual('react-router-dom')
  return {
    ...actual,
    useNavigate: () => vi.fn(),
  }
})

const renderWithProviders = (component: React.ReactElement) => {
  return render(
    <BrowserRouter>
      <ConfigProvider locale={zhCN}>
        {component}
      </ConfigProvider>
    </BrowserRouter>
  )
}

describe('AuditLogPage', () => {
  it('renders audit log page with title', () => {
    renderWithProviders(<AuditLogPage />)
    expect(screen.getByText('审计日志')).toBeInTheDocument()
    expect(screen.getByText('查看所有关键操作的审计记录')).toBeInTheDocument()
  })

  it('renders filter fields', () => {
    renderWithProviders(<AuditLogPage />)
    expect(screen.getByText('操作人')).toBeInTheDocument()
    expect(screen.getByText('对象类型')).toBeInTheDocument()
    expect(screen.getByText('动作')).toBeInTheDocument()
  })
})
