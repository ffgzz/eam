# Implementation Tasks: 企业级资产管理系统 (EAMS)

**Status**: Draft
**Feature Branch**: `eams-full-demo`
**Spec Ref**: `specs/eams-full-demo/spec.md`
**Blueprint Ref**: `specs/eams-full-demo/blueprint.md`

> **结构化 IR 同步要求**：本 Markdown 生成后必须同步生成 `specs/eams-full-demo/tasks.ir.yaml`。任务 ID 必须使用 `T001`、`T002` 等稳定格式，任务类型必须明确为 `SETUP / RED / GREEN / REFACTOR / VERIFY`。
> 行为类任务必须拆成 `RED / GREEN / REFACTOR`，并在 `tasks.ir.yaml` 中记录依赖、验证命令、预期结果和 TDD 证据文件。

## 1. Executive Dashboard (任务看板)

> **Legend**: `[P]` = Parallelizable (可并行执行)

### Phase 1: Backend Infrastructure (后端基础设施)

- [ ] **T001** [SETUP] Backend 依赖安装 (Depends on: none)
- [ ] **T002** [SETUP] FastAPI main.py 应用入口 (Depends on: T001)
- [ ] **T003** [SETUP] 数据库 session 配置 (Depends on: T001)
- [ ] **T004** [SETUP] Alembic 迁移配置 (Depends on: T003)
- [ ] **T005** [SETUP] common 模块 (config/errors/security/audit) (Depends on: T002, T003)
- [ ] **T006** [SETUP] domain entities 实体定义 (Depends on: T005)
- [ ] **T007** [SETUP] repository skeleton 仓储骨架 (Depends on: T006)

### Phase 2: Auth & RBAC (认证与权限控制) - TDD

- [ ] **T008** [RED] 用户认证测试 (Depends on: T007)
- [ ] **T009** [GREEN] 用户认证实现 (Depends on: T008)
- [ ] **T010** [REFACTOR] 用户认证重构 (Depends on: T009)
- [ ] **T011** [RED] RBAC 权限测试 (Depends on: T009)
- [ ] **T012** [GREEN] RBAC 权限实现 (Depends on: T011)
- [ ] **T013** [REFACTOR] RBAC 权限重构 (Depends on: T012)
- [ ] **T014** [RED] SoD 职责分离测试 (Depends on: T012)
- [ ] **T015** [GREEN] SoD 职责分离实现 (Depends on: T014)

### Phase 3: Asset Registry (资产台账) - TDD

- [ ] **T016** [RED] 资产 CRUD 测试 (Depends on: T007)
- [ ] **T017** [GREEN] 资产 CRUD 实现 (Depends on: T016)
- [ ] **T018** [RED] 资产状态机测试 (Depends on: T007)
- [ ] **T019** [GREEN] 资产状态机实现 (Depends on: T018)

### Phase 4: Checkin (入库流程) - TDD

- [ ] **T020** [RED] 入库验收测试 (Depends on: T017)
- [ ] **T021** [GREEN] 入库验收实现 (Depends on: T020)

### Phase 5: Borrow Request (借用申请) - TDD

- [ ] **T022** [RED] 借用申请创建测试 (Depends on: T017)
- [ ] **T023** [GREEN] 借用申请创建实现 (Depends on: T022)

### Phase 6: Approval (审批流程) - TDD

- [ ] **T024** [RED] 部门经理审批测试 (Depends on: T023)
- [ ] **T025** [GREEN] 部门经理审批实现 (Depends on: T024)
- [ ] **T026** [RED] 资产管理员审批测试 (Depends on: T025)
- [ ] **T027** [GREEN] 资产管理员审批实现 (Depends on: T026)

### Phase 7: Return Acceptance (归还验收) - TDD

- [ ] **T028** [RED] 归还验收测试 (Depends on: T027)
- [ ] **T029** [GREEN] 归还验收实现 (Depends on: T028)

### Phase 8: Audit & Reports (审计与报表) - TDD

- [ ] **T030** [RED] 审计日志测试 (Depends on: T015)
- [ ] **T031** [GREEN] 审计日志实现 (Depends on: T030)
- [ ] **T032** [RED] 基础报表测试 (Depends on: T031)
- [ ] **T033** [GREEN] 基础报表实现 (Depends on: T032)

### Phase 9: Frontend Infrastructure (前端基础设施)

- [ ] **T034** [SETUP] Frontend 项目初始化 (package.json, vite.config.ts, tsconfig.json) [P] (Depends on: none)
- [ ] **T035** [SETUP] main.tsx, App.tsx 入口文件 [P] (Depends on: T034)
- [ ] **T036** [SETUP] router 路由配置 (Depends on: T035)
- [ ] **T037** [SETUP] layouts (AppLayout, AuthLayout) (Depends on: T035)
- [ ] **T038** [SETUP] axios client 配置 (Depends on: T034)
- [ ] **T039** [SETUP] auth store 状态管理 (Depends on: T037)

### Phase 10: Login & Dashboard (登录与首页) - TDD

- [ ] **T040** [RED] LoginPage 测试 (Depends on: T038)
- [ ] **T041** [GREEN] LoginPage 实现 (Depends on: T040)
- [ ] **T042** [RED] DashboardPage 测试 (Depends on: T041)
- [ ] **T043** [GREEN] DashboardPage 实现 (Depends on: T042)

### Phase 11: Asset Pages (资产页面) - TDD

- [ ] **T044** [RED] AssetListPage 测试 (Depends on: T039)
- [ ] **T045** [GREEN] AssetListPage 实现 (Depends on: T044)
- [x] **T046** [RED] AssetDetailPage 测试 (Depends on: T045)
- [x] **T047** [GREEN] AssetDetailPage 实现 (Depends on: T046)
- [x] **T048** [RED] AssetCreatePage 测试 (Depends on: T045)
- [x] **T049** [GREEN] AssetCreatePage 实现 (Depends on: T048)
- [x] **T050** [RED] AssetCheckinPage 测试 (Depends on: T045)
- [x] **T051** [GREEN] AssetCheckinPage 实现 (Depends on: T050)

### Phase 12: Borrow & Approval Pages (借用与审批页面) - TDD

- [x] **T052** [RED] BorrowRequestListPage 测试 (Depends on: T039)
- [x] **T053** [GREEN] BorrowRequestListPage 实现 (Depends on: T052)
- [ ] **T054** [RED] BorrowRequestCreatePage 测试 (Depends on: T053)
- [ ] **T055** [GREEN] BorrowRequestCreatePage 实现 (Depends on: T054)
- [x] **T056** [RED] BorrowApprovalPage 测试 (Depends on: T053)
- [x] **T057** [GREEN] BorrowApprovalPage 实现 (Depends on: T056)
- [x] **T058** [RED] ReturnAcceptancePage 测试 (Depends on: T053)
- [x] **T059** [GREEN] ReturnAcceptancePage 实现 (Depends on: T058)

