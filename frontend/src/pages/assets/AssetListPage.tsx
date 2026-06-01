import { useEffect, useState } from 'react'
import { Button, Space, Tag } from 'antd'
import { PlusOutlined, ExportOutlined, EyeOutlined, EditOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import PageHeader from '../../components/PageHeader'
import StatusTag from '../../components/StatusTag'
import SearchTable from '../../components/SearchTable'
import { listAssets } from '../../api/assets'
import type { Asset, AssetListQuery, AssetType, AssetStatus } from '../../types/asset'
import { AssetTypeLabels, AssetStatusLabels } from '../../types/asset'

/**
 * AssetListPage - Asset list with filtering and pagination
 * Implements SCN-005
 */
const AssetListPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<Asset[]>([])
  const [pagination, setPagination] = useState({ current: 1, pageSize: 20, total: 0 })
  const navigate = useNavigate()

  useEffect(() => {
    fetchAssets()
  }, [pagination.current, pagination.pageSize])

  const fetchAssets = async (query: AssetListQuery = {}) => {
    try {
      setLoading(true)
      const response = await listAssets({
        ...query,
        page: pagination.current,
        pageSize: pagination.pageSize,
      })
      setDataSource(response.items)
      setPagination((prev) => ({ ...prev, total: response.total }))
    } catch (error) {
      // TODO: Handle error
    } finally {
      setLoading(false)
    }
  }

  const handleSearch = (values: Record<string, any>) => {
    setPagination((prev) => ({ ...prev, current: 1 }))
    fetchAssets(values as AssetListQuery)
  }

  const handleReset = () => {
    fetchAssets()
  }

  const handleTableChange = (pag: any) => {
    setPagination((prev) => ({
      ...prev,
      current: pag.current,
      pageSize: pag.pageSize,
    }))
  }

  const columns = [
    {
      title: '资产编号',
      dataIndex: 'assetTag',
      key: 'assetTag',
      fixed: 'left' as const,
      width: 120,
    },
    {
      title: '类型',
      dataIndex: 'assetType',
      key: 'assetType',
      width: 100,
      render: (type: AssetType) => <Tag color="blue">{AssetTypeLabels[type] || type}</Tag>,
    },
    {
      title: '品牌型号',
      key: 'brandModel',
      render: (_: any, record: Asset) => `${record.brand || ''} ${record.model || ''}`.trim() || '-',
    },
    {
      title: '序列号',
      dataIndex: 'serialNumber',
      key: 'serialNumber',
      width: 150,
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 100,
      render: (status: AssetStatus) => <StatusTag status={status} />,
    },
    {
      title: '所在地点',
      dataIndex: 'location',
      key: 'location',
      width: 120,
    },
    {
      title: '责任人',
      dataIndex: 'responsibleName',
      key: 'responsibleName',
      width: 100,
    },
    {
      title: '操作',
      key: 'action',
      width: 150,
      fixed: 'right' as const,
      render: (_: any, record: Asset) => (
        <Space size="small">
          <Button
            type="link"
            size="small"
            icon={<EyeOutlined />}
            onClick={() => navigate(`/assets/${record.assetTag}`)}
          >
            详情
          </Button>
          <Button
            type="link"
            size="small"
            icon={<EditOutlined />}
            onClick={() => navigate(`/assets/${record.assetTag}/edit`)}
          >
            编辑
          </Button>
        </Space>
      ),
    },
  ]

  const filterFields = [
    {
      key: 'assetType',
      label: '资产类型',
      type: 'select' as const,
      options: Object.entries(AssetTypeLabels).map(([value, label]) => ({ value, label })),
    },
    {
      key: 'status',
      label: '资产状态',
      type: 'select' as const,
      options: Object.entries(AssetStatusLabels).map(([value, label]) => ({ value, label })),
    },
    {
      key: 'location',
      label: '所在地点',
      type: 'input' as const,
    },
    {
      key: 'keyword',
      label: '关键词',
      type: 'input' as const,
      placeholder: '资产编号/序列号',
    },
  ]

  return (
    <div>
      <PageHeader
        title="资产台账"
        subtitle="查看和管理所有资产"
        actions={
          <Space>
            <Button icon={<ExportOutlined />}>导出</Button>
            <Button type="primary" icon={<PlusOutlined />} onClick={() => navigate('/assets/new')}>
              新增资产
            </Button>
          </Space>
        }
      />

      <SearchTable
        columns={columns}
        dataSource={dataSource}
        loading={loading}
        pagination={pagination}
        onTableChange={handleTableChange}
        filterFields={filterFields}
        onSearch={handleSearch}
        onReset={handleReset}
      />
    </div>
  )
}

export default AssetListPage
