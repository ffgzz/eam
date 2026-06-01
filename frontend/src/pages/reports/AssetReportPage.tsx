import { useEffect, useState } from 'react'
import { Card, Row, Col, Statistic } from 'antd'
import { PieChartOutlined, BarChartOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import { getAssetStatusDistribution, getDepartmentAssetCount } from '../../api/reports'

/**
 * AssetReportPage - Asset statistics and reports
 */
const AssetReportPage: React.FC = () => {
  const [_loading, setLoading] = useState(true)
  const [_statusDistribution, setStatusDistribution] = useState<Record<string, number>>({})
  const [_departmentDistribution, setDepartmentDistribution] = useState<Record<string, number>>({})

  useEffect(() => {
    fetchData()
  }, [])

  const fetchData = async () => {
    try {
      setLoading(true)
      const [statusData, deptData] = await Promise.all([
        getAssetStatusDistribution(),
        getDepartmentAssetCount(),
      ])
      setStatusDistribution(statusData)
      setDepartmentDistribution(deptData)
    } catch (error) {
      // TODO: Handle error
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <PageHeader
        title="报表统计"
        subtitle="资产统计数据概览"
      />

      <Row gutter={16} style={{ marginBottom: 24 }}>
        <Col span={12}>
          <Card title="资产状态分布" extra={<PieChartOutlined />}>
            <div style={{ height: 300, display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#999' }}>
              饼图占位 - 需要实现图表组件
            </div>
          </Card>
        </Col>
        <Col span={12}>
          <Card title="部门资产占比" extra={<BarChartOutlined />}>
            <div style={{ height: 300, display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#999' }}>
              柱状图占位 - 需要实现图表组件
            </div>
          </Card>
        </Col>
      </Row>

      <Row gutter={16}>
        <Col span={8}>
          <Card>
            <Statistic
              title="资产利用率"
              value={0}
              suffix="%"
              valueStyle={{ color: '#3f8600' }}
            />
          </Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="借用超期率"
              value={0}
              suffix="%"
              valueStyle={{ color: '#cf1322' }}
            />
          </Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="维修中资产占比"
              value={0}
              suffix="%"
            />
          </Card>
        </Col>
      </Row>
    </div>
  )
}

export default AssetReportPage