### Phase 13: Audit & Reports Pages (审计与报表页面) - TDD

- [x] **T060** [RED] AuditLogPage 测试 (Depends on: T039)
- [x] **T061** [GREEN] AuditLogPage 实现 (Depends on: T060)
- [x] **T062** [RED] AssetReportPage 测试 (Depends on: T061)
- [x] **T063** [GREEN] AssetReportPage 实现 (Depends on: T062)

### Phase 14: User & Role Pages (用户与角色页面)

- [x] **T064** [SETUP] UserListPage 用户列表页 (Depends on: T039)
- [x] **T065** [SETUP] RoleListPage 角色列表页 (Depends on: T039)

### Phase 15: Frontend Verification (前端验证)

- [x] **T066** [VERIFY] npm install && npm run build (Depends on: T043, T051, T055, T057, T059, T061, T063, T064, T065)
- [x] **T067** [VERIFY] npm test (Depends on: T066)

### Phase 16: Integration (前后端联调)

- [x] **T068** [VERIFY] 前端登录调用后端 /api/v1/auth/login (Depends on: T041, T066)
- [x] **T069** [VERIFY] 资产列表调用 /api/v1/assets (Depends on: T045, T066)
- [x] **T070** [VERIFY] 借用申请调用 /api/v1/borrow-requests (Depends on: T055, T066)
- [x] **T071** [VERIFY] 审批页面调用 API (Depends on: T057, T066)
- [x] **T072** [VERIFY] 归还页面调用 API (Depends on: T059, T066)
- [x] **T073** [VERIFY] 报表页面调用 /api/v1/reports/dashboard (Depends on: T063, T066)

---

## 2. Detailed Task Definitions

### Task T001: Backend 依赖安装

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: none

**Objective**: 安装后端 Python 依赖包

**Target Files**:
- `backend/requirements.txt`

**Implementation Steps**:
1. 创建 `backend/requirements.txt`，包含 FastAPI、SQLAlchemy、Alembic、pytest、PyJWT 等依赖
2. 执行 `pip install -r backend/requirements.txt`

**Verification**:
- 运行 `cd backend && pip install -r requirements.txt`
- 确认无错误

**Done Criteria**:
- [ ] requirements.txt 存在且包含所有必需依赖
- [ ] 依赖安装成功

---

### Task T002: FastAPI main.py 应用入口

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T001

**Objective**: 创建 FastAPI 应用入口文件

**Target Files**:
- `backend/app/main.py`

**Implementation Steps**:
1. 创建 `backend/app/__init__.py`
2. 创建 `backend/app/main.py`，包含 FastAPI 应用初始化、CORS 配置、路由注册
3. 创建 `backend/app/api/__init__.py` 和 `backend/app/api/v1/__init__.py`

**Verification**:
- 运行 `cd backend && python -c "from app.main import app; print('OK')"`

**Done Criteria**:
- [ ] main.py 存在且可导入
- [ ] FastAPI 应用可正常初始化

---

### Task T003: 数据库 session 配置

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T001

**Objective**: 配置 SQLAlchemy 数据库会话管理

**Target Files**:
- `backend/app/infrastructure/database/base.py`
- `backend/app/infrastructure/database/session.py`

**Implementation Steps**:
1. 创建 `backend/app/infrastructure/__init__.py`
2. 创建 `backend/app/infrastructure/database/__init__.py`
3. 创建 `base.py` - SQLAlchemy Base 定义
4. 创建 `session.py` - 数据库会话管理（get_db 函数）

**Verification**:
- 运行 `cd backend && python -c "from app.infrastructure.database.session import get_db; print('OK')"`

**Done Criteria**:
- [ ] Base 和 get_db 函数可正常导入
- [ ] 数据库连接配置正确

---

### Task T004: Alembic 迁移配置

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T003

**Objective**: 配置 Alembic 数据库迁移

**Target Files**:
- `backend/alembic/env.py`
- `backend/alembic.ini`
- `backend/alembic/versions/` 目录

**Implementation Steps**:
1. 执行 `cd backend && alembic init alembic`
2. 配置 `alembic/env.py` 引用 Base
3. 配置 `alembic.ini` 数据库 URL
4. 创建初始迁移脚本

**Verification**:
- 运行 `cd backend && alembic current`
- 确认无错误

**Done Criteria**:
- [ ] Alembic 配置正确
- [ ] 可执行 alembic 命令

---

### Task T005: common 模块 (config/errors/security/audit)

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T002, T003

**Objective**: 创建通用模块（配置、错误、安全、审计）

**Target Files**:
- `backend/app/common/__init__.py`
- `backend/app/common/config.py`
- `backend/app/common/errors.py`
- `backend/app/common/security.py`
- `backend/app/common/audit.py`

**Implementation Steps**:
1. 创建 `common/__init__.py`
2. 创建 `config.py` - 应用配置（从环境变量或配置文件读取）
3. 创建 `errors.py` - 错误码和异常类定义
4. 创建 `security.py` - JWT 工具函数、密码哈希
5. 创建 `audit.py` - 审计日志记录函数

**Verification**:
- 运行 `cd backend && python -c "from app.common.security import create_access_token; print('OK')"`

**Done Criteria**:
- [ ] 所有 common 模块可正常导入
- [ ] JWT 工具函数可正常使用

---

### Task T006: domain entities 实体定义

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T005

**Objective**: 定义所有领域实体（User, Asset, BorrowRequest, ApprovalRecord, AuditLog, Department, enums）

**Target Files**:
- `backend/app/domain/__init__.py`
- `backend/app/domain/entities/__init__.py`
- `backend/app/domain/entities/enums.py`
- `backend/app/domain/entities/user.py`
- `backend/app/domain/entities/department.py`
- `backend/app/domain/entities/asset.py`
- `backend/app/domain/entities/borrow_request.py`
- `backend/app/domain/entities/approval_record.py`
- `backend/app/domain/entities/audit_log.py`
- `backend/app/domain/state_machine.py`

**Implementation Steps**:
1. 创建 `domain/__init__.py` 和 `domain/entities/__init__.py`
2. 创建 `enums.py` - AssetStatus, AssetType, BorrowRequestStatus, RoleType 等枚举
3. 创建 `user.py` - User SQLAlchemy 模型
4. 创建 `department.py` - Department 模型
5. 创建 `asset.py` - Asset 模型（包含 asset_tag 生成逻辑）
6. 创建 `borrow_request.py` - BorrowRequest 模型
7. 创建 `approval_record.py` - ApprovalRecord 模型
8. 创建 `audit_log.py` - AuditLog 模型
9. 创建 `state_machine.py` - 资产状态机定义

