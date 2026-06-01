import { useEffect, useState } from 'react'
import { Card, Table, Button, Modal, Form, Input, message, Space } from 'antd'
import { CheckOutlined, CloseOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import StatusTag from '../../components/StatusTag'
import { listPendingApprovals, approveBorrowRequest, rejectBorrowRequest } from '../../api/borrowRequests'
import type { BorrowRequest, BorrowRequestApproval } from '../../types/borrowRequest'
import { formatDate } from '../../utils/format'

const { TextArea } = Input

/**
 * BorrowApprovalPage - Borrow request approval page
 * Implements SCN-010 (DeptManager approval), SCN-011 (AssetAdmin approval)
 */
const BorrowApprovalPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<BorrowRequest[]>([])
  const [approvalModalVisible, setApprovalModalVisible] = useState(false)
  const [selectedRequest, setSelectedRequest] = useState<BorrowRequest | null>(null)
  const [form] = Form.useForm()

  useEffect(() => {
    fetchPendingApprovals()
  }, [])

  const fetchPendingApprovals = async () => {
    try {
      setLoading(true)
      const data = await listPendingApprovals()
      setDataSource(data)
    } catch (error) {
      // TODO: Handle error
    } finally {
      setLoading(false)
    }
  }

  const handleApprove = (record: BorrowRequest) => {
    setSelectedRequest(record)
    form.setFieldsValue({ result: 'APPROVED', comment: '' })
    setApprovalModalVisible(true)
  }

  const handleReject = (record: BorrowRequest) => {
    setSelectedRequest(record)
    form.setFieldsValue({ result: 'REJECTED', comment: '' })
    setApprovalModalVisible(true)
  }

  const handleSubmitApproval = async () => {
    if (!selectedRequest) return

    try {
      const values = await form.validateFields()
      const data: BorrowRequestApproval = {
        requestId: selectedRequest.id,
        result: values.result,
        comment: values.comment,
      }

      if (values.result === 'APPROVED') {
        await approveBorrowRequest(data)
        message.success('审批通过')
      } else {
        await rejectBorrowRequest(data)
        message.success('已驳回')
      }

      setApprovalModalVisible(false)
      fetchPendingApprovals()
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
      render: (status: string) => <StatusTag status={status} />,
    },
    {
      title: '操作',
      key: 'action',
      width: 150,
      render: (_: any, record: BorrowRequest) => (
        <Space>
          <Button
            type="primary"
            size="small"
            icon={<CheckOutlined />}
            onClick={() => handleApprove(record)}
          >
            通过
          </Button>
          <Button
            danger
            size="small"
            icon={<CloseOutlined />}
            onClick={() => handleReject(record)}
          >
            驳回
          </Button>
        </Space>
      ),
    },
  ]

  return (
    <div>
      <PageHeader
        title="审批管理"
        subtitle="审批借用申请"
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
        title="审批"
        open={approvalModalVisible}
        onOk={handleSubmitApproval}
        onCancel={() => setApprovalModalVisible(false)}
      >
        <Form form={form} layout="vertical">
          <Form.Item
            name="result"
            label="审批结果"
            rules={[{ required: true }]}
          >
            <Space>
              <Button
                type={form.getFieldValue('result') === 'APPROVED' ? 'primary' : 'default'}
                onClick={() => form.setFieldValue('result', 'APPROVED')}
              >
                通过
              </Button>
              <Button
                danger
                type={form.getFieldValue('result') === 'REJECTED' ? 'primary' : 'default'}
                onClick={() => form.setFieldValue('result', 'REJECTED')}
              >
                驳回
              </Button>
            </Space>
          </Form.Item>

          <Form.Item
            name="comment"
            label="审批意见"
            rules={[{ required: true, message: '请输入审批意见' }]}
          >
            <TextArea rows={4} placeholder="请输入审批意见" />
          </Form.Item>
        </Form>
      </Modal>
    </div>
  )
}

export default BorrowApprovalPage
