# Blueprint Contract: 企业级资产管理系统 (EAMS)

**Status**: Draft
**Plan Ref**: `specs/eams-full-demo/spec.ir.yaml`

> **结构化 IR 同步要求**：本 Markdown 生成后必须同步生成 `specs/eams-full-demo/blueprint.ir.yaml`，并确保文件、接口、DTO、测试骨架的稳定 ID 与 IR 一致。

## 1. Structure Manifest (文件清单)

> **追踪**: 记录基于 Plan 结构生成的物理文件。
> 每个文件必须使用稳定 ID，例如 `FILE-001`，并同步到 `blueprint.ir.yaml` 的 `files[].id`。

### Backend Files (后端文件)

| Category | File Path | ID | Responsibility |
| :-------- | :------------------------------ | :--- | :------------------------------ |
| Config | `backend/requirements.txt` | FILE-001 | Python 依赖定义 |
| Entry | `backend/app/main.py` | FILE-002 | FastAPI 应用入口 |
| Entities | `backend/app/domain/entities/__init__.py` | FILE-003 | 实体包导出 |
| Entities | `backend/app/domain/entities/user.py` | FILE-004 | User 实体定义 (ENT-001) |
| Entities | `backend/app/domain/entities/asset.py` | FILE-005 | Asset 实体定义 (ENT-003) |
| Entities | `backend/app/domain/entities/borrow_request.py` | FILE-006 | BorrowRequest 实体 (ENT-004) |
| Entities | `backend/app/domain/entities/approval_record.py` | FILE-007 | ApprovalRecord 实体 (ENT-005) |
| Entities | `backend/app/domain/entities/audit_log.py` | FILE-008 | AuditLog 实体 (ENT-009) |
| Entities | `backend/app/domain/entities/department.py` | FILE-009 | Department 实体 (ENT-002) |
| Entities | `backend/app/domain/entities/enums.py` | FILE-010 | 枚举定义 (状态、类型) |
| State Machine | `backend/app/domain/state_machine.py` | FILE-011 | 资产状态机 (TRANS-001~015) |
| Common | `backend/app/common/errors.py` | FILE-012 | 错误码定义 |
| Common | `backend/app/common/security.py` | FILE-013 | JWT 和密码工具 |
| Database | `backend/app/infrastructure/database/base.py` | FILE-014 | SQLAlchemy Base |
| Database | `backend/app/infrastructure/database/session.py` | FILE-015 | 数据库会话管理 |
| Repository | `backend/app/infrastructure/repositories/base.py` | FILE-016 | Repository 基类 |
| API | `backend/app/api/deps.py` | FILE-017 | FastAPI 依赖注入 |
| API | `backend/app/api/v1/router.py` | FILE-018 | API v1 路由聚合 |
| API Endpoints | `backend/app/api/v1/endpoints/auth.py` | FILE-019 | 认证端点 (UC-001) |
| API Endpoints | `backend/app/api/v1/endpoints/users.py` | FILE-020 | 用户管理端点 |
| API Endpoints | `backend/app/api/v1/endpoints/departments.py` | FILE-021 | 部门管理端点 |
| API Endpoints | `backend/app/api/v1/endpoints/assets.py` | FILE-022 | 资产端点 (UC-002, UC-003) |
| API Endpoints | `backend/app/api/v1/endpoints/borrow_requests.py` | FILE-023 | 借用申请端点 (UC-004) |
| API Endpoints | `backend/app/api/v1/endpoints/approvals.py` | FILE-024 | 审批端点 (UC-004) |
| API Endpoints | `backend/app/api/v1/endpoints/returns.py` | FILE-025 | 归还验收端点 (UC-005) |
| API Endpoints | `backend/app/api/v1/endpoints/audit_logs.py` | FILE-026 | 审计日志端点 (UC-009) |
| API Endpoints | `backend/app/api/v1/endpoints/reports.py` | FILE-027 | 报表端点 (UC-010) |
| Services | `backend/app/application/services/asset_service.py` | FILE-028 | 资产服务层 |
| Services | `backend/app/application/services/borrow_request_service.py` | FILE-029 | 借用请求服务层 |
| Services | `backend/app/application/services/audit_service.py` | FILE-030 | 审计服务层 |
| Tests | `backend/tests/conftest.py` | FILE-031 | pytest 配置和 fixtures |
| Tests | `backend/tests/unit/test_state_machine.py` | FILE-032 | 状态机单元测试 |
| Tests | `backend/tests/integration/test_auth.py` | FILE-033 | 认证集成测试 |
| Tests | `backend/tests/integration/test_assets.py` | FILE-034 | 资产集成测试 |
| Tests | `backend/tests/integration/test_borrow_requests.py` | FILE-035 | 借用申请集成测试 |
| Tests | `backend/tests/integration/test_returns.py` | FILE-036 | 归还验收集成测试 |
| Tests | `backend/tests/integration/test_audit_logs.py` | FILE-037 | 审计日志集成测试 |
| Alembic | `backend/alembic/env.py` | FILE-038 | Alembic 迁移配置 |

