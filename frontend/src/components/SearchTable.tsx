import { useState } from 'react'
import { Table, Input, Select, DatePicker, Button, Space, Row, Col } from 'antd'
import { SearchOutlined, ReloadOutlined } from '@ant-design/icons'
import styles from './SearchTable.module.css'

const { RangePicker } = DatePicker

interface FilterField {
  key: string
  label: string
  type: 'input' | 'select' | 'dateRange' | 'multiSelect'
  placeholder?: string
  options?: Array<{ label: string; value: string }>
}

interface SearchTableProps {
  columns: any[]
  dataSource: any[]
  loading?: boolean
  pagination?: any
  onTableChange?: (pagination: any, filters: any, sorter: any) => void
  filterFields?: FilterField[]
  onSearch?: (values: Record<string, any>) => void
  onReset?: () => void
}

/**
 * SearchTable - Table with built-in search/filter functionality
 * Provides standard pattern for list pages with search and table
 */
const SearchTable: React.FC<SearchTableProps> = ({
  columns,
  dataSource,
  loading = false,
  pagination = { current: 1, pageSize: 20, total: 0 },
  onTableChange,
  filterFields = [],
  onSearch,
  onReset,
}) => {
  const [filters, setFilters] = useState<Record<string, any>>({})

  const handleSearch = () => {
    onSearch?.(filters)
  }

  const handleReset = () => {
    setFilters({})
    onReset?.()
  }

  const handleFilterChange = (key: string, value: any) => {
    setFilters((prev) => ({
      ...prev,
      [key]: value,
    }))
  }

  const renderFilterField = (field: FilterField) => {
    switch (field.type) {
      case 'input':
        return (
          <Input
            placeholder={field.placeholder || field.label}
            value={filters[field.key]}
            onChange={(e) => handleFilterChange(field.key, e.target.value)}
            allowClear
          />
        )
      case 'select':
        return (
          <Select
            placeholder={field.placeholder || field.label}
            value={filters[field.key]}
            onChange={(value) => handleFilterChange(field.key, value)}
            options={field.options}
            allowClear
            style={{ width: '100%' }}
          />
        )
      case 'dateRange':
        return (
          <RangePicker
            value={filters[field.key]}
            onChange={(dates) => handleFilterChange(field.key, dates)}
            style={{ width: '100%' }}
          />
        )
      default:
        return null
    }
  }

  return (
    <div className={styles.container}>
      {/* Search filters */}
      {filterFields.length > 0 && (
        <div className={styles.filters}>
          <Row gutter={16}>
            {filterFields.map((field) => (
              <Col key={field.key} span={6}>
                <div className={styles.filterItem}>
                  <label>{field.label}</label>
                  {renderFilterField(field)}
                </div>
              </Col>
            ))}
          </Row>
          <div className={styles.filterActions}>
            <Space>
              <Button
                type="primary"
                icon={<SearchOutlined />}
                onClick={handleSearch}
              >
                搜索
              </Button>
              <Button icon={<ReloadOutlined />} onClick={handleReset}>
                重置
              </Button>
            </Space>
          </div>
        </div>
      )}

      {/* Table */}
      <Table
        columns={columns}
        dataSource={dataSource}
        loading={loading}
        pagination={pagination}
        onChange={onTableChange}
        rowKey="id"
      />
    </div>
  )
}

export default SearchTable