**Verification**:
- 运行 `cd backend && python -c "from app.domain.entities import User, Asset, BorrowRequest; print('OK')"`

**Done Criteria**:
- [ ] 所有实体模型可正常导入
- [ ] SQLAlchemy 模型定义正确

---

### Task T007: repository skeleton 仓储骨架

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T006

**Objective**: 创建 Repository 基类和实体仓储

**Target Files**:
- `backend/app/infrastructure/repositories/__init__.py`
- `backend/app/infrastructure/repositories/base.py`
- `backend/app/infrastructure/repositories/user_repository.py`
- `backend/app/infrastructure/repositories/asset_repository.py`
- `backend/app/infrastructure/repositories/borrow_request_repository.py`
- `backend/app/infrastructure/repositories/audit_log_repository.py`

**Implementation Steps**:
1. 创建 `repositories/__init__.py`
2. 创建 `base.py` - Repository 基类（泛型 CRUD 操作）
3. 创建各实体仓储类骨架（仅定义类，不实现方法）

**Verification**:
- 运行 `cd backend && python -c "from app.infrastructure.repositories import UserRepository; print('OK')"`

**Done Criteria**:
- [ ] Repository 基类存在
- [ ] 各实体仓储类可正常导入

---

### Task T008: RED - 用户认证测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T007

**Objective**: 编写用户登录测试，使测试按预期失败

**Target Files**:
- `backend/tests/conftest.py`
- `backend/tests/integration/test_auth.py`

**Implementation Steps**:
1. 在 `conftest.py` 中定义测试 fixtures（app, client, db_session, test_user）
2. 编写 `test_login_success` 测试（SCN-001）
3. 编写 `test_login_invalid_credentials` 测试（SCN-002）
4. 确认测试运行失败（NotImplementedError 或 401）

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_auth.py -v`
- 确认测试失败，失败原因与功能未实现一致

**Done Criteria**:
- [ ] 测试文件存在且可运行
- [ ] 测试按预期失败

---

### Task T009: GREEN - 用户认证实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T008

**Objective**: 实现用户认证功能，使测试通过

**Target Files**:
- `backend/app/api/v1/endpoints/auth.py`
- `backend/app/api/deps.py`
- `backend/app/application/services/auth_service.py`

**Implementation Steps**:
1. 创建 `application/services/__init__.py`
2. 创建 `auth_service.py` - 认证服务（验证用户名密码，生成 JWT）
3. 创建 `api/v1/endpoints/__init__.py`
4. 实现 `auth.py` - 登录端点 POST /api/v1/auth/login
5. 实现 `deps.py` - 依赖注入（get_current_user）

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_auth.py -v`
- 确认所有认证测试通过

**Done Criteria**:
- [ ] 登录功能正常
- [ ] JWT token 生成正确
- [ ] 所有认证测试通过

---

### Task T010: REFACTOR - 用户认证重构

**Task Kind**: REFACTOR
**Priority**: P2
**Parallel**: No
**Depends On**: T009

**Objective**: 重构认证代码，提高可读性和可维护性

**Target Files**:
- `backend/app/api/v1/endpoints/auth.py`
- `backend/app/application/services/auth_service.py`

**Implementation Steps**:
1. 提炼重复代码
2. 优化命名和注释
3. 确保所有测试保持通过

**Verification**:
- 运行 `cd backend && pytest tests/integration/test_auth.py -v`
- 确认所有测试保持通过

**Done Criteria**:
- [ ] 测试全部通过
- [ ] 代码结构更清晰

---

### Task T011: RED - RBAC 权限测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T009

**Objective**: 编写 RBAC 权限校验测试

**Target Files**:
- `backend/tests/integration/test_auth.py`

**Implementation Steps**:
1. 编写 `test_auditor_cannot_create_asset` 测试（SCN-003）
2. 编写角色权限校验测试
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_auth.py::TestRBACAuthorization -v`
- 确认测试失败

**Done Criteria**:
- [ ] RBAC 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T012: GREEN - RBAC 权限实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T011

**Objective**: 实现 RBAC 权限校验功能

**Target Files**:
- `backend/app/common/security.py` (添加权限校验函数)
- `backend/app/api/deps.py` (添加角色校验依赖)
- 各 API 端点添加权限装饰器

**Implementation Steps**:
1. 在 `security.py` 中添加 `require_role` 装饰器
2. 在 `deps.py` 中添加 `get_current_active_user` 和权限校验依赖
3. 在资产创建端点添加 `AssetAdmin` 角色校验
4. 实现审计员只有只读权限的校验

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_auth.py::TestRBACAuthorization -v`
- 确认所有权限测试通过

**Done Criteria**:
- [ ] RBAC 权限校验正确实现
- [ ] Auditor 无法创建资产
- [ ] 各角色权限正确

---

### Task T013: REFACTOR - RBAC 权限重构

**Task Kind**: REFACTOR
**Priority**: P2
**Parallel**: No
**Depends On**: T012

**Objective**: 重构权限校验代码，提高复用性

**Target Files**:
- `backend/app/common/security.py`
- `backend/app/api/deps.py`

**Implementation Steps**:
1. 提炼权限装饰器逻辑
2. 优化错误处理
3. 确保所有测试保持通过

**Verification**:
- 运行 `cd backend && pytest tests/integration/test_auth.py -v`
- 确认所有测试通过

**Done Criteria**:
- [ ] 权限代码更简洁
- [ ] 测试全部通过

---

### Task T014: RED - SoD 职责分离测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T012

**Objective**: 编写 SoD 职责分离测试

**Target Files**:
- `backend/tests/integration/test_borrow_requests.py`

**Implementation Steps**:
1. 编写 `test_sod_violation_applicant_approval` 测试（SCN-012）
2. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestApproval::test_sod_violation_applicant_approval -v`
- 确认测试失败

**Done Criteria**:
- [ ] SoD 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T015: GREEN - SoD 职责分离实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T014

**Objective**: 实现 SoD 职责分离校验

**Target Files**:
- `backend/app/application/services/borrow_request_service.py`
- `backend/app/api/v1/endpoints/approvals.py`

**Implementation Steps**:
1. 在审批服务中添加 SoD 校验逻辑
2. 确保申请人不能审批自己的申请
3. 返回 403 Forbidden

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestApproval::test_sod_violation_applicant_approval -v`
- 确认测试通过

**Done Criteria**:
- [ ] SoD 校验正确实现
- [ ] 申请人无法审批自己的申请
- [ ] 测试通过

---

### Task T016: RED - 资产 CRUD 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T007

**Objective**: 编写资产 CRUD 测试

**Target Files**:
- `backend/tests/integration/test_assets.py`

