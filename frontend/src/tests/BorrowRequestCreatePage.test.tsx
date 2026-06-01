import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import BorrowRequestCreatePage from '../pages/borrow/BorrowRequestCreatePage'

// Mock the auth store
vi.mock('../store/authStore', () => ({
  useAuthStore: () => ({
    user: { id: '1', username: 'employee', displayName: 'Employee User', roles: ['EMPLOYEE'] },
    hasPermission: vi.fn(() => true),
    hasRole: vi.fn(() => true),
    isAuthenticated: true,
  }),
}))

// Mock the borrow requests API
vi.mock('../api/borrowRequests', () => ({
  createBorrowRequest: vi.fn().mockResolvedValue({
    id: 'BR-001',
    applicantId: '1',
    applicantName: 'Employee User',
    assetId: 'ASSET-001',
    assetTag: 'ASSET-001',
    reason: 'Need for project work',
    expectedReturnDate: '2026-06-15',
    status: 'PENDING',
    approvalHistory: [],
    createdAt: '2026-06-01T00:00:00Z',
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

describe('BorrowRequestCreatePage', () => {
  it('renders create borrow request page with title', () => {
    renderWithProviders(<BorrowRequestCreatePage />)
    expect(screen.getByText('新建借用申请')).toBeInTheDocument()
  })

  it('renders form fields', async () => {
    renderWithProviders(<BorrowRequestCreatePage />)

    await waitFor(() => {
      expect(screen.getByText('借用资产')).toBeInTheDocument()
      expect(screen.getByText('借用原因')).toBeInTheDocument()
      expect(screen.getByText('预计归还时间')).toBeInTheDocument()
    })
  })

  it('renders submit button', () => {
    renderWithProviders(<BorrowRequestCreatePage />)
    expect(screen.getByRole('button', { name: /提交申请/i })).toBeInTheDocument()
  })

  it('shows validation error when submitting empty form', async () => {
    const user = userEvent.setup()
    renderWithProviders(<BorrowRequestCreatePage />)

    const submitButton = screen.getByRole('button', { name: /提交申请/i })
    await user.click(submitButton)

    await waitFor(() => {
      expect(screen.getByText('请选择要借用的资产')).toBeInTheDocument()
    })
  })

  it('has back button', () => {
    renderWithProviders(<BorrowRequestCreatePage />)
    expect(screen.getByRole('button', { name: /返回/i })).toBeInTheDocument()
  })
})
