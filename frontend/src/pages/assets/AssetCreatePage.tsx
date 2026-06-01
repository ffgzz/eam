import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Card, Form, Input, Select, DatePicker, InputNumber, Button, message } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import { createAsset } from '../../api/assets'
import type { AssetCreate } from '../../types/asset'
import { AssetTypeLabels } from '../../types/asset'

const { TextArea } = Input

/**
 * AssetCreatePage - Create new asset
 * Implements SCN-004
 */
const AssetCreatePage: React.FC = () => {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const handleSubmit = async (values: AssetCreate) => {
    try {
      setLoading(true)
      await createAsset(values)
      message.success('资产创建成功')
      navigate('/assets')
    } catch (error) {
      message.error('创建失败')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <PageHeader
        title="新增资产"
        breadcrumbs={[{ name: '资产台账', path: '/assets' }]}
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
            label="资产类型"
            name="assetType"
            rules={[{ required: true, message: '请选择资产类型' }]}
          >
            <Select placeholder="请选择">
              {Object.entries(AssetTypeLabels).map(([value, label]) => (
                <Select.Option key={value} value={value}>{label}</Select.Option>
              ))}
            </Select>
          </Form.Item>

          <Form.Item label="品牌" name="brand">
            <Input placeholder="请输入品牌" />
          </Form.Item>

          <Form.Item label="型号" name="model">
            <Input placeholder="请输入型号" />
          </Form.Item>

          <Form.Item label="序列号" name="serialNumber">
            <Input placeholder="请输入序列号" />
          </Form.Item>

          <Form.Item label="采购日期" name="purchaseDate">
            <DatePicker style={{ width: '100%' }} />
          </Form.Item>

          <Form.Item label="采购金额" name="purchaseAmount">
            <InputNumber
              style={{ width: '100%' }}
              min={0}
              precision={2}
              prefix="¥"
              placeholder="请输入采购金额"
            />
          </Form.Item>

          <Form.Item label="保修到期日" name="warrantyExpiry">
            <DatePicker style={{ width: '100%' }} />
          </Form.Item>

          <Form.Item label="所在地点" name="location">
            <Input placeholder="请输入所在地点" />
          </Form.Item>

          <Form.Item label="描述" name="description">
            <TextArea rows={4} placeholder="请输入资产描述" />
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading} aria-label="提交">
              提交
            </Button>
          </Form.Item>
        </Form>
      </Card>
    </div>
  )
}

export default AssetCreatePage
