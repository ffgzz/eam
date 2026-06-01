import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import AssetReportPage from '../pages/reports/AssetReportPage'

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
  getAssetStatusDistribution: vi.fn().mockResolvedValue({
    'IN_STOCK': 50,
    'BORROWED': 20,
    'UNDER_MAINTENANCE': 5,
  }),
  getDepartmentAssetCount: vi.fn().mockResolvedValue({
    'IT部': 30,
    '财务部': 20,
    '市场部': 25,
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

describe('AssetReportPage', () => {
  it('renders asset report page with title', () => {
    renderWithProviders(<AssetReportPage />)
    expect(screen.getByText('报表统计')).toBeInTheDocument()
    expect(screen.getByText('资产统计数据概览')).toBeInTheDocument()
  })

  it('renders status distribution chart', () => {
    renderWithProviders(<AssetReportPage />)
    expect(screen.getByText('资产状态分布')).toBeInTheDocument()
  })

  it('renders department distribution chart', () => {
    renderWithProviders(<AssetReportPage />)
    expect(screen.getByText('部门资产占比')).toBeInTheDocument()
  })

  it('renders statistics cards', () => {
    renderWithProviders(<AssetReportPage />)
    expect(screen.getByText('资产利用率')).toBeInTheDocument()
    expect(screen.getByText('借用超期率')).toBeInTheDocument()
    expect(screen.getByText('维修中资产占比')).toBeInTheDocument()
  })
})