**Implementation Steps**:
1. 编写 `test_list_assets_with_pagination` 测试（SCN-005）
2. 编写 `test_create_asset_generates_unique_tag` 测试（SCN-004）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_assets.py -v`
- 确认测试失败

**Done Criteria**:
- [ ] 资产 CRUD 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T017: GREEN - 资产 CRUD 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T016

**Objective**: 实现资产 CRUD 功能

**Target Files**:
- `backend/app/application/services/asset_service.py`
- `backend/app/api/v1/endpoints/assets.py`
- `backend/app/infrastructure/repositories/asset_repository.py`

**Implementation Steps**:
1. 实现 `asset_service.py` - 资产服务（创建、查询、分页）
2. 实现 `asset_repository.py` - 资产仓储方法
3. 实现 `assets.py` - 资产端点（GET /, POST /, GET /{id}）

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_assets.py -v`
- 确认所有资产测试通过

**Done Criteria**:
- [ ] 资产 CRUD 功能正常
- [ ] 唯一 asset_tag 生成正确
- [ ] 分页查询正确
- [ ] 所有测试通过

---

### Task T018: RED - 资产状态机测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T007

**Objective**: 编写资产状态机测试

**Target Files**:
- `backend/tests/unit/test_state_machine.py`

**Implementation Steps**:
1. 编写 `test_in_stock_can_borrow` 测试
2. 编写 `test_disposed_is_terminal` 测试
3. 编写状态转换测试
4. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/unit/test_state_machine.py -v`
- 确认测试失败

**Done Criteria**:
- [ ] 状态机测试存在且可运行
- [ ] 测试按预期失败

---

### Task T019: GREEN - 资产状态机实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T018

**Objective**: 实现资产状态机

**Target Files**:
- `backend/app/domain/state_machine.py`

**Implementation Steps**:
1. 实现 `state_machine.py` - 状态转换规则定义
2. 实现 `can_borrow()` 方法
3. 实现 `can_transition()` 方法
4. 在资产服务中集成状态校验

**Green Verification**:
- 运行 `cd backend && pytest tests/unit/test_state_machine.py -v`
- 确认所有状态机测试通过

**Done Criteria**:
- [ ] 状态机规则正确实现
- [ ] InStock 可借用
- [ ] Disposed 是终态
- [ ] 所有测试通过

---

### Task T020: RED - 入库验收测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T017

**Objective**: 编写入库验收测试

**Target Files**:
- `backend/tests/integration/test_assets.py`

**Implementation Steps**:
1. 编写 `test_stock_in_acceptance_pass` 测试（SCN-007）
2. 编写 `test_stock_in_acceptance_fail` 测试（SCN-008）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_assets.py::TestAssetStockIn -v`
- 确认测试失败

**Done Criteria**:
- [ ] 入库验收测试存在且可运行
- [ ] 测试按预期失败

---

### Task T021: GREEN - 入库验收实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T020

**Objective**: 实现入库验收功能

**Target Files**:
- `backend/app/application/services/asset_service.py`
- `backend/app/api/v1/endpoints/assets.py`

**Implementation Steps**:
1. 在 `asset_service.py` 中实现 `stock_in()` 方法
2. 实现验收通过/不通过逻辑
3. 实现 `POST /{asset_id}/stock-in` 端点
4. 生成审计日志

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_assets.py::TestAssetStockIn -v`
- 确认所有入库测试通过

**Done Criteria**:
- [ ] 入库验收功能正确
- [ ] 验收通过后状态变为 InStock
- [ ] 验收不通过保持原状态
- [ ] 审计日志正确记录
- [ ] 所有测试通过

---

### Task T022: RED - 借用申请创建测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T017

**Objective**: 编写借用申请创建测试

**Target Files**:
- `backend/tests/integration/test_borrow_requests.py`

**Implementation Steps**:
1. 编写 `test_create_borrow_request` 测试（SCN-009）
2. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestCreation -v`
- 确认测试失败

**Done Criteria**:
- [ ] 借用申请测试存在且可运行
- [ ] 测试按预期失败

---

### Task T023: GREEN - 借用申请创建实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T022

**Objective**: 实现借用申请创建功能

**Target Files**:
- `backend/app/application/services/borrow_request_service.py`
- `backend/app/api/v1/endpoints/borrow_requests.py`

**Implementation Steps**:
1. 实现 `borrow_request_service.py` - 借用申请服务
2. 实现 `borrow_requests.py` - 借用申请端点（POST /）
3. 添加状态校验（只能借用 InStock 资产）
4. 生成审计日志

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestCreation -v`
- 确认测试通过

**Done Criteria**:
- [ ] 借用申请创建成功
- [ ] 状态变为 Pending
- [ ] 只能借用 InStock 资产
- [ ] 所有测试通过

---

### Task T024: RED - 部门经理审批测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T023

**Objective**: 编写部门经理审批测试

**Target Files**:
- `backend/tests/integration/test_borrow_requests.py`

**Implementation Steps**:
1. 编写 `test_dept_manager_approval` 测试（SCN-010）
2. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestApproval::test_dept_manager_approval -v`
- 确认测试失败

**Done Criteria**:
- [ ] 部门经理审批测试存在且可运行
- [ ] 测试按预期失败

---

### Task T025: GREEN - 部门经理审批实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T024

**Objective**: 实现部门经理审批功能

**Target Files**:
- `backend/app/application/services/borrow_request_service.py`
- `backend/app/api/v1/endpoints/approvals.py`

**Implementation Steps**:
1. 在 `borrow_request_service.py` 中实现部门经理审批逻辑
2. 实现 `approvals.py` - 审批端点
3. 添加本部门校验
4. 生成审批记录

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestApproval::test_dept_manager_approval -v`
- 确认测试通过

**Done Criteria**:
- [ ] 部门经理审批成功
- [ ] 状态变为 DeptManagerApproved
- [ ] 只能审批本部门申请
- [ ] 所有测试通过

---

### Task T026: RED - 资产管理员审批测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T025

**Objective**: 编写资产管理员审批测试

**Target Files**:
- `backend/tests/integration/test_borrow_requests.py`

**Implementation Steps**:
1. 编写 `test_asset_admin_approval` 测试（SCN-011）
2. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestApproval::test_asset_admin_approval -v`
- 确认测试失败

**Done Criteria**:
- [ ] 资产管理员审批测试存在且可运行
- [ ] 测试按预期失败

---

### Task T027: GREEN - 资产管理员审批实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T026

**Objective**: 实现资产管理员审批功能

**Target Files**:
- `backend/app/application/services/borrow_request_service.py`
- `backend/app/api/v1/endpoints/approvals.py`

