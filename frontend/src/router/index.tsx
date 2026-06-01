import { createBrowserRouter } from 'react-router-dom'
import App from '../App'

export const router = createBrowserRouter([
  {
    path: '/',
    element: <App />,
    children: [
      {
        path: '/',
        element: <div>Dashboard</div>,
      },
      {
        path: '/login',
        element: <div>Login</div>,
      },
    ],
  },
])
