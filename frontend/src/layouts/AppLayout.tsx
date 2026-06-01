import { useState } from 'react'
import { Outlet, useNavigate, useLocation } from 'react-router-dom'
import { Layout, Menu, Avatar, Dropdown, Button, Badge } from 'antd'
import type { MenuProps } from 'antd'
import {
  DashboardOutlined,
  AppstoreOutlined,
  DownloadOutlined,
  SwapOutlined,
  AuditOutlined,
  BarChartOutlined,
  UserOutlined,
  SafetyOutlined,
  LogoutOutlined,
  MenuFoldOutlined,
  MenuUnfoldOutlined,
} from '@ant-design/icons'
import { useAuthStore } from '../store/authStore'
import styles from './AppLayout.module.css'

const { Header, Sider, Content } = Layout

type MenuItem = Required<MenuProps>['items'][number]

/**
 * AppLayout - Main application layout with sidebar navigation
 * Implements dynamic menu based on user permissions
 */
const AppLayout: React.FC = () => {
  const [collapsed, setCollapsed] = useState(false)
  const navigate = useNavigate()
  const location = useLocation()
  const { user, logout, hasPermission } = useAuthStore()

  // Menu items based on user permissions
  const getMenuItems = (): MenuItem[] => {
    const items: MenuItem[] = [
      {
        key: '/',
        icon: <DashboardOutlined />,
        label: '首页',
      },
      {
        key: '/assets',
        icon: <AppstoreOutlined />,
        label: '资产台账',
      },
    ]

    // Add stock-in for AssetAdmin
    if (hasPermission('asset:stock-in')) {
      items.push({
        key: '/stock-in',
        icon: <DownloadOutlined />,
        label: '入库管理',
      })
    }

    // Add borrow requests for all authenticated users
    items.push({
      key: '/borrow',
      icon: <SwapOutlined />,
      label: '借用申请',
    })

    // Add approvals for DeptManager and AssetAdmin
    if (hasPermission('borrow:approve')) {
      items.push({
        key: '/approvals',
        icon: <AuditOutlined />,
        label: '审批管理',
      })
    }

    // Add return acceptance for AssetAdmin
    if (hasPermission('return:accept')) {
      items.push({
        key: '/return',
        icon: <SwapOutlined />,
        label: '归还验收',
      })
    }

    // Add audit logs for Auditor and SystemAdmin
    if (hasPermission('audit:view')) {
      items.push({
        key: '/audit-logs',
        icon: <AuditOutlined />,
        label: '审计日志',
      })
    }

    // Add reports
    items.push({
      key: '/reports',
      icon: <BarChartOutlined />,
      label: '报表统计',
    })

    // Add system management for SystemAdmin
    if (hasPermission('system:config')) {
      items.push({
        key: 'system',
        icon: <UserOutlined />,
        label: '系统管理',
        children: [
          {
            key: '/users',
            icon: <UserOutlined />,
            label: '用户管理',
          },
          {
            key: '/roles',
            icon: <SafetyOutlined />,
            label: '角色管理',
          },
        ],
      })
    }

    return items
  }

  const handleMenuClick = (e: { key: string }) => {
    if (e.key.startsWith('/')) {
      navigate(e.key)
    }
  }

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  const userMenuItems = [
    {
      key: 'logout',
      icon: <LogoutOutlined />,
      label: '退出登录',
      onClick: handleLogout,
    },
  ]

  return (
    <Layout className={styles.layout}>
      <Sider
        trigger={null}
        collapsible
        collapsed={collapsed}
        className={styles.sider}
      >
        <div className={styles.logo}>
          {collapsed ? 'EAMS' : '企业资产管理系统'}
        </div>
        <Menu
          theme="dark"
          mode="inline"
          selectedKeys={[location.pathname]}
          items={getMenuItems()}
          onClick={handleMenuClick}
        />
      </Sider>

      <Layout>
        <Header className={styles.header}>
          <Button
            type="text"
            icon={collapsed ? <MenuUnfoldOutlined /> : <MenuFoldOutlined />}
            onClick={() => setCollapsed(!collapsed)}
            className={styles.collapseBtn}
          />

          <div className={styles.headerRight}>
            <Badge count={0} size="small">
              <span className={styles.notificationIcon}>通知</span>
            </Badge>

            <Dropdown menu={{ items: userMenuItems }} placement="bottomRight">
              <Avatar icon={<UserOutlined />} className={styles.avatar}>
                {user?.displayName?.[0] || 'U'}
              </Avatar>
            </Dropdown>

            <span className={styles.userName}>
              {user?.displayName || '用户'} ({user?.roles?.[0] || '未知角色'})
            </span>
          </div>
        </Header>

        <Content className={styles.content}>
          <div className={styles.contentInner}>
            <Outlet />
          </div>
        </Content>
      </Layout>
    </Layout>
  )
}

export default AppLayout