### Frontend Files (前端文件)

| Category | File Path | ID | Responsibility |
| :-------- | :------------------------------ | :--- | :------------------------------ |
| Config | `frontend/package.json` | FILE-101 | NPM 依赖定义 |
| Config | `frontend/index.html` | FILE-102 | HTML 入口 |
| Config | `frontend/vite.config.ts` | FILE-103 | Vite 配置 |
| Config | `frontend/tsconfig.json` | FILE-104 | TypeScript 配置 |
| Entry | `frontend/src/main.tsx` | FILE-105 | React 应用入口 |
| Entry | `frontend/src/App.tsx` | FILE-106 | 根组件和路由 |
| Router | `frontend/src/router/index.tsx` | FILE-107 | 路由配置 |
| Layouts | `frontend/src/layouts/AppLayout.tsx` | FILE-108 | 主布局 (侧边栏、顶栏) |
| Layouts | `frontend/src/layouts/AuthLayout.tsx` | FILE-109 | 认证布局 (登录页) |
| Components | `frontend/src/components/PageHeader.tsx` | FILE-110 | 页面标题组件 |
| Components | `frontend/src/components/StatusTag.tsx` | FILE-111 | 状态标签组件 |
| Components | `frontend/src/components/PermissionGuard.tsx` | FILE-112 | 权限守卫组件 |
| Components | `frontend/src/components/SearchTable.tsx` | FILE-113 | 搜索表格组件 |
| Pages | `frontend/src/pages/LoginPage.tsx` | FILE-114 | 登录页 (SCN-001, SCN-002) |
| Pages | `frontend/src/pages/DashboardPage.tsx` | FILE-115 | Dashboard 首页 (SCN-024) |
| Pages | `frontend/src/pages/assets/AssetListPage.tsx` | FILE-116 | 资产列表页 (SCN-005) |
| Pages | `frontend/src/pages/assets/AssetDetailPage.tsx` | FILE-117 | 资产详情页 (SCN-006) |
| Pages | `frontend/src/pages/assets/AssetCreatePage.tsx` | FILE-118 | 新增资产页 (SCN-004) |
| Pages | `frontend/src/pages/assets/AssetCheckinPage.tsx` | FILE-119 | 资产入库页 (SCN-007, SCN-008) |
| Pages | `frontend/src/pages/borrow/BorrowRequestListPage.tsx` | FILE-120 | 借用申请列表 |
| Pages | `frontend/src/pages/borrow/BorrowRequestCreatePage.tsx` | FILE-121 | 新建借用申请 (SCN-009) |
| Pages | `frontend/src/pages/borrow/BorrowApprovalPage.tsx` | FILE-122 | 审批页面 (SCN-010, SCN-011) |
| Pages | `frontend/src/pages/borrow/ReturnAcceptancePage.tsx` | FILE-123 | 归还验收 (SCN-014~016) |
| Pages | `frontend/src/pages/audit/AuditLogPage.tsx` | FILE-124 | 审计日志 (SCN-023) |
| Pages | `frontend/src/pages/reports/AssetReportPage.tsx` | FILE-125 | 报表页面 |
| Pages | `frontend/src/pages/users/UserListPage.tsx` | FILE-126 | 用户管理页面 |
| Pages | `frontend/src/pages/roles/RoleListPage.tsx` | FILE-127 | 角色管理页面 |
| API | `frontend/src/api/axios.ts` | FILE-128 | Axios 实例配置 |
| API | `frontend/src/api/auth.ts` | FILE-129 | 认证 API |
| API | `frontend/src/api/assets.ts` | FILE-130 | 资产 API |
| API | `frontend/src/api/borrowRequests.ts` | FILE-131 | 借用申请 API |
| API | `frontend/src/api/auditLogs.ts` | FILE-132 | 审计日志 API |
| API | `frontend/src/api/reports.ts` | FILE-133 | 报表 API |
| API | `frontend/src/api/users.ts` | FILE-134 | 用户 API |
| API | `frontend/src/api/roles.ts` | FILE-135 | 角色 API |
| Types | `frontend/src/types/user.ts` | FILE-136 | User 类型定义 |
| Types | `frontend/src/types/asset.ts` | FILE-137 | Asset 类型定义 |
| Types | `frontend/src/types/borrowRequest.ts` | FILE-138 | BorrowRequest 类型定义 |
| Types | `frontend/src/types/role.ts` | FILE-139 | Role 和 Permission 类型定义 |
| Types | `frontend/src/types/auditLog.ts` | FILE-140 | AuditLog 类型定义 |
| Store | `frontend/src/store/authStore.ts` | FILE-141 | Zustand 认证状态管理 |
| Utils | `frontend/src/utils/permissions.ts` | FILE-142 | 权限工具函数 |
| Utils | `frontend/src/utils/format.ts` | FILE-143 | 格式化工具函数 |
| Tests | `frontend/src/tests/setup.ts` | FILE-144 | Vitest 测试配置 |
| Tests | `frontend/src/tests/LoginPage.test.tsx` | FILE-145 | 登录页测试 |
| Tests | `frontend/src/tests/DashboardPage.test.tsx` | FILE-146 | Dashboard 页测试 |
| Tests | `frontend/src/tests/AssetListPage.test.tsx` | FILE-147 | 资产列表页测试 |
| Tests | `frontend/src/tests/BorrowRequestCreatePage.test.tsx` | FILE-148 | 借用申请创建页测试 |

