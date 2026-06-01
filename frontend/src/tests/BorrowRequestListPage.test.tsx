import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import BorrowRequestListPage from '../pages/borrow/BorrowRequestListPage'

// Mock the auth store
vi.mock('../store/authStore', () => ({
  useAuthStore: () => ({
    user: { id: '1', username: 'admin', displayName: 'Admin User', roles: ['ASSET_ADMIN'] },
    hasPermission: vi.fn(() => true),
    hasRole: vi.fn(() => true),
    isAuthenticated: true,
  }),
}))

// Mock the borrow requests API
vi.mock('../api/borrowRequests', () => ({
  listBorrowRequests: vi.fn().mockResolvedValue({
    items: [
      {
        id: 'BR-001',
        applicantName: '张三',
        assetTag: 'ASSET-001',
        reason: '办公使用',
        expectedReturnDate: '2026-06-15',
        status: 'PENDING',
        createdAt: '2026-06-01T10:00:00Z',
      },
      {
        id: 'BR-002',
        applicantName: '李四',
        assetTag: 'ASSET-002',
        reason: '项目需要',
        expectedReturnDate: '2026-06-20',
        status: 'DEPT_MANAGER_APPROVED',
        createdAt: '2026-06-02T10:00:00Z',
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

describe('BorrowRequestListPage', () => {
  it('renders borrow request list page with title', () => {
    renderWithProviders(<BorrowRequestListPage />)
    expect(screen.getByText('借用申请')).toBeInTheDocument()
    expect(screen.getByText('查看和管理借用申请')).toBeInTheDocument()
  })

  it('renders new request button', () => {
    renderWithProviders(<BorrowRequestListPage />)
    expect(screen.getByRole('button', { name: /新建申请/i })).toBeInTheDocument()
  })

  it('renders status filter', () => {
    renderWithProviders(<BorrowRequestListPage />)
    expect(screen.getByText('状态')).toBeInTheDocument()
  })
})