**Implementation Steps**:
1. 在 `borrow_request_service.py` 中实现资产管理员审批逻辑
2. 实现出库操作（状态变为 Borrowed）
3. 添加库存校验
4. 生成审计日志

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_borrow_requests.py::TestBorrowRequestApproval::test_asset_admin_approval -v`
- 确认测试通过

**Done Criteria**:
- [ ] 资产管理员审批成功
- [ ] 资产状态变为 Borrowed
- [ ] 借用申请状态变为 Approved
- [ ] 所有测试通过

---

### Task T028: RED - 归还验收测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T027

**Objective**: 编写归还验收测试

**Target Files**:
- `backend/tests/integration/test_returns.py`

**Implementation Steps**:
1. 编写 `test_normal_return` 测试（SCN-014）
2. 编写 `test_damaged_return` 测试（SCN-015）
3. 编写 `test_missing_return` 测试（SCN-016）
4. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_returns.py -v`
- 确认测试失败

**Done Criteria**:
- [ ] 归还验收测试存在且可运行
- [ ] 测试按预期失败

---

### Task T029: GREEN - 归还验收实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T028

**Objective**: 实现归还验收功能

**Target Files**:
- `backend/app/application/services/borrow_request_service.py`
- `backend/app/api/v1/endpoints/returns.py`

**Implementation Steps**:
1. 实现 `returns.py` - 归还验收端点
2. 实现正常归还逻辑（状态变为 InStock）
3. 实现损坏归还逻辑（状态变为 UnderMaintenance）
4. 实现缺失归还逻辑（状态变为 Lost）
5. 生成审计日志

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_returns.py -v`
- 确认所有归还验收测试通过

**Done Criteria**:
- [ ] 正常归还验收成功
- [ ] 损坏归还进入维修流程
- [ ] 缺失归还进入丢失流程
- [ ] 审计日志正确记录
- [ ] 所有测试通过

---

### Task T030: RED - 审计日志测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T015

**Objective**: 编写审计日志测试

**Target Files**:
- `backend/tests/integration/test_audit_logs.py`

**Implementation Steps**:
1. 编写 `test_query_audit_logs_by_operator` 测试（SCN-023）
2. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_audit_logs.py -v`
- 确认测试失败

**Done Criteria**:
- [ ] 审计日志测试存在且可运行
- [ ] 测试按预期失败

---

### Task T031: GREEN - 审计日志实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T030

**Objective**: 实现审计日志功能

**Target Files**:
- `backend/app/application/services/audit_service.py`
- `backend/app/api/v1/endpoints/audit_logs.py`

