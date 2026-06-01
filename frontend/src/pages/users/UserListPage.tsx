import { useEffect, useState } from 'react'
import { Card, Table, Button, Tag } from 'antd'
import { PlusOutlined, EditOutlined } from '@ant-design/icons'
import PageHeader from '../../components/PageHeader'
import { listUsers } from '../../api/users'
import type { User } from '../../types/user'
import { RoleLabels } from '../../types/user'

/**
 * UserListPage - User management page (SystemAdmin only)
 */
const UserListPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [dataSource, setDataSource] = useState<User[]>([])

  useEffect(() => {
    fetchUsers()
  }, [])

  const fetchUsers = async () => {
    try {
      setLoading(true)
      const response = await listUsers()
      setDataSource(response.items)
    } catch (error) {
      // TODO: Handle error
    } finally {
      setLoading(false)
    }
  }

  const columns = [
    {
      title: '用户名',
      dataIndex: 'username',
      key: 'username',
      width: 120,
    },
    {
      title: '姓名',
      dataIndex: 'displayName',
      key: 'displayName',
      width: 120,
    },
    {
      title: '部门',
      dataIndex: 'departmentName',
      key: 'departmentName',
      width: 120,
    },
    {
      title: '角色',
      dataIndex: 'roles',
      key: 'roles',
      render: (roles: string[]) => (
        <>
          {roles.map((role) => (
            <Tag key={role} color="blue">
              {RoleLabels[role as keyof typeof RoleLabels] || role}
            </Tag>
          ))}
        </>
      ),
    },
    {
      title: '状态',
      dataIndex: 'isActive',
      key: 'isActive',
      width: 80,
      render: (isActive: boolean) => (
        <Tag color={isActive ? 'green' : 'red'}>
          {isActive ? '激活' : '禁用'}
        </Tag>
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
        title="用户管理"
        subtitle="管理系统用户"
        actions={
          <Button type="primary" icon={<PlusOutlined />}>
            新建用户
          </Button>
        }
      />

      <Card>
        <Table
          columns={columns}
          dataSource={dataSource}
          loading={loading}
          rowKey="id"
          pagination={{ pageSize: 20 }}
        />
      </Card>
    </div>
  )
}

export default UserListPage
