import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import BorrowApprovalPage from '../pages/borrow/BorrowApprovalPage'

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
  listPendingApprovals: vi.fn().mockResolvedValue([
    {
      id: 'BR-001',
      applicantName: '张三',
      assetTag: 'ASSET-001',
      reason: '办公使用',
      expectedReturnDate: '2026-06-15',
      status: 'PENDING',
    },
  ]),
  approveBorrowRequest: vi.fn().mockResolvedValue({}),
  rejectBorrowRequest: vi.fn().mockResolvedValue({}),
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

describe('BorrowApprovalPage', () => {
  it('renders approval page with title', () => {
    renderWithProviders(<BorrowApprovalPage />)
    expect(screen.getByText('审批管理')).toBeInTheDocument()
    expect(screen.getByText('审批借用申请')).toBeInTheDocument()
  })

  it('renders approve and reject buttons', async () => {
    renderWithProviders(<BorrowApprovalPage />)

    await waitFor(() => {
      expect(screen.getByRole('button', { name: /通过/i })).toBeInTheDocument()
      expect(screen.getByRole('button', { name: /驳回/i })).toBeInTheDocument()
    })
  })
})