**Implementation Steps**:
1. 实现 `audit_service.py` - 审计服务（记录和查询）
2. 实现 `audit_logs.py` - 审计日志端点（GET /）
3. 支持按操作人、时间、对象类型查询
4. 审计日志不可删除

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_audit_logs.py -v`
- 确认所有审计日志测试通过

**Done Criteria**:
- [ ] 审计日志查询功能正常
- [ ] 支持多条件查询
- [ ] 审计日志不可删除
- [ ] 所有测试通过

---

### Task T032: RED - 基础报表测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T031

**Objective**: 编写基础报表测试

**Target Files**:
- `backend/tests/integration/test_reports.py` (新建)

**Implementation Steps**:
1. 编写 Dashboard 统计测试
2. 确认测试运行失败

**Red Verification**:
- 运行 `cd backend && pytest tests/integration/test_reports.py -v`
- 确认测试失败

**Done Criteria**:
- [ ] 报表测试存在且可运行
- [ ] 测试按预期失败

---

### Task T033: GREEN - 基础报表实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T032

**Objective**: 实现基础报表功能

**Target Files**:
- `backend/app/api/v1/endpoints/reports.py`

**Implementation Steps**:
1. 实现 `reports.py` - 报表端点（GET /dashboard）
2. 实现资产总数统计
3. 实现状态分布统计
4. 实现超期借用统计

**Green Verification**:
- 运行 `cd backend && pytest tests/integration/test_reports.py -v`
- 确认所有报表测试通过

**Done Criteria**:
- [ ] Dashboard 统计正确
- [ ] 资产状态分布正确
- [ ] 所有测试通过

---

### Task T034: Frontend 项目初始化

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: Yes (与其他后端任务并行)
**Depends On**: none

**Objective**: 初始化前端项目（Vite + React + TypeScript + Ant Design）

**Target Files**:
- `frontend/package.json`
- `frontend/vite.config.ts`
- `frontend/tsconfig.json`
- `frontend/index.html`

**Implementation Steps**:
1. 创建 `package.json`，包含 React、Vite、TypeScript、Ant Design、React Router、Zustand、Axios、Vitest 等依赖
2. 创建 `vite.config.ts` - Vite 配置
3. 创建 `tsconfig.json` - TypeScript 配置
4. 创建 `index.html` - HTML 入口

**Verification**:
- 运行 `cd frontend && npm install`
- 确认无错误

**Done Criteria**:
- [ ] package.json 存在且包含所有依赖
- [ ] npm install 成功
- [ ] 项目可编译

---

### Task T035: main.tsx, App.tsx 入口文件

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T034

**Objective**: 创建 React 应用入口文件

**Target Files**:
- `frontend/src/main.tsx`
- `frontend/src/App.tsx`
- `frontend/src/vite-env.d.ts`

**Implementation Steps**:
1. 创建 `main.tsx` - 应用入口
2. 创建 `App.tsx` - 根组件（包含路由 Provider）
3. 创建 `vite-env.d.ts` - Vite 类型声明

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] 应用入口文件存在
- [ ] 可正常构建

---

### Task T036: router 路由配置

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T035

**Objective**: 配置 React Router 路由

**Target Files**:
- `frontend/src/router/index.tsx`

**Implementation Steps**:
1. 创建 `frontend/src/router/index.tsx`
2. 配置路由表（/login, /, /assets, /borrow/new, /approvals, /return, /audit-logs, /reports）
3. 配置路由守卫（需要登录的页面）

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] 路由配置正确
- [ ] 路由守卫正确实现

---

### Task T037: layouts (AppLayout, AuthLayout)

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T035

**Objective**: 创建布局组件

**Target Files**:
- `frontend/src/layouts/AppLayout.tsx`
- `frontend/src/layouts/AuthLayout.tsx`

**Implementation Steps**:
1. 创建 `AuthLayout.tsx` - 认证布局（登录页使用）
2. 创建 `AppLayout.tsx` - 主布局（包含侧边栏、顶栏、菜单）
3. 菜单根据权限动态显示

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] 布局组件存在
- [ ] 菜单动态显示正确

---

### Task T038: axios client 配置

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T034

**Objective**: 配置 Axios HTTP 客户端

**Target Files**:
- `frontend/src/api/axios.ts`
- `frontend/src/types/` (类型定义文件)

**Implementation Steps**:
1. 创建 `api/axios.ts` - Axios 实例配置（baseURL, timeout, interceptor）
2. 创建请求拦截器（添加 JWT token）
3. 创建响应拦截器（处理 401 等错误）
4. 创建类型定义文件

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] Axios 配置正确
- [ ] Token 自动添加到请求头

---

### Task T039: auth store 状态管理

**Task Kind**: SETUP
**Priority**: P0
**Parallel**: No
**Depends On**: T037

**Objective**: 配置 Zustand 认证状态管理

**Target Files**:
- `frontend/src/store/authStore.ts`

**Implementation Steps**:
1. 创建 `store/authStore.ts` - Zustand store
2. 实现状态（user, accessToken, isAuthenticated）
3. 实现方法（setAuth, logout, hasPermission, hasRole）
4. 从 localStorage 恢复 token

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] Auth store 正确实现
- [ ] 状态持久化正确

---

### Task T040: RED - LoginPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T038

**Objective**: 编写登录页面测试

**Target Files**:
- `frontend/src/tests/LoginPage.test.tsx`

**Implementation Steps**:
1. 创建 `LoginPage.test.tsx`
2. 编写测试用例（SCN-001）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/LoginPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] LoginPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T041: GREEN - LoginPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T040

**Objective**: 实现登录页面

**Target Files**:
- `frontend/src/pages/LoginPage.tsx`
- `frontend/src/api/auth.ts`

**Implementation Steps**:
1. 创建 `api/auth.ts` - 认证 API
2. 实现 `LoginPage.tsx` - 登录表单（用户名、密码、登录按钮）
3. 实现表单校验
4. 实现登录成功跳转

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/LoginPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 登录表单正确实现
- [ ] 登录 API 正确调用
- [ ] Token 保存到 localStorage
- [ ] 测试通过

---

### Task T042: RED - DashboardPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T041

**Objective**: 编写 Dashboard 页面测试

**Target Files**:
- `frontend/src/tests/DashboardPage.test.tsx`

**Implementation Steps**:
1. 创建 `DashboardPage.test.tsx`
2. 编写测试用例（SCN-024）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/DashboardPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] DashboardPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T043: GREEN - DashboardPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T042

**Objective**: 实现 Dashboard 页面

**Target Files**:
- `frontend/src/pages/DashboardPage.tsx`
- `frontend/src/api/reports.ts`

**Implementation Steps**:
1. 创建 `api/reports.ts` - 报表 API
2. 实现 `DashboardPage.tsx` - Dashboard 页面
3. 实现统计卡片（资产总数、在库数量、借用中、维修中、超期）
4. 实现状态分布图表（饼图）

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/DashboardPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] Dashboard 页面正确实现
- [ ] 统计卡片显示正确
- [ ] 测试通过

---

### Task T044: RED - AssetListPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T039

**Objective**: 编写资产列表页面测试

**Target Files**:
- `frontend/src/tests/AssetListPage.test.tsx`

**Implementation Steps**:
1. 创建 `AssetListPage.test.tsx`
2. 编写测试用例（SCN-005）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetListPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] AssetListPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T045: GREEN - AssetListPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T044

**Objective**: 实现资产列表页面

**Target Files**:
- `frontend/src/pages/assets/AssetListPage.tsx`
- `frontend/src/api/assets.ts`

**Implementation Steps**:
1. 创建 `api/assets.ts` - 资产 API
2. 实现 `AssetListPage.tsx` - 资产列表页面
3. 实现多条件筛选
4. 实现分页表格
5. 实现新增、编辑、入库操作按钮

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetListPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 资产列表页面正确实现
- [ ] 筛选和分页正确
- [ ] 测试通过

---

### Task T046: RED - AssetDetailPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T045

**Objective**: 编写资产详情页面测试

**Target Files**:
- `frontend/src/tests/AssetDetailPage.test.tsx`

**Implementation Steps**:
1. 创建 `AssetDetailPage.test.tsx`
2. 编写测试用例（SCN-006）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetDetailPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] AssetDetailPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T047: GREEN - AssetDetailPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T046

**Objective**: 实现资产详情页面

**Target Files**:
- `frontend/src/pages/assets/AssetDetailPage.tsx`

**Implementation Steps**:
1. 实现 `AssetDetailPage.tsx` - 资产详情页面
2. 实现基础信息展示
3. 实现生命周期时间线
4. 实现审计日志摘要

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetDetailPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 资产详情页面正确实现
- [ ] 生命周期历史正确展示
- [ ] 测试通过

---

### Task T048: RED - AssetCreatePage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T045

**Objective**: 编写新增资产页面测试

**Target Files**:
- `frontend/src/tests/AssetCreatePage.test.tsx`

**Implementation Steps**:
1. 创建 `AssetCreatePage.test.tsx`
2. 编写测试用例（SCN-004）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetCreatePage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] AssetCreatePage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T049: GREEN - AssetCreatePage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T048

**Objective**: 实现新增资产页面

**Target Files**:
- `frontend/src/pages/assets/AssetCreatePage.tsx`

**Implementation Steps**:
1. 实现 `AssetCreatePage.tsx` - 新增资产页面
2. 实现表单字段（类型、品牌、型号、序列号、采购信息）
3. 实现表单校验
4. 实现提交功能

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetCreatePage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 新增资产页面正确实现
- [ ] 表单校验正确
- [ ] 测试通过

---

### Task T050: RED - AssetCheckinPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T045

**Objective**: 编写资产入库页面测试

**Target Files**:
- `frontend/src/tests/AssetCheckinPage.test.tsx`

**Implementation Steps**:
1. 创建 `AssetCheckinPage.test.tsx`
2. 编写测试用例（SCN-007, SCN-008）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetCheckinPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] AssetCheckinPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T051: GREEN - AssetCheckinPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T050

**Objective**: 实现资产入库页面

**Target Files**:
- `frontend/src/pages/assets/AssetCheckinPage.tsx`

**Implementation Steps**:
1. 实现 `AssetCheckinPage.tsx` - 资产入库页面
2. 实现验收表单（通过/不通过）
3. 实现验收说明
4. 实现提交功能

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetCheckinPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 资产入库页面正确实现
- [ ] 验收表单正确
- [ ] 测试通过

---

### Task T052: RED - BorrowRequestListPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T039

**Objective**: 编写借用申请列表页面测试

**Target Files**:
- `frontend/src/tests/BorrowRequestListPage.test.tsx`

**Implementation Steps**:
1. 创建 `BorrowRequestListPage.test.tsx`
2. 编写测试用例
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/BorrowRequestListPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] BorrowRequestListPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T053: GREEN - BorrowRequestListPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T052

**Objective**: 实现借用申请列表页面

**Target Files**:
- `frontend/src/pages/borrow/BorrowRequestListPage.tsx`
- `frontend/src/api/borrowRequests.ts`

**Implementation Steps**:
1. 创建 `api/borrowRequests.ts` - 借用申请 API
2. 实现 `BorrowRequestListPage.tsx` - 借用申请列表页面
3. 实现状态筛选
4. 实现分页

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/BorrowRequestListPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 借用申请列表页面正确实现
- [ ] 筛选和分页正确
- [ ] 测试通过

---

### Task T054: RED - BorrowRequestCreatePage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T053

**Objective**: 编写新建借用申请页面测试

**Target Files**:
- `frontend/src/tests/BorrowRequestCreatePage.test.tsx`

**Implementation Steps**:
1. 创建 `BorrowRequestCreatePage.test.tsx`
2. 编写测试用例（SCN-009）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/BorrowRequestCreatePage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] BorrowRequestCreatePage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T055: GREEN - BorrowRequestCreatePage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T054

**Objective**: 实现新建借用申请页面

**Target Files**:
- `frontend/src/pages/borrow/BorrowRequestCreatePage.tsx`

**Implementation Steps**:
1. 实现 `BorrowRequestCreatePage.tsx` - 新建借用申请页面
2. 实现资产选择（从 InStock 资产列表选择）
3. 实现借用原因文本框
4. 实现预计归还时间选择器
5. 实现表单校验和提交

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/BorrowRequestCreatePage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 新建借用申请页面正确实现
- [ ] 表单校验正确
- [ ] 测试通过

---

### Task T056: RED - BorrowApprovalPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T053

**Objective**: 编写审批页面测试

**Target Files**:
- `frontend/src/tests/BorrowApprovalPage.test.tsx`

**Implementation Steps**:
1. 创建 `BorrowApprovalPage.test.tsx`
2. 编写测试用例（SCN-010, SCN-011）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/BorrowApprovalPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] BorrowApprovalPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T057: GREEN - BorrowApprovalPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T056

**Objective**: 实现审批页面

**Target Files**:
- `frontend/src/pages/borrow/BorrowApprovalPage.tsx`

**Implementation Steps**:
1. 实现 `BorrowApprovalPage.tsx` - 审批页面
2. 实现待审批列表
3. 实现通过/驳回操作
4. 实现审批历史展示

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/BorrowApprovalPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 审批页面正确实现
- [ ] 通过/驳回功能正确
- [ ] 测试通过

---

### Task T058: RED - ReturnAcceptancePage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T053

**Objective**: 编写归还验收页面测试

**Target Files**:
- `frontend/src/tests/ReturnAcceptancePage.test.tsx`

**Implementation Steps**:
1. 创建 `ReturnAcceptancePage.test.tsx`
2. 编写测试用例（SCN-014, SCN-015, SCN-016）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/ReturnAcceptancePage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] ReturnAcceptancePage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T059: GREEN - ReturnAcceptancePage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T058

**Objective**: 实现归还验收页面

**Target Files**:
- `frontend/src/pages/borrow/ReturnAcceptancePage.tsx`

**Implementation Steps**:
1. 实现 `ReturnAcceptancePage.tsx` - 归还验收页面
2. 实现待归还列表
3. 实现验收结果选择（正常/损坏/缺失/丢失）
4. 实现验收说明
5. 实现提交功能

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/ReturnAcceptancePage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 归还验收页面正确实现
- [ ] 验收结果选择正确
- [ ] 测试通过

---

### Task T060: RED - AuditLogPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T039

**Objective**: 编写审计日志页面测试

**Target Files**:
- `frontend/src/tests/AuditLogPage.test.tsx`

**Implementation Steps**:
1. 创建 `AuditLogPage.test.tsx`
2. 编写测试用例（SCN-023）
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AuditLogPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] AuditLogPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T061: GREEN - AuditLogPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T060

**Objective**: 实现审计日志页面

**Target Files**:
- `frontend/src/pages/audit/AuditLogPage.tsx`
- `frontend/src/api/auditLogs.ts`

**Implementation Steps**:
1. 创建 `api/auditLogs.ts` - 审计日志 API
2. 实现 `AuditLogPage.tsx` - 审计日志页面
3. 实现多条件筛选
4. 实现分页表格
5. 实现详情弹窗

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AuditLogPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 审计日志页面正确实现
- [ ] 多条件筛选正确
- [ ] 测试通过

---

### Task T062: RED - AssetReportPage 测试

**Task Kind**: RED
**Priority**: P1
**Parallel**: No
**Depends On**: T061

**Objective**: 编写报表页面测试

**Target Files**:
- `frontend/src/tests/AssetReportPage.test.tsx`

**Implementation Steps**:
1. 创建 `AssetReportPage.test.tsx`
2. 编写测试用例
3. 确认测试运行失败

**Red Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetReportPage.test.tsx`
- 确认测试失败

