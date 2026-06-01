import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import AssetDetailPage from '../pages/assets/AssetDetailPage'

// Mock the auth store
vi.mock('../store/authStore', () => ({
  useAuthStore: () => ({
    user: { id: '1', username: 'admin', displayName: 'Admin User', roles: ['ASSET_ADMIN'] },
    hasPermission: vi.fn(() => true),
    hasRole: vi.fn(() => true),
    isAuthenticated: true,
  }),
}))

// Mock the assets API
vi.mock('../api/assets', () => ({
  getAsset: vi.fn().mockResolvedValue({
    assetTag: 'ASSET-001',
    assetType: 'HARDWARE',
    brand: 'Dell',
    model: 'Latitude 5520',
    serialNumber: 'SN123456',
    status: 'IN_STOCK',
    location: 'Office A',
    responsibleName: '张三',
    departmentName: 'IT部',
    purchaseDate: '2024-01-15',
    purchaseAmount: 5000,
    warrantyExpiry: '2026-01-15',
  }),
}))

// Mock react-router-dom
vi.mock('react-router-dom', async () => {
  const actual = await vi.importActual('react-router-dom')
  return {
    ...actual,
    useNavigate: () => vi.fn(),
    useParams: () => ({ id: '1' }),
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

describe('AssetDetailPage', () => {
  it('renders asset detail page with title', async () => {
    renderWithProviders(<AssetDetailPage />)
    await waitFor(() => {
      expect(screen.getByText('资产详情')).toBeInTheDocument()
    })
  })

  it('renders basic asset information', async () => {
    renderWithProviders(<AssetDetailPage />)

    await waitFor(() => {
      expect(screen.getByText('ASSET-001')).toBeInTheDocument()
      expect(screen.getByText('硬件资产')).toBeInTheDocument()
      expect(screen.getByText('Dell')).toBeInTheDocument()
      expect(screen.getByText('Latitude 5520')).toBeInTheDocument()
    })
  })

  it('renders lifecycle history section', async () => {
    renderWithProviders(<AssetDetailPage />)

    await waitFor(() => {
      expect(screen.getByText('生命周期历史')).toBeInTheDocument()
    })
  })

  it('renders audit log section', async () => {
    renderWithProviders(<AssetDetailPage />)

    await waitFor(() => {
      expect(screen.getByText('操作日志')).toBeInTheDocument()
    })
  })

  it('renders back and edit buttons', async () => {
    renderWithProviders(<AssetDetailPage />)

    await waitFor(() => {
      expect(screen.getByRole('button', { name: /返回/i })).toBeInTheDocument()
      expect(screen.getByRole('button', { name: /编辑/i })).toBeInTheDocument()
    })
  })
})
