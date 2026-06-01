import { ReactNode } from 'react'
import { Typography, Breadcrumb } from 'antd'
import { HomeOutlined } from '@ant-design/icons'
import styles from './PageHeader.module.css'

const { Title } = Typography

interface PageHeaderProps {
  title: string
  subtitle?: string
  breadcrumbs?: Array<{ name: string; path?: string }>
  actions?: ReactNode
}

/**
 * PageHeader - Common page header component with title, breadcrumbs and actions
 */
const PageHeader: React.FC<PageHeaderProps> = ({
  title,
  subtitle,
  breadcrumbs = [],
  actions,
}) => {
  return (
    <div className={styles.container}>
      <div className={styles.breadcrumb}>
        <Breadcrumb
          items={[
            { title: <HomeOutlined /> },
            ...breadcrumbs.map((item) => ({
              title: item.path ? <a href={item.path}>{item.name}</a> : item.name,
            })),
          ]}
        />
      </div>
      <div className={styles.titleRow}>
        <div>
          <Title level={3} className={styles.title}>
            {title}
          </Title>
          {subtitle && (
            <p className={styles.subtitle}>{subtitle}</p>
          )}
        </div>
        {actions && <div className={styles.actions}>{actions}</div>}
      </div>
    </div>
  )
}

export default PageHeader
