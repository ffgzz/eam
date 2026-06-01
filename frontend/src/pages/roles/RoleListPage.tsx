import { useEffect, useState } from 'react'
import { Card, Table, Button, Tag } from 'antd'
import { PlusOutlined, EditOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import { listRoles } from '../../api/roles'
import type { Role } from '../../types/role'

/**
 * RoleListPage - Role management page (SystemAdmin only)
 */
const RoleListPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<Role[]>([])

  useEffect(() => {
    fetchRoles()
  }, [])

  const fetchRoles = async () => {
    try {
      setLoading(true)
      const data = await listRoles()
      setDataSource(data)
    } catch (error) {
      // TODO: Handle error
    } finally {
      setLoading(false)
    }
  }

  const columns = [
    {
      title: '角色编码',
      dataIndex: 'code',
      key: 'code',
      width: 150,
    },
    {
      title: '角色名称',
      dataIndex: 'name',
      key: 'name',
      width: 120,
    },
    {
      title: '描述',
      dataIndex: 'description',
      key: 'description',
    },
    {
      title: '权限',
      dataIndex: 'permissions',
      key: 'permissions',
      render: (permissions: string[]) => (
        <>
          {permissions.slice(0, 3).map((perm) => (
            <Tag key={perm} color="geekblue">
              {perm}
            </Tag>
          ))}
          {permissions.length > 3 && (
            <Tag>+{permissions.length - 3}</Tag>
          )}
        </>
      ),
    },
    {
      title: '操作',
      key: 'action',
      width: 100,
      render: () => (
        <Button type="link" size="small" icon={<EditOutlined />}>
          编辑
        </Button>
      ),
    },
  ]

  return (
    <div>
      <PageHeader
        title="角色管理"
        subtitle="管理角色和权限"
        actions={
          <Button type="primary" icon={<PlusOutlined />}>
            新建角色
          </Button>
        }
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
    </div>
  )
}

export default RoleListPage
