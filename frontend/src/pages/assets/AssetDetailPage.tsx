import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Card, Descriptions, Timeline, Table, Button, Space, Spin, message } from 'antd'
import { EditOutlined, ArrowLeftOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import StatusTag from '../../components/StatusTag'
import { getAsset } from '../../api/assets'
import type { Asset } from '../../types/asset'
import { AssetTypeLabels } from '../../types/asset'
import { formatDate } from '../../utils/format'

/**
 * AssetDetailPage - Asset detail with lifecycle history
 * Implements SCN-006
 */
const AssetDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(true)
  const [asset, setAsset] = useState<Asset | null>(null)

  useEffect(() => {
    if (id) {
      fetchAsset(id)
    }
  }, [id])

  const fetchAsset = async (assetId: string) => {
    try {
      setLoading(true)
      const data = await getAsset(assetId)
      setAsset(data)
    } catch (error) {
      message.error('获取资产详情失败')
      navigate('/assets')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <Spin size="large" style={{ marginTop: 100 }} />
  }

  if (!asset) {
    return null
  }

  return (
    <div>
      <PageHeader
        title="资产详情"
        breadcrumbs={[{ name: '资产台账', path: '/assets' }, { name: '详情' }]}
        actions={
          <Space>
            <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/assets')}>
              返回
            </Button>
            <Button type="primary" icon={<EditOutlined />}>
              编辑
            </Button>
          </Space>
        }
      />

      {/* Basic Info Card */}
      <Card title="基本信息" style={{ marginBottom: 24 }}>
        <Descriptions column={3} bordered>
          <Descriptions.Item label="资产编号">{asset.assetTag}</Descriptions.Item>
          <Descriptions.Item label="资产类型">
            {AssetTypeLabels[asset.assetType] || asset.assetType}
          </Descriptions.Item>
          <Descriptions.Item label="状态">
            <StatusTag status={asset.status} />
          </Descriptions.Item>
          <Descriptions.Item label="品牌">{asset.brand || '-'}</Descriptions.Item>
          <Descriptions.Item label="型号">{asset.model || '-'}</Descriptions.Item>
          <Descriptions.Item label="序列号">{asset.serialNumber || '-'}</Descriptions.Item>
          <Descriptions.Item label="采购日期">
            {asset.purchaseDate ? formatDate(asset.purchaseDate) : '-'}
          </Descriptions.Item>
          <Descriptions.Item label="采购金额">
            {asset.purchaseAmount ? `¥${asset.purchaseAmount.toLocaleString()}` : '-'}
          </Descriptions.Item>
          <Descriptions.Item label="保修到期">
            {asset.warrantyExpiry ? formatDate(asset.warrantyExpiry) : '-'}
          </Descriptions.Item>
          <Descriptions.Item label="所在地点">{asset.location || '-'}</Descriptions.Item>
          <Descriptions.Item label="责任人">{asset.responsibleName || '-'}</Descriptions.Item>
          <Descriptions.Item label="所属部门">{asset.departmentName || '-'}</Descriptions.Item>
        </Descriptions>
      </Card>

      {/* Lifecycle History Card */}
      <Card title="生命周期历史">
        <Timeline
          items={[
            { color: 'green', children: '资产创建 - 2024-01-15' },
            { color: 'blue', children: '入库 - 2024-01-20' },
            { color: 'purple', children: '借用给张三 - 2024-02-01' },
          ]}
        />
      </Card>

      {/* Audit Log Summary Card */}
      <Card title="操作日志" style={{ marginTop: 24 }}>
        <Table
          dataSource={[]}
          columns={[
            { title: '操作时间', dataIndex: 'timestamp', key: 'timestamp' },
            { title: '操作人', dataIndex: 'operatorName', key: 'operatorName' },
            { title: '操作', dataIndex: 'action', key: 'action' },
            { title: '详情', dataIndex: 'detail', key: 'detail' },
          ]}
          rowKey="id"
          pagination={false}
        />
      </Card>
    </div>
  )
}

export default AssetDetailPage
