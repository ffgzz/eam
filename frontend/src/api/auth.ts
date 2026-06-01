import axiosInstance from './axios'
import type { TokenResponse } from '../types/user'

export interface LoginRequest {
  username: string
  password: string
}

export interface LoginResponse {
  access_token: string
  token_type: string
  expires_in: number
  user: {
    id: string
    username: string
    display_name: string
    roles: string[]
  }
}

/**
 * Login with username and password
 * @param credentials - Login credentials
 * @returns Token response with user info
 */
export async function login(credentials: LoginRequest): Promise<TokenResponse> {
  const response = await axiosInstance.post<LoginResponse>('/auth/login', credentials)
  return {
    accessToken: response.data.access_token,
    tokenType: response.data.token_type,
    expiresIn: response.data.expires_in,
    user: {
      id: response.data.user.id,
      username: response.data.user.username,
      displayName: response.data.user.display_name,
      roles: response.data.user.roles as any,
      isActive: true,
      createdAt: new Date().toISOString(),
    },
  }
}

/**
 * Logout current user
 */
export async function logout(): Promise<void> {
  await axiosInstance.post('/auth/logout')
}

/**
 * Get current user info
 */
export async function getCurrentUser(): Promise<TokenResponse['user']> {
  const response = await axiosInstance.get('/auth/me')
  return response.data
}
