import { useState } from 'react'
import { Card, Form, Select, Input, DatePicker, Button, message } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import dayjs from 'dayjs'
import PageHeader from '../../components/PageHeader'
import { createBorrowRequest } from '../../api/borrowRequests'
import type { BorrowRequestCreate } from '../../types/borrowRequest'

const { TextArea } = Input

/**
 * BorrowRequestCreatePage - Create new borrow request
 * Implements SCN-009
 */
const BorrowRequestCreatePage: React.FC = () => {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const handleSubmit = async (values: BorrowRequestCreate & { expectedReturnDate: dayjs.Dayjs }) => {
    try {
      setLoading(true)
      await createBorrowRequest({
        ...values,
        expectedReturnDate: values.expectedReturnDate.format('YYYY-MM-DD'),
      })
      message.success('申请提交成功，等待审批')
      navigate('/borrow')
    } catch (error) {
      message.error('提交失败')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <PageHeader
        title="新建借用申请"
        breadcrumbs={[{ name: '借用申请', path: '/borrow' }, { name: '新建申请' }]}
        actions={
          <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/borrow')}>
            返回
          </Button>
        }
      />

      <Card>
        <Form
          form={form}
          layout="vertical"
          onFinish={handleSubmit}
        >
          <Form.Item
            label="借用资产"
            name="assetId"
            rules={[{ required: true, message: '请选择要借用的资产' }]}
          >
            <Select placeholder="请选择资产">
              {/* TODO: Load available assets from API */}
              <Select.Option value="ASSET-001">ASSET-001 - Dell Latitude 5520</Select.Option>
            </Select>
          </Form.Item>

          <Form.Item
            label="借用原因"
            name="reason"
            rules={[{ required: true, message: '请输入借用原因' }]}
          >
            <TextArea rows={4} placeholder="请详细描述借用原因" />
          </Form.Item>

          <Form.Item
            label="预计归还时间"
            name="expectedReturnDate"
            rules={[{ required: true, message: '请选择预计归还时间' }]}
          >
            <DatePicker
              style={{ width: '100%' }}
              disabledDate={(current) => current && current < dayjs().endOf('day')}
            />
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading}>
              提交申请
            </Button>
          </Form.Item>
        </Form>
      </Card>
    </div>
  )
}

export default BorrowRequestCreatePage
