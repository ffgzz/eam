import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import AssetCreatePage from '../pages/assets/AssetCreatePage'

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
  createAsset: vi.fn().mockResolvedValue({
    assetTag: 'ASSET-NEW-001',
    assetType: 'HARDWARE',
    brand: 'Dell',
    model: 'Latitude 5520',
    status: 'RECEIVED',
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

describe('AssetCreatePage', () => {
  it('renders asset create page with title', () => {
    renderWithProviders(<AssetCreatePage />)
    expect(screen.getByText('新增资产')).toBeInTheDocument()
    expect(screen.getByText('新增资产')).toBeInTheDocument()
  })

  it('renders form fields', () => {
    renderWithProviders(<AssetCreatePage />)
    expect(screen.getByText('资产类型')).toBeInTheDocument()
    expect(screen.getByText('品牌')).toBeInTheDocument()
    expect(screen.getByText('型号')).toBeInTheDocument()
    expect(screen.getByText('序列号')).toBeInTheDocument()
  })

  it('renders submit button', () => {
    renderWithProviders(<AssetCreatePage />)
    expect(screen.getByRole('button', { name: /提交/i })).toBeInTheDocument()
  })

  it('renders back button', () => {
    renderWithProviders(<AssetCreatePage />)
    expect(screen.getByRole('button', { name: /返回/i })).toBeInTheDocument()
  })
})
