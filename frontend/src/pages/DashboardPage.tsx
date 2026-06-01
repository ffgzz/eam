import { useEffect, useState } from 'react'
import { Card, Row, Col, Statistic, Spin } from 'antd'
import {
  AppstoreOutlined,
  DatabaseOutlined,
  SwapOutlined,
  ToolOutlined,
  WarningOutlined,
} from '@ant-design/icons'
import PageHeader from '../components/PageHeader'
import { getDashboardStats } from '../api/reports'
import type { DashboardStats } from '../api/reports'

/**
 * DashboardPage - Main dashboard with statistics cards
 * Implements SCN-024
 */
const DashboardPage: React.FC = () => {
  const [loading, setLoading] = useState(true)
  const [stats, setStats] = useState<DashboardStats | null>(null)

  useEffect(() => {
    fetchStats()
  }, [])

  const fetchStats = async () => {
    try {
      setLoading(true)
      const data = await getDashboardStats()
      setStats(data)
    } catch (error) {
      // TODO: Handle error - use mock data in blueprint stage
      setStats({
        totalAssets: 0,
        inStockCount: 0,
        borrowedCount: 0,
        underMaintenanceCount: 0,
        overdueBorrowCount: 0,
        statusDistribution: {},
      })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <PageHeader
        title="首页"
        subtitle="资产统计概览"
      />

      <Spin spinning={loading}>
        {/* Statistics Cards */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={24} sm={12} md={6}>
            <Card>
              <Statistic
                title="资产总数"
                value={stats?.totalAssets || 0}
                prefix={<AppstoreOutlined />}
              />
            </Card>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <Card>
              <Statistic
                title="在库数量"
                value={stats?.inStockCount || 0}
                prefix={<DatabaseOutlined />}
              />
            </Card>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <Card>
              <Statistic
                title="借用中数量"
                value={stats?.borrowedCount || 0}
                prefix={<SwapOutlined />}
              />
            </Card>
          </Col>
          <Col xs={24} sm={12} md={6}>
            <Card>
              <Statistic
                title="维修中数量"
                value={stats?.underMaintenanceCount || 0}
                prefix={<ToolOutlined />}
              />
            </Card>
          </Col>
        </Row>

        {/* Overdue Warning Card */}
        <Row gutter={16} style={{ marginBottom: 24 }}>
          <Col xs={24} sm={12} md={6}>
            <Card>
              <Statistic
                title="超期借用数量"
                value={stats?.overdueBorrowCount || 0}
                prefix={<WarningOutlined />}
                valueStyle={{ color: '#ff4d4f' }}
              />
            </Card>
          </Col>
        </Row>

        {/* Status Distribution */}
        <Row gutter={16}>
          <Col span={24}>
            <Card title="资产状态分布">
              <div style={{ height: 300, display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#999' }}>
                图表占位 - 需要实现图表组件
              </div>
            </Card>
          </Col>
        </Row>
      </Spin>
    </div>
  )
}

export default DashboardPage
