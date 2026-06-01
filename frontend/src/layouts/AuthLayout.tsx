import { Outlet } from 'react-router-dom'
import { Row, Col, Card } from 'antd'
import styles from './AuthLayout.module.css'

/**
 * AuthLayout - Authentication pages layout
 * Used for login page
 */
const AuthLayout: React.FC = () => {
  return (
    <div className={styles.container}>
      <Row justify="center" align="middle" className={styles.row}>
        <Col xs={22} sm={16} md={12} lg={8}>
          <Card className={styles.card}>
            <div className={styles.logo}>
              <h1>EAMS</h1>
              <p>企业资产管理系统</p>
            </div>
            <Outlet />
          </Card>
        </Col>
      </Row>
    </div>
  )
}

export default AuthLayout
