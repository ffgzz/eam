import { useEffect, useState } from 'react'
import { Button } from 'antd'
import { PlusOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import PageHeader from '../../components/PageHeader'
import SearchTable from '../../components/SearchTable'
import StatusTag from '../../components/StatusTag'
import { listBorrowRequests } from '../../api/borrowRequests'
import type { BorrowRequest, BorrowRequestQuery, BorrowRequestStatus } from '../../types/borrowRequest'
import { BorrowRequestStatusLabels } from '../../types/borrowRequest'
import { formatDate } from '../../utils/format'

/**
 * BorrowRequestListPage - List borrow requests
 */
const BorrowRequestListPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<BorrowRequest[]>([])
  const [pagination, setPagination] = useState({ current: 1, pageSize: 20, total: 0 })
  const navigate = useNavigate()

  useEffect(() => {
    fetchBorrowRequests()
  }, [pagination.current, pagination.pageSize])

  const fetchBorrowRequests = async (query: BorrowRequestQuery = {}) => {
    try {
      setLoading(true)
      const response = await listBorrowRequests({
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
    fetchBorrowRequests(values as BorrowRequestQuery)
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
      title: '申请编号',
      dataIndex: 'id',
      key: 'id',
      width: 120,
    },
    {
      title: '申请人',
      dataIndex: 'applicantName',
      key: 'applicantName',
      width: 100,
    },
    {
      title: '资产编号',
      dataIndex: 'assetTag',
      key: 'assetTag',
      width: 120,
    },
    {
      title: '借用原因',
      dataIndex: 'reason',
      key: 'reason',
      ellipsis: true,
    },
    {
      title: '预计归还日期',
      dataIndex: 'expectedReturnDate',
      key: 'expectedReturnDate',
      width: 120,
      render: (date: string) => formatDate(date),
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 120,
      render: (status: BorrowRequestStatus) => <StatusTag status={status} />,
    },
    {
      title: '申请时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 160,
      render: (date: string) => formatDate(date),
    },
  ]

  const filterFields = [
    {
      key: 'status',
      label: '申请状态',
      type: 'select' as const,
      options: Object.entries(BorrowRequestStatusLabels).map(([value, label]) => ({ value, label })),
    },
  ]

  return (
    <div>
      <PageHeader
        title="借用申请"
        subtitle="查看和管理借用申请"
        actions={
          <Button type="primary" icon={<PlusOutlined />} onClick={() => navigate('/borrow/new')}>
            新建申请
          </Button>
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
      />
    </div>
  )
}

export default BorrowRequestListPage
