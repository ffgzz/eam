import { useEffect, useState } from 'react'
import { Button, Modal, Space } from 'antd'
import { EyeOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import SearchTable from '../../components/SearchTable'
import { listAuditLogs } from '../../api/auditLogs'
import type { AuditLog } from '../../types/auditLog'
import { formatDateTime } from '../../utils/format'

/**
 * AuditLogPage - Audit log query page
 * Implements SCN-023
 */
const AuditLogPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<AuditLog[]>([])
  const [pagination, setPagination] = useState({ current: 1, pageSize: 20, total: 0 })
  const [detailModalVisible, setDetailModalVisible] = useState(false)
  const [selectedLog, setSelectedLog] = useState<AuditLog | null>(null)

  useEffect(() => {
    fetchAuditLogs()
  }, [pagination.current, pagination.pageSize])

  const fetchAuditLogs = async (query: any = {}) => {
    try {
      setLoading(true)
      const response = await listAuditLogs({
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
    fetchAuditLogs(values)
  }

  const handleTableChange = (pag: any) => {
    setPagination((prev) => ({
      ...prev,
      current: pag.current,
      pageSize: pag.pageSize,
    }))
  }

  const handleViewDetail = (record: AuditLog) => {
    setSelectedLog(record)
    setDetailModalVisible(true)
  }

  const columns = [
    {
      title: '操作时间',
      dataIndex: 'timestamp',
      key: 'timestamp',
      width: 180,
      render: (timestamp: string) => formatDateTime(timestamp),
    },
    {
      title: '操作人',
      dataIndex: 'operatorName',
      key: 'operatorName',
      width: 120,
    },
    {
      title: '对象类型',
      dataIndex: 'objectType',
      key: 'objectType',
      width: 100,
    },
    {
      title: '对象ID',
      dataIndex: 'objectId',
      key: 'objectId',
      width: 150,
    },
    {
      title: '动作',
      dataIndex: 'action',
      key: 'action',
      width: 100,
    },
    {
      title: '操作',
      key: 'action',
      width: 80,
      render: (_: any, record: AuditLog) => (
        <Button
          type="link"
          size="small"
          icon={<EyeOutlined />}
          onClick={() => handleViewDetail(record)}
        >
          详情
        </Button>
      ),
    },
  ]

  const filterFields = [
    {
      key: 'operatorId',
      label: '操作人姓名',
      type: 'input' as const,
    },
    {
      key: 'objectType',
      label: '目标类型',
      type: 'input' as const,
    },
    {
      key: 'action',
      label: '操作类型',
      type: 'input' as const,
    },
  ]

  return (
    <div>
      <PageHeader
        title="审计日志"
        subtitle="查看所有关键操作的审计记录"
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

      <Modal
        title="审计日志详情"
        open={detailModalVisible}
        onCancel={() => setDetailModalVisible(false)}
        footer={null}
        width={700}
      >
        {selectedLog && (
          <Space direction="vertical" style={{ width: '100%' }}>
            <div><strong>操作时间：</strong>{formatDateTime(selectedLog.timestamp)}</div>
            <div><strong>操作人：</strong>{selectedLog.operatorName}</div>
            <div><strong>对象类型：</strong>{selectedLog.objectType}</div>
            <div><strong>对象ID：</strong>{selectedLog.objectId}</div>
            <div><strong>动作：</strong>{selectedLog.action}</div>
            {selectedLog.beforeData && (
              <div>
                <strong>变更前数据：</strong>
                <pre style={{ background: '#f5f5f5', padding: 8 }}>
                  {JSON.stringify(selectedLog.beforeData, null, 2)}
                </pre>
              </div>
            )}
            {selectedLog.afterData && (
              <div>
                <strong>变更后数据：</strong>
                <pre style={{ background: '#f5f5f5', padding: 8 }}>
                  {JSON.stringify(selectedLog.afterData, null, 2)}
                </pre>
              </div>
            )}
          </Space>
        )}
      </Modal>
    </div>
  )
}

export default AuditLogPage