---

## 2. Interface Signatures (Snapshot)

### Backend API Endpoints (FastAPI)

```python
# Authentication
POST /api/v1/auth/login
  Input: UserLogin(username, password) -> Token
  Output: Token(access_token, token_type, expires_in, user)

POST /api/v1/auth/logout
  Output: {"message": "Logged out successfully"}

GET /api/v1/auth/me
  Output: User

# Assets
GET /api/v1/assets/
  Query: asset_type, status, department_id, responsible_id, location, keyword, page, page_size
  Output: AssetListResponse(items, total, page, page_size, total_pages)

GET /api/v1/assets/{asset_id}
  Output: Asset with lifecycle history

POST /api/v1/assets/
  Input: AssetCreate
  Output: Asset (with generated asset_tag)

PUT /api/v1/assets/{asset_id}
  Input: AssetUpdate
  Output: Asset

POST /api/v1/assets/{asset_id}/stock-in
  Input: AssetStockIn(acceptance_result, acceptance_comment, supplier)
  Output: Asset

POST /api/v1/assets/export
  Output: Excel file blob

# Borrow Requests
GET /api/v1/borrow-requests/
  Query: status, applicant_id, asset_id, page, page_size
  Output: BorrowRequestListResponse

POST /api/v1/borrow-requests/
  Input: BorrowRequestCreate(asset_id, reason, expected_return_date)
  Output: BorrowRequest

# Approvals
GET /api/v1/approvals/pending
  Output: List[BorrowRequest]

POST /api/v1/approvals/approve
  Input: BorrowRequestApproval(request_id, result, comment)
  Output: BorrowRequest

POST /api/v1/approvals/reject
  Input: BorrowRequestApproval(request_id, result, comment)
  Output: BorrowRequest

# Returns
GET /api/v1/returns/pending
  Output: List[BorrowRequest]

POST /api/v1/returns/accept
  Input: ReturnAcceptanceRequest(request_id, result, comment, damaged_description)
  Output: BorrowRequest

# Audit Logs
GET /api/v1/audit-logs/
  Query: operator_id, object_type, object_id, action, start_time, end_time, page, page_size
  Output: AuditLogListResponse

# Reports
GET /api/v1/reports/dashboard
  Output: DashboardStats(total_assets, in_stock_count, borrowed_count, under_maintenance_count, overdue_borrow_count, status_distribution)
```

### Frontend React Components

```typescript
// Store
interface AuthState {
  user: User | null
  accessToken: string | null
  isAuthenticated: boolean
  setAuth: (user: User, accessToken: string) => void
  logout: () => void
  hasPermission: (permission: string) => boolean
  hasRole: (role: RoleType) => boolean
}

// Key Page Props
interface AssetListPageProps {}
interface AssetDetailPageProps { assetId: string }
interface BorrowRequestCreatePageProps {}
interface BorrowApprovalPageProps {}
interface ReturnAcceptancePageProps {}
```

---

## 3. Test Scaffolding Plan

> **测试覆盖率映射**: 确保 Spec 中的每个 Scenario 都有归宿。
> 每个测试骨架必须使用稳定 ID，例如 `TEST-001`，并引用 `spec.ir.yaml` 中真实存在的 `SCN-xxx`。

### Backend Tests (pytest)

