import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import AssetCheckinPage from '../pages/assets/AssetCheckinPage'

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
  stockInAsset: vi.fn().mockResolvedValue({
    assetTag: 'ASSET-001',
    status: 'IN_STOCK',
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

describe('AssetCheckinPage', () => {
  it('renders asset checkin page with title', () => {
    renderWithProviders(<AssetCheckinPage />)
    expect(screen.getByText('资产入库')).toBeInTheDocument()
  })

  it('renders asset tag input field', () => {
    renderWithProviders(<AssetCheckinPage />)
    expect(screen.getByText('资产编号')).toBeInTheDocument()
  })

  it('renders acceptance result radio buttons', () => {
    renderWithProviders(<AssetCheckinPage />)
    expect(screen.getByText('验收结果')).toBeInTheDocument()
    expect(screen.getByText('通过')).toBeInTheDocument()
    expect(screen.getByText('不通过')).toBeInTheDocument()
  })

  it('renders submit button', () => {
    renderWithProviders(<AssetCheckinPage />)
    expect(screen.getByRole('button', { name: /提交入库/i })).toBeInTheDocument()
  })
})