**Done Criteria**:
- [ ] AssetReportPage 测试存在且可运行
- [ ] 测试按预期失败

---

### Task T063: GREEN - AssetReportPage 实现

**Task Kind**: GREEN
**Priority**: P1
**Parallel**: No
**Depends On**: T062

**Objective**: 实现报表页面

**Target Files**:
- `frontend/src/pages/reports/AssetReportPage.tsx`

**Implementation Steps**:
1. 实现 `AssetReportPage.tsx` - 报表页面
2. 实现资产状态分布图表（饼图）
3. 实现部门资产占比图表（柱状图）
4. 实现利用率和超期率指标

**Green Verification**:
- 运行 `cd frontend && npm test -- --run src/tests/AssetReportPage.test.tsx`
- 确认测试通过

**Done Criteria**:
- [ ] 报表页面正确实现
- [ ] 图表正确显示
- [ ] 测试通过

---

### Task T064: UserListPage 用户列表页

**Task Kind**: SETUP
**Priority**: P2
**Parallel**: No
**Depends On**: T039

**Objective**: 实现用户管理页面

**Target Files**:
- `frontend/src/pages/users/UserListPage.tsx`
- `frontend/src/api/users.ts`

**Implementation Steps**:
1. 创建 `api/users.ts` - 用户 API
2. 实现 `UserListPage.tsx` - 用户列表页面
3. 实现用户表格
4. 实现状态管理

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] 用户列表页面正确实现
- [ ] 可正常构建

---

### Task T065: RoleListPage 角色列表页

**Task Kind**: SETUP
**Priority**: P2
**Parallel**: No
**Depends On**: T039

**Objective**: 实现角色管理页面

**Target Files**:
- `frontend/src/pages/roles/RoleListPage.tsx`
- `frontend/src/api/roles.ts`

**Implementation Steps**:
1. 创建 `api/roles.ts` - 角色 API
2. 实现 `RoleListPage.tsx` - 角色列表页面
3. 实现角色表格
4. 实现权限展示

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认无错误

