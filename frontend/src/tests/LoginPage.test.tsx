import { describe, it, expect, vi } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { BrowserRouter } from 'react-router-dom'
import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import LoginPage from '../pages/LoginPage'

// Mock the auth store
vi.mock('../store/authStore', () => ({
  useAuthStore: () => ({
    setAuth: vi.fn(),
    logout: vi.fn(),
    hasPermission: vi.fn(() => true),
    hasRole: vi.fn(() => true),
    isAuthenticated: false,
  }),
}))

// Mock the auth API
vi.mock('../api/auth', () => ({
  login: vi.fn(),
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

describe('LoginPage', () => {
  it('renders login form with username and password fields', () => {
    renderWithProviders(<LoginPage />)

    expect(screen.getByPlaceholderText('用户名')).toBeInTheDocument()
    expect(screen.getByPlaceholderText('密码')).toBeInTheDocument()
    expect(screen.getByRole('button', { name: /登 录/i })).toBeInTheDocument()
  })

  it('shows validation error when submitting empty form', async () => {
    const user = userEvent.setup()
    renderWithProviders(<LoginPage />)

    const submitButton = screen.getByRole('button', { name: /登 录/i })
    await user.click(submitButton)

    await waitFor(() => {
      expect(screen.getByText('请输入用户名')).toBeInTheDocument()
    })
  })

  it('calls login API when submitting valid credentials', async () => {
    const { login } = await import('../api/auth')
    ;(login as ReturnType<typeof vi.fn>).mockResolvedValueOnce({
      accessToken: 'test-token',
      user: { id: '1', username: 'test', displayName: 'Test User', roles: ['EMPLOYEE'] },
    })

    const user = userEvent.setup()
    renderWithProviders(<LoginPage />)

    const usernameInput = screen.getByPlaceholderText('用户名')
    const passwordInput = screen.getByPlaceholderText('密码')
    const submitButton = screen.getByRole('button', { name: /登 录/i })

    await user.type(usernameInput, 'testuser')
    await user.type(passwordInput, 'password123')
    await user.click(submitButton)

    await waitFor(() => {
      expect(login).toHaveBeenCalledWith({
        username: 'testuser',
        password: 'password123',
      })
    })
  })
})