| Test File | Test Function | Covers Scenario | Expected Initial State |
| :-------- | :---------------------------- | :------------- | :------------------- |
| `test_state_machine.py` | `test_in_stock_can_borrow` | RULE-003 | RED (not implemented) |
| `test_state_machine.py` | `test_in_use_cannot_borrow` | RULE-003 | RED |
| `test_state_machine.py` | `test_under_maintenance_cannot_borrow` | RULE-004 | RED |
| `test_state_machine.py` | `test_disposed_is_terminal` | RULE-005 | RED |
| `test_state_machine.py` | `test_valid_transition_in_stock_to_borrowed` | TRANS-005 | RED |
| `test_state_machine.py` | `test_invalid_transition_planned_to_borrowed` | TRANS-005 | RED |
| `test_auth.py` | `test_login_success` | SCN-001 | RED |
| `test_auth.py` | `test_login_invalid_credentials` | SCN-002 | RED |
| `test_auth.py` | `test_auditor_cannot_create_asset` | SCN-003 | RED |
| `test_assets.py` | `test_list_assets_with_pagination` | SCN-005 | RED |
| `test_assets.py` | `test_create_asset_generates_unique_tag` | SCN-004 | RED |
| `test_assets.py` | `test_stock_in_acceptance_pass` | SCN-007 | RED |
| `test_assets.py` | `test_stock_in_acceptance_fail` | SCN-008 | RED |
| `test_borrow_requests.py` | `test_create_borrow_request` | SCN-009 | RED |
| `test_borrow_requests.py` | `test_dept_manager_approval` | SCN-010 | RED |
| `test_borrow_requests.py` | `test_asset_admin_approval` | SCN-011 | RED |
| `test_borrow_requests.py` | `test_sod_violation_applicant_approval` | SCN-012 | RED |
| `test_returns.py` | `test_normal_return` | SCN-014 | RED |
| `test_returns.py` | `test_damaged_return` | SCN-015 | RED |
| `test_returns.py` | `test_missing_return` | SCN-016 | RED |
| `test_audit_logs.py` | `test_query_audit_logs_by_operator` | SCN-023 | RED |

### Frontend Tests (Vitest + Testing Library)

| Test File | Test Function | Covers Scenario | Expected Initial State |
| :-------- | :---------------------------- | :------------- | :------------------- |
| `LoginPage.test.tsx` | `renders login form with username and password fields` | SCN-001 | RED |
| `LoginPage.test.tsx` | `shows validation error when submitting empty form` | SCN-001 | RED |
| `LoginPage.test.tsx` | `calls login API when submitting valid credentials` | SCN-001 | RED |
| `DashboardPage.test.tsx` | `renders dashboard page with title` | SCN-024 | RED |
| `DashboardPage.test.tsx` | `renders all statistic cards` | SCN-024 | RED |
| `DashboardPage.test.tsx` | `displays status distribution chart section` | SCN-024 | RED |
| `AssetListPage.test.tsx` | `renders asset list page with title` | SCN-005 | RED |
| `AssetListPage.test.tsx` | `renders action buttons` | SCN-005 | RED |
| `AssetListPage.test.tsx` | `renders filter fields` | SCN-005 | RED |
| `AssetListPage.test.tsx` | `displays asset data in table after loading` | SCN-005 | RED |
| `BorrowRequestCreatePage.test.tsx` | `renders create borrow request page with title` | SCN-009 | RED |
| `BorrowRequestCreatePage.test.tsx` | `renders form fields` | SCN-009 | RED |
| `BorrowRequestCreatePage.test.tsx` | `shows validation error when submitting empty form` | SCN-009 | RED |

---

## 4. Verification

> 在进入 Task 阶段前，请确认：

- [x] `spec.md` 中每个 P1 Scenario 都有对应的物理测试文件
- [x] 测试文件可被测试框架发现并执行
- [x] 测试当前按预期失败（红状态 - NotImplementedError 或 API 501）
- [x] 接口签名完全满足 `api.md` 的输入输出要求
- [x] 类型定义与 `data-model.md` 一致
- [x] 代码桩中未包含业务逻辑实现
- [x] 前端页面可以路由访问（React Router 配置完整）
- [x] 前端包含 Dashboard、资产列表、借用申请、审批、归还验收等所有必需页面

### Verification Commands

```bash
# 后端测试 (应全部失败 - NotImplementedError)
cd backend && pytest tests/ -v

# 前端构建 (应成功编译)
cd frontend && npm run build

# 前端测试 (应全部失败 - 测试 API 未实现)
cd frontend && npm test
```

---

## 5. Evidence Trace

- [E1] 企业级资产管理系统领域知识库 > 1. 系统定位 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E2] 企业级资产管理系统领域知识库 > 23. 集成能力 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E3] 企业级资产管理系统领域知识库 > 24. 非功能要求 > 性能 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E4] 企业级资产管理系统领域知识库 > 3. 核心角色 > 3.8 SystemAdmin 系统管理员 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E5] 企业级资产管理系统领域知识库 > 4. 权限与职责分离 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E6] 企业级资产管理系统领域知识库 > 6. 资产台账管理 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E7] 企业级资产管理系统领域知识库 > 3. 核心角色 > 3.7 Auditor 审计员 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E8] 企业级资产管理系统领域知识库 > 2. 资产范围 > 2.3 云资产 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
