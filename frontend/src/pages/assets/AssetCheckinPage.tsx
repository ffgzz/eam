import { useState } from 'react'
import { Card, Form, Input, Button, Radio, message } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import PageHeader from '../../components/PageHeader'

const { TextArea } = Input

/**
 * AssetCheckinPage - Stock in (入库) asset after acceptance
 * Implements SCN-007, SCN-008
 */
const AssetCheckinPage: React.FC = () => {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const handleSubmit = async (_values: any) => {
    try {
      setLoading(true)
      // TODO: Implement stock-in API call
      message.success('入库成功')
      navigate('/assets')
    } catch (error) {
      message.error('入库失败')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <PageHeader
        title="资产入库"
        breadcrumbs={[{ name: '资产台账', path: '/assets' }, { name: '入库管理' }]}
        actions={
          <Button icon={<ArrowLeftOutlined />} onClick={() => navigate('/assets')}>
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
            label="资产编号"
            name="assetTag"
            rules={[{ required: true, message: '请输入资产编号' }]}
          >
            <Input placeholder="请输入资产编号" />
          </Form.Item>

          <Form.Item
            label="验收结果"
            name="acceptanceResult"
            rules={[{ required: true, message: '请选择验收结果' }]}
          >
            <Radio.Group>
              <Radio value="pass">通过</Radio>
              <Radio value="fail">不通过</Radio>
            </Radio.Group>
          </Form.Item>

          <Form.Item label="供应商" name="supplier">
            <Input placeholder="请输入供应商" />
          </Form.Item>

          <Form.Item label="验收说明" name="comment">
            <TextArea rows={4} placeholder="请输入验收说明" />
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading}>
              提交入库
            </Button>
          </Form.Item>
        </Form>
      </Card>
    </div>
  )
}

export default AssetCheckinPage
