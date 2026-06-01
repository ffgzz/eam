import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import ReturnAcceptancePage from '../pages/borrow/ReturnAcceptancePage'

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
  listPendingReturns: vi.fn().mockResolvedValue([
    {
      id: 'BR-001',
      applicantName: '张三',
      assetTag: 'ASSET-001',
      createdAt: '2026-05-01T10:00:00Z',
      expectedReturnDate: '2026-06-15',
      status: 'BORROWED',
    },
  ]),
  acceptReturn: vi.fn().mockResolvedValue({}),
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

describe('ReturnAcceptancePage', () => {
  it('renders return acceptance page with title', () => {
    renderWithProviders(<ReturnAcceptancePage />)
    expect(screen.getByText('归还验收')).toBeInTheDocument()
    expect(screen.getByText('验收归还的资产')).toBeInTheDocument()
  })

  it('renders acceptance button', async () => {
    renderWithProviders(<ReturnAcceptancePage />)

    await waitFor(() => {
      expect(screen.getByRole('button', { name: /验收/i })).toBeInTheDocument()
    })
  })
})