**Done Criteria**:
- [ ] 角色列表页面正确实现
- [ ] 可正常构建

---

### Task T066: npm install && npm run build

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T043, T051, T055, T057, T059, T061, T063, T064, T065

**Objective**: 验证前端项目可构建

**Target Files**: (none - 验证任务)

**Implementation Steps**:
1. 运行 `cd frontend && npm install`
2. 运行 `cd frontend && npm run build`
3. 确认无错误

**Verification**:
- 运行 `cd frontend && npm run build`
- 确认构建成功

**Done Criteria**:
- [ ] npm install 成功
- [ ] npm run build 成功
- [ ] 无编译错误

---

### Task T067: npm test

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T066

**Objective**: 验证前端测试可运行

**Target Files**: (none - 验证任务)

**Implementation Steps**:
1. 运行 `cd frontend && npm test`
2. 确认测试可执行

**Verification**:
- 运行 `cd frontend && npm test -- --run`
- 确认测试可运行

**Done Criteria**:
- [ ] 测试框架正常运行
- [ ] 测试结果可输出

---

### Task T068: 前端登录调用后端 /api/v1/auth/login

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T041, T066

**Objective**: 验证前后端登录联调

**Target Files**: (none - 联调验证)

**Implementation Steps**:
1. 启动后端 `cd backend && uvicorn app.main:app --reload`
2. 启动前端 `cd frontend && npm run dev`
3. 访问登录页，输入用户名密码
4. 确认登录成功，获取 token

**Verification**:
- 调用 `POST /api/v1/auth/login` 返回 200
- Token 正确返回

**Done Criteria**:
- [ ] 登录 API 正常调用
- [ ] Token 正确保存

---

### Task T069: 资产列表调用 /api/v1/assets

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T045, T066

**Objective**: 验证资产列表联调

**Target Files**: (none - 联调验证)

**Implementation Steps**:
1. 登录后访问资产列表页
2. 确认资产列表正确显示
3. 确认分页正常

**Verification**:
- 调用 `GET /api/v1/assets/` 返回 200
- 数据正确显示

**Done Criteria**:
- [ ] 资产列表 API 正常调用
- [ ] 数据正确显示

---

### Task T070: 借用申请调用 /api/v1/borrow-requests

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T055, T066

**Objective**: 验证借用申请联调

**Target Files**: (none - 联调验证)

**Implementation Steps**:
1. 登录后访问新建借用申请页
2. 填写表单并提交
3. 确认申请创建成功

**Verification**:
- 调用 `POST /api/v1/borrow-requests/` 返回 201
- 申请创建成功

**Done Criteria**:
- [ ] 借用申请 API 正常调用
- [ ] 申请创建成功

---

### Task T071: 审批页面调用 API

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T057, T066

**Objective**: 验证审批页面联调

**Target Files**: (none - 联调验证)

**Implementation Steps**:
1. 登录后访问审批页
2. 确认待审批列表显示
3. 执行审批操作

**Verification**:
- 调用 `GET /api/v1/approvals/pending` 返回 200
- 调用 `POST /api/v1/approvals/approve` 返回 200

**Done Criteria**:
- [ ] 审批 API 正常调用
- [ ] 审批操作成功

---

### Task T072: 归还页面调用 API

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T059, T066

**Objective**: 验证归还页面联调

**Target Files**: (none - 联调验证)

**Implementation Steps**:
1. 登录后访问归还验收页
2. 确认待归还列表显示
3. 执行验收操作

**Verification**:
- 调用 `GET /api/v1/returns/pending` 返回 200
- 调用 `POST /api/v1/returns/accept` 返回 200

**Done Criteria**:
- [ ] 归还 API 正常调用
- [ ] 验收操作成功

---

### Task T073: 报表页面调用 /api/v1/reports/dashboard

**Task Kind**: VERIFY
**Priority**: P0
**Parallel**: No
**Depends On**: T063, T066

**Objective**: 验证报表页面联调

**Target Files**: (none - 联调验证)

**Implementation Steps**:
1. 登录后访问报表页
2. 确认统计数据正确显示
3. 确认图表正确渲染

**Verification**:
- 调用 `GET /api/v1/reports/dashboard` 返回 200
- 统计数据正确

**Done Criteria**:
- [ ] 报表 API 正常调用
- [ ] 统计数据正确显示

---

## 3. Task Summary (任务汇总)

| Phase | 任务数 | 并行任务 |
|-------|--------|----------|
| Phase 1: Backend Infrastructure | 7 | 0 |
| Phase 2: Auth & RBAC | 8 | 0 |
| Phase 3: Asset Registry | 4 | 0 |
| Phase 4: Checkin | 2 | 0 |
| Phase 5: Borrow Request | 2 | 0 |
| Phase 6: Approval | 4 | 0 |
| Phase 7: Return Acceptance | 2 | 0 |
| Phase 8: Audit & Reports | 4 | 0 |
| Phase 9: Frontend Infrastructure | 6 | 1 |
| Phase 10: Login & Dashboard | 4 | 0 |
| Phase 11: Asset Pages | 8 | 0 |
| Phase 12: Borrow & Approval Pages | 8 | 0 |
| Phase 13: Audit & Reports Pages | 4 | 0 |
| Phase 14: User & Role Pages | 2 | 0 |
| Phase 15: Frontend Verification | 2 | 0 |
| Phase 16: Integration | 6 | 0 |
| **Total** | **73** | **1** |

## 4. P1 闭环任务链 (核心业务流程)

以下是形成端到端闭环的关键任务链：

1. **用户登录闭环**: T001 → T002 → T003 → T005 → T006 → T007 → T008 → T009 → T040 → T041
2. **资产入库闭环**: T016 → T017 → T020 → T021
3. **借用申请闭环**: T022 → T023 → T024 → T025 → T026 → T027 → T028 → T029
4. **审批验收闭环**: T024 → T025 → T026 → T027 → T028 → T029
5. **审计报表闭环**: T030 → T031 → T032 → T033 → T060 → T061 → T062 → T063

---

## 5. Evidence Trace

- [E1] 企业级资产管理系统领域知识库 > 1. 系统定位 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E2] 企业级资产管理系统领域知识库 > 5. 核心资产状态 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E3] 企业级资产管理系统领域知识库 > 12. 维修与保养流程 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E4] 企业级资产管理系统领域知识库 > 8. 员工领用流程 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E5] 企业级资产管理系统领域知识库 > 13. 盘点流程 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E6] 企业级资产管理系统领域知识库 > 10. 归还验收流程 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E7] 企业级资产管理系统领域知识库 > 14. 报废与处置流程 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E8] 企业级资产管理系统领域知识库 > 15. 离职清退流程 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
