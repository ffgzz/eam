import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import AssetListPage from '../pages/assets/AssetListPage'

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
  listAssets: vi.fn().mockResolvedValue({
    items: [
      {
        assetTag: 'ASSET-001',
        assetType: 'HARDWARE',
        brand: 'Dell',
        model: 'Latitude 5520',
        serialNumber: 'SN123456',
        status: 'IN_STOCK',
        location: 'Office A',
        responsibleName: '张三',
      },
      {
        assetTag: 'ASSET-002',
        assetType: 'HARDWARE',
        brand: 'Apple',
        model: 'MacBook Pro',
        serialNumber: 'SN654321',
        status: 'BORROWED',
        location: 'Office B',
        responsibleName: '李四',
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

describe('AssetListPage', () => {
  it('renders asset list page with title', () => {
    renderWithProviders(<AssetListPage />)
    expect(screen.getByText('资产台账')).toBeInTheDocument()
    expect(screen.getByText('查看和管理所有资产')).toBeInTheDocument()
  })

  it('renders action buttons', () => {
    renderWithProviders(<AssetListPage />)
    expect(screen.getByRole('button', { name: /导出/i })).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /新增资产/i })).toBeInTheDocument()
  })

  it('renders asset list page elements', async () => {
    renderWithProviders(<AssetListPage />)

    await waitFor(() => {
      expect(screen.getByText('资产台账')).toBeInTheDocument()
    })
  })

  it('renders search and reset buttons', async () => {
    renderWithProviders(<AssetListPage />)

    await waitFor(() => {
      expect(screen.getByRole('button', { name: /搜索/i })).toBeInTheDocument()
      expect(screen.getByRole('button', { name: /重置/i })).toBeInTheDocument()
    })
  })

  it('displays asset data in table after loading', async () => {
    renderWithProviders(<AssetListPage />)

    await waitFor(() => {
      expect(screen.getByText('ASSET-001')).toBeInTheDocument()
      expect(screen.getByText('ASSET-002')).toBeInTheDocument()
    })
  })
})
