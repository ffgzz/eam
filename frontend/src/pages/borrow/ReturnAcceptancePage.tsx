import { useEffect, useState } from 'react'
import { Card, Table, Button, Modal, Form, Radio, Input, message, Space } from 'antd'
import PageHeader from '../../components/PageHeader'
import StatusTag from '../../components/StatusTag'
import { listPendingReturns, acceptReturn } from '../../api/borrowRequests'
import type { BorrowRequest, ReturnAcceptance } from '../../types/borrowRequest'
import { formatDate } from '../../utils/format'

const { TextArea } = Input

/**
 * ReturnAcceptancePage - Return acceptance page
 * Implements SCN-014 (Normal), SCN-015 (Damaged), SCN-016 (Missing/Lost)
 */
const ReturnAcceptancePage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<BorrowRequest[]>([])
  const [acceptanceModalVisible, setAcceptanceModalVisible] = useState(false)
  const [selectedRequest, setSelectedRequest] = useState<BorrowRequest | null>(null)
  const [form] = Form.useForm()

  useEffect(() => {
    fetchPendingReturns()
  }, [])

  const fetchPendingReturns = async () => {
    try {
      setLoading(true)
      const data = await listPendingReturns()
      setDataSource(data)
    } catch (error) {
      // TODO: Handle error
    } finally {
      setLoading(false)
    }
  }

  const handleAccept = (record: BorrowRequest) => {
    setSelectedRequest(record)
    form.setFieldsValue({
      result: 'NORMAL',
      comment: '',
      damagedDescription: '',
    })
    setAcceptanceModalVisible(true)
  }

  const handleSubmitAcceptance = async () => {
    if (!selectedRequest) return

    try {
      const values = await form.validateFields()
      const data: ReturnAcceptance = {
        requestId: selectedRequest.id,
        result: values.result,
        comment: values.comment,
        damagedDescription: values.damagedDescription,
      }

      await acceptReturn(data)
      message.success('验收完成')
      setAcceptanceModalVisible(false)
      fetchPendingReturns()
    } catch (error) {
      message.error('操作失败')
    }
  }

  const columns = [
    {
      title: '申请编号',
      dataIndex: 'id',
      key: 'id',
      width: 120,
    },
    {
      title: '借用人',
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
      title: '借用时间',
      dataIndex: 'createdAt',
      key: 'createdAt',
      width: 160,
      render: (date: string) => formatDate(date),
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
      width: 100,
      render: (status: string) => <StatusTag status={status} />,
    },
    {
      title: '操作',
      key: 'action',
      width: 100,
      render: (_: any, record: BorrowRequest) => (
        <Button type="primary" size="small" onClick={() => handleAccept(record)} aria-label="验收">
          验收
        </Button>
      ),
    },
  ]

  return (
    <div>
      <PageHeader
        title="归还验收"
        subtitle="验收归还的资产"
      />

      <Card>
        <Table
          columns={columns}
          dataSource={dataSource}
          loading={loading}
          rowKey="id"
          pagination={false}
        />
      </Card>

      <Modal
        title="归还验收"
        open={acceptanceModalVisible}
        onOk={handleSubmitAcceptance}
        onCancel={() => setAcceptanceModalVisible(false)}
        width={500}
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="result"
            label="验收结果"
            rules={[{ required: true, message: '请选择验收结果' }]}
          >
            <Radio.Group>
              <Space direction="vertical">
                <Radio value="NORMAL">
                  <span style={{ fontWeight: 500 }}>正常</span>
                  <span style={{ color: '#52c41a', marginLeft: 8 }}>✓ 资产完好，正常入库</span>
                </Radio>
                <Radio value="DAMAGED">
                  <span style={{ fontWeight: 500 }}>损坏</span>
                  <span style={{ color: '#faad14', marginLeft: 8 }}>⚠ 进入维修流程</span>
                </Radio>
                <Radio value="MISSING">
                  <span style={{ fontWeight: 500 }}>缺失</span>
                  <span style={{ color: '#ff4d4f', marginLeft: 8 }}>✗ 资产缺失</span>
                </Radio>
                <Radio value="LOST">
                  <span style={{ fontWeight: 500 }}>丢失</span>
                  <span style={{ color: '#ff4d4f', marginLeft: 8 }}>✗ 确认丢失</span>
                </Radio>
              </Space>
            </Radio.Group>
          </Form.Item>

          <Form.Item
            name="damagedDescription"
            label="损坏/缺失说明"
            rules={[{ required: true, message: '请输入说明' }]}
          >
            <TextArea rows={3} placeholder="请详细描述损坏情况或缺失原因" />
          </Form.Item>

          <Form.Item
            name="comment"
            label="备注"
          >
            <TextArea rows={2} placeholder="其他备注信息" />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  )
}

export default ReturnAcceptancePage
