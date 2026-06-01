import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import DashboardPage from '../pages/DashboardPage'

// Mock the auth store
vi.mock('../store/authStore', () => ({
  useAuthStore: () => ({
    user: { id: '1', username: 'admin', displayName: 'Admin User', roles: ['ASSET_ADMIN'] },
    hasPermission: vi.fn(() => true),
    hasRole: vi.fn(() => true),
    isAuthenticated: true,
  }),
}))

// Mock the reports API
vi.mock('../api/reports', () => ({
  getDashboardStats: vi.fn().mockResolvedValue({
    totalAssets: 100,
    inStockCount: 50,
    borrowedCount: 30,
    underMaintenanceCount: 5,
    overdueBorrowCount: 3,
    statusDistribution: {
      IN_STOCK: 50,
      BORROWED: 30,
      UNDER_MAINTENANCE: 5,
    },
  }),
}))

const renderWithProviders = (component: React.ReactElement) => {
  return render(
    <BrowserRouter>
      <ConfigProvider locale={zhCN}>
        {component}
      </ConfigProvider>
    </BrowserRouter>
  )
}

describe('DashboardPage', () => {
  it('renders dashboard page with title', () => {
    renderWithProviders(<DashboardPage />)
    expect(screen.getByText('首页')).toBeInTheDocument()
    expect(screen.getByText('资产统计概览')).toBeInTheDocument()
  })

  it('renders all statistic cards', async () => {
    renderWithProviders(<DashboardPage />)

    await waitFor(() => {
      expect(screen.getByText('资产总数')).toBeInTheDocument()
      expect(screen.getByText('在库数量')).toBeInTheDocument()
      expect(screen.getByText('借用中数量')).toBeInTheDocument()
      expect(screen.getByText('维修中数量')).toBeInTheDocument()
      expect(screen.getByText('超期借用数量')).toBeInTheDocument()
    })
  })

  it('displays status distribution chart section', () => {
    renderWithProviders(<DashboardPage />)
    expect(screen.getByText('资产状态分布')).toBeInTheDocument()
  })

  it('shows loading state initially', () => {
    const { container } = renderWithProviders(<DashboardPage />)
    // The loading spinner should be present initially
    const loadingSpinner = container.querySelector('.ant-spin')
    expect(loadingSpinner).toBeInTheDocument()
  })
})
