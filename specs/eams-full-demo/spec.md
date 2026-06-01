# Specification: 企业级资产管理系统

**Feature Branch**: `eams-full-demo`
**Created**: 2026-06-01
**Status**: Draft
**Input**: 用户描述: "企业级资产管理系统，包含硬件资产、软件资产、云资产、通用企业资产的全生命周期管理，覆盖采购、入库、领用、借用、归还、维修、盘点、报废、处置、审计报表等业务流程"

> **结构化 IR 同步要求**：本 Markdown 生成后必须同步生成 `specs/eams-full-demo/spec.ir.yaml`，并确保稳定 ID 在 Markdown 与 IR 中一致。

---

## 1. Domain Dictionary (Ubiquitous Language)

> **TDD 基础**: 在此定义的 Code Term 必须在后续的代码实现和测试脚本中严格遵守。
> **ID 要求**: 领域术语、实体、规则、用户故事、场景和证据必须使用稳定 ID，例如 `TERM-001`、`ENT-001`、`RULE-001`、`UC-001`、`SCN-001`、`E1`。

| Business Concept (业务概念) | Code Term (代码命名) | Definition (定义) |
| :-------------------------- | :------------------- | :---------------- |
| 企业资产管理系统 | `EAMS` | 统一管理企业硬件资产、软件资产、云资源、办公设备、生产设备的全生命周期信息系统，同时具备 EAM 和 ITAM 能力 [E1] |
| 资产编号 | `assetTag` | 在组织内唯一标识每项资产的编号，不可复用 |
| 序列号 | `serialNumber` | 硬件资产的全局唯一序列号 |
| 资产状态 | `assetStatus` | 资产当前所处业务状态，影响可用性和操作权限 |
| 入库 | `stockIn()` | 将验收通过的资产登记进入资产台账的动作，资产状态变为 InStock |
| 出库 | `stockOut()` | 将资产从 InStock 状态变为 Borrowed 或 InUse 的动作 |
| 领用 | `assign()` | 将资产长期分配给员工或部门使用，状态变为 InUse |
| 借用 | `borrow()` | 将资产临时借出，状态变为 Borrowed，必须填写预计归还时间 |
| 归还 | `return()` | 借用人将资产返还，必须经过验收流程 |
| 验收 | `accept()` | 资产管理员对归还资产进行检查，确定验收结果（正常/损坏/缺失/丢失） |
| 维修 | `repair()` | 资产送修处理，状态变为 UnderMaintenance |
| 盘点 | `inventory()` | 定期验证资产存在性、位置、状态与台账一致性的工作 |
| 报废 | `retire()` | 资产退出使用的审批流程，状态变为 Retired |
| 处置 | `dispose()` | 报废资产的实际销毁、回收或转卖，状态变为 Disposed（终态） |
| 调拨 | `transfer()` | 资产跨部门、跨仓库、跨地点的转移，状态变为 InTransit |
| 审计日志 | `auditLog` | 记录所有关键业务操作的结构化数据，不可被普通角色删除 |
| 角色 | `role` | 定义用户权限边界的业务概念 |
| 部门经理 | `DeptManager` | 审批本部门员工提交的借用、领用、归还异常、维修等申请 |
| 资产管理员 | `AssetAdmin` | 负责资产入库、分配、借用出库、归还验收、状态变更、维修登记、盘点执行、报废发起 |
| 普通员工 | `Employee` | 可查看自己名下资产，提交借用申请、报修申请、归还申请 |
| 审计员 | `Auditor` | 拥有只读权限，可查看资产台账、操作记录、审批记录、报表和审计日志 |
| 采购人员 | `Procurement` | 负责采购申请、采购订单、供应商、合同、到货登记 |
| 财务人员 | `Finance` | 负责资产折旧、净值、成本中心、财务对账、报废财务复核 |
| 安全管理员 | `SecurityOfficer` | 负责涉密资产、数据擦除、隔离状态、安全审计 |
| 系统管理员 | `SystemAdmin` | 负责组织、角色、权限、字典、流程配置和系统参数管理 |
| 借用申请 | `BorrowRequest` | 员工发起借用资产的申请单，包含借用原因、资产类型、预计归还时间 |
| 审批链 | `approvalChain` | 借用申请需要部门经理和资产管理员双层审批的业务规则 |
| 职责分离 | `SoD` | Separation of Duties，防止同一角色完成相互冲突的任务 |

---

## 1.5 领域证据摘要（来自知识库）

> 说明：本章节必须先写，再写用户故事与需求。每条要点必须引用知识库证据 [E1]~[E8]。

- [E1] 系统定位：企业级资产管理系统同时具备 EAM 和 ITAM 能力，统一管理硬件资产、软件资产、云资源、办公设备、生产设备，实现资产全生命周期可见、可控、可追溯 [E1]
- [E5] 权限与职责分离：RBAC 模型 + 关键 SoD 规则——申请人与审批人不能是同一人；借用申请至少需要部门经理审批和资产管理员确认；报废必须经过资产管理员发起和财务复核；审计员只能只读 [E5]
- [E6] 资产台账管理：每个资产必须有唯一 assetTag（在组织内唯一）和 serialNumber（硬件全局唯一）；资产编号在报废后不可复用；资产台账必须支持生命周期历史和操作日志查询 [E6]
- [E5] 借用双层审批链：员工提交借用申请 → 部门经理审批业务必要性 → 资产管理员审批库存可用性 → 审批通过后出库，状态变为 Borrowed；超期必须记录并通知 [E5]
- [E5] 归还验收规则：正常归还后资产回到 InStock；损坏归还进入 UnderMaintenance；丢失归还进入 Lost 流程；未验收资产不能直接回到 InStock [E5]
- [E6] 状态转换约束：只有 InStock 状态资产允许借用或领用；UnderMaintenance、Quarantined、Retired、Disposed、Lost、Stolen 状态禁止借用；Disposed 是终态不允许恢复 [E6]
- [E5] 审计日志全覆盖：资产创建、修改、入库、出库、借用申请、审批、归还、维修、盘点、报废、处置、权限变更、导出等操作必须记录审计日志；审计日志不可被普通用户删除 [E5]
- [E3] 性能要求：支持至少 10000 条资产记录的查询与管理；资产列表应支持分页、筛选和排序；常用查询应在可接受时间内返回 [E3]

---

## 2. User Stories & Acceptance Scenarios (Test Contracts)

### User Story 1 - 资产登录与权限控制 (Priority: P1)

**Stable ID**: `UC-001`

**As a** 系统用户（Employee / DeptManager / AssetAdmin / Procurement / Finance / SecurityOfficer / Auditor / SystemAdmin）
**I want to** 通过用户名密码登录系统并根据角色获得相应权限
**So that** 我能够访问被授权的功能和数据，同时系统确保数据安全

**Why this priority**: 登录与权限是所有业务操作的基础，如果不先实现权限控制，则无法保证后续业务数据的安全性和职责分离。

**Domain Evidence (领域证据引用)**: RBAC 权限模型校验 [E5]

#### Scenario 1.1: 员工成功登录并只能看到自己名下的资产

> **Stable ID**: `SCN-001`
> **Test Type**: `E2E`
> **Tags**: `@core`, `@happy-path`

* **Given** 系统存在用户 "张三"（Employee），其名下有 2 台笔记本
* **And** "张三" 属于 "研发部" 部门
* **When** "张三" 使用正确用户名密码登录系统
* **Then** 系统返回有效 Token
* **And** "张三" 只能看到自己名下的 2 台笔记本
* **And** "张三" 无法看到其他部门或其他人的资产

---

#### Scenario 1.2: 无效凭证登录失败

> **Stable ID**: `SCN-002`
> **Test Type**: `Integration`
> **Tags**: `@error-handling`, `@security`

* **Given** 系统存在用户 "张三"
* **When** "张三" 使用错误密码尝试登录
* **Then** 系统返回 401 Unauthorized
* **And** 登录失败提示 "用户名或密码错误"

---

#### Scenario 1.3: 审计员只有只读权限

> **Stable ID**: `SCN-003`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@security`

* **Given** 系统存在审计员 "李四"（Auditor）
* **When** "李四" 尝试创建资产
* **Then** 系统返回 403 Forbidden
* **And** 审计日志记录此次越权尝试

---

### User Story 2 - 资产台账管理 (Priority: P1)

**Stable ID**: `UC-002`

**As a** AssetAdmin
**I want to** 对资产台账进行新增、编辑、查询、批量导入和导出操作
**So that** 我能够维护完整的资产信息并支持日常资产管理工作

**Why this priority**: 资产台账是系统核心数据基础，所有业务流程都依赖准确的台账数据。

**Domain Evidence (领域证据引用)**: 资产台账功能 [E6]

#### Scenario 2.1: 新增资产并生成唯一编号

> **Stable ID**: `SCN-004`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** AssetAdmin 登录系统
* **When** AssetAdmin 新增一台笔记本，填写品牌、型号、序列号、采购信息
* **Then** 系统生成唯一的 assetTag
* **And** 资产状态为 Planned（初始状态）
* **And** 审计日志记录资产创建

---

#### Scenario 2.2: 多条件查询资产

> **Stable ID**: `SCN-005`
> **Test Type**: `Unit`
> **Tags**: `@core`

* **Given** 系统存在多条资产记录（不同类型、部门、状态）
* **When** 用户按 "类型=笔记本，状态=InStock，部门=研发部" 组合查询
* **Then** 返回符合所有条件的资产列表
* **And** 支持分页，每页 20 条

---

#### Scenario 2.3: 查看资产详情和生命周期历史

> **Stable ID**: `SCN-006`
> **Test Type**: `Integration`
> **Tags**: `@core`

* **Given** 系统存在资产 "ASSET-001"
* **And** 该资产经历过入库、领用、归还等操作
* **When** 用户查看 "ASSET-001" 详情
* **Then** 显示资产基础信息、当前状态、当前责任人
* **And** 显示完整的生命周期历史时间线

---

### User Story 3 - 采购与入库流程 (Priority: P1)

**Stable ID**: `UC-003`

**As a** AssetAdmin
**I want to** 执行采购到货登记、验收、生成资产编号并将资产入库
**So that** 新采购的资产能够进入企业资产台账并标记为在库可用

**Why this priority**: 入库是资产进入企业管理的入口，是后续所有业务流程的起点。

**Domain Evidence (领域证据引用)**: 入库规则 [E6]

#### Scenario 3.1: 验收通过后资产入库

> **Stable ID**: `SCN-007`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 采购订单 "PO-001" 对应的设备已到货
* **And** AssetAdmin 执行到货登记
* **When** AssetAdmin 对设备进行验收，填写验收结果为"通过"
* **Then** 系统生成唯一 assetTag
* **And** 资产状态变为 InStock
* **And** 审计日志记录入库操作

---

#### Scenario 3.2: 验收不通过不入库

> **Stable ID**: `SCN-008`
> **Test Type**: `Integration`
> **Tags**: `@error-handling`

* **Given** 采购订单 "PO-001" 对应的设备已到货
* **When** AssetAdmin 对设备进行验收，填写验收结果为"不通过"
* **Then** 资产状态保持 Received
* **And** 系统提示验收失败原因
* **And** 审计日志记录验收不通过

---

### User Story 4 - 借用申请与审批 (Priority: P1)

**Stable ID**: `UC-004`

**As a** Employee
**I want to** 提交资产借用申请，包含借用原因、资产类型、预计归还时间
**So that** 我能够临时使用企业资产

**Why this priority**: 借用是资产使用频率最高的流程之一，必须形成完整的申请-审批-出库闭环。

**Domain Evidence (领域证据引用)**: 借用双层审批链 [E5]

#### Scenario 4.1: 员工提交借用申请

> **Stable ID**: `SCN-009`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 员工 "张三" 登录系统
* **And** 存在状态为 InStock 的笔记本资产
* **When** "张三" 提交借用申请，选择资产，填写借用原因和预计归还时间（3天后）
* **Then** 系统创建 BorrowRequest，状态为 Pending
* **And** 申请进入待审批列表

---

#### Scenario 4.2: 部门经理审批通过

> **Stable ID**: `SCN-010`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 存在待审批借用申请 "BR-001"（由本部门员工张三提交）
* **And** 部门经理 "王五" 登录系统
* **When** "王五" 审批通过 "BR-001"
* **Then** BorrowRequest 状态变为 DeptManagerApproved
* **And** 申请进入 AssetAdmin 审批环节

---

#### Scenario 4.3: 资产管理员审批通过并出库

> **Stable ID**: `SCN-011`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 借用申请 "BR-001" 部门经理已审批通过
* **And** AssetAdmin 登录系统
* **When** AssetAdmin 审批通过 "BR-001"
* **Then** 资产状态从 InStock 变为 Borrowed
* **And** BorrowRequest 状态变为 Approved
* **And** 审计日志记录出库操作

---

#### Scenario 4.4: 申请人不能审批自己的申请（SoD）

> **Stable ID**: `SCN-012`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@security`, `@error-handling`

* **Given** 员工 "张三" 提交了借用申请 "BR-001"
* **When** "张三" 尝试审批自己的申请
* **Then** 系统返回 403 Forbidden
* **And** 审计日志记录此次 SoD 违规尝试

---

#### Scenario 4.5: 借用超期提醒

> **Stable ID**: `SCN-013`
> **Test Type**: `Integration`
> **Tags**: `@performance`

* **Given** 借用申请 "BR-001" 预计归还时间为 2026-06-04
* **When** 系统时间为 2026-06-01（到期前3天）
* **Then** 系统发送站内通知给借用人 "张三"
* **And** 提醒内容包含借用资产信息和到期时间

---

### User Story 5 - 归还验收 (Priority: P1)

**Stable ID**: `UC-005`

**As a** AssetAdmin
**I want to** 对归还资产进行验收，确定验收结果（正常/损坏/缺失/丢失）
**So that** 资产能够正确回到可用状态或进入异常处理流程

**Why this priority**: 归还验收是结束借用流程的关键步骤，必须正确处理不同验收结果。

**Domain Evidence (领域证据引用)**: 归还验收规则 [E5]

#### Scenario 5.1: 正常归还验收

> **Stable ID**: `SCN-014`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 借用申请 "BR-001" 状态为 Approved，借用人 "张三" 申请归还
* **And** AssetAdmin 登录系统
* **When** AssetAdmin 进行归还验收，选择验收结果为"正常"
* **Then** 资产状态从 Borrowed 变为 InStock
* **And** BorrowRequest 状态变为 Closed
* **And** 审计日志记录归还验收

---

#### Scenario 5.2: 损坏归还进入维修

> **Stable ID**: `SCN-015`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@error-handling`

* **Given** 借用申请 "BR-001" 借用人 "张三" 申请归还
* **When** AssetAdmin 进行归还验收，选择验收结果为"损坏"
* **And** 填写损坏说明
* **Then** 资产状态从 Borrowed 变为 UnderMaintenance
* **And** 系统创建维修工单
* **And** 审计日志记录损坏归还

---

#### Scenario 5.3: 缺失归还进入丢失流程

> **Stable ID**: `SCN-016`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@error-handling`

* **Given** 借用人 "张三" 无法归还资产
* **When** AssetAdmin 进行归还验收，选择验收结果为"缺失"
* **Then** 资产状态变为 Lost
* **And** 系统通知 SecurityOfficer 和部门经理
* **And** 审计日志记录缺失处理

---

### User Story 6 - 维修管理 (Priority: P2)

**Stable ID**: `UC-006`

**As a** AssetAdmin
**I want to** 登记资产维修、处理维修工单、记录维修结果
**So that** 维修中资产能够被正确跟踪和管理

**Why this priority**: 维修是资产使用中可能出现的需求，但不影响核心闭环，属于 P2。

**Domain Evidence (领域证据引用)**: 维修规则 [E5]

#### Scenario 6.1: 资产送修

> **Stable ID**: `SCN-017`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 资产 "ASSET-001" 状态为 InUse，借用人发现故障
* **When** 员工或 AssetAdmin 发起维修申请
* **Then** 系统创建维修工单
* **And** 资产状态变为 UnderMaintenance
* **And** 审计日志记录维修开始

---

#### Scenario 6.2: 维修完成资产恢复

> **Stable ID**: `SCN-018`
> **Test Type**: `Integration`
> **Tags**: `@core`

* **Given** 维修工单 "RO-001" 对应资产处于 UnderMaintenance 状态
* **When** 维修人员完成维修并验收通过
* **Then** 资产状态变为 InStock
* **And** 维修工单状态变为 Closed
* **And** 审计日志记录维修完成

---

### User Story 7 - 盘点任务 (Priority: P2)

**Stable ID**: `UC-007`

**As a** AssetAdmin
**I want to** 创建盘点任务，按部门/地点/类型盘点并处理异常差异
**So that** 确保资产台账与实际资产一致

**Why this priority**: 盘点是保证资产数据准确性的重要手段，但属于定期工作，不影响核心业务流程。

**Domain Evidence (领域证据引用)**: 盘点规则 [E6]

#### Scenario 7.1: 创建并执行盘点任务

> **Stable ID**: `SCN-019`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** AssetAdmin 登录系统
* **When** AssetAdmin 创建盘点任务，选择盘点范围为"研发部笔记本"
* **Then** 系统生成盘点任务 "INV-001"
* **And** 盘点人员对资产逐一确认
* **And** 系统生成盘点结果（正常/缺失/多出/位置不一致）

---

#### Scenario 7.2: 盘点发现缺失资产

> **Stable ID**: `SCN-020`
> **Test Type**: `Integration`
> **Tags**: `@error-handling`

* **Given** 盘点任务 "INV-001" 执行中
* **When** 盘点人员发现资产 "ASSET-001" 实际不存在
* **Then** 盘点结果标记为"缺失"
* **And** 资产状态变为 Lost
* **And** 系统通知 SecurityOfficer

---

### User Story 8 - 报废与处置 (Priority: P2)

**Stable ID**: `UC-008`

**As a** AssetAdmin
**I want to** 发起报废申请，经过审批和财务复核后执行处置
**So that** 老化或损坏的资产能够合法退出使用

**Why this priority**: 报废涉及资产退出，需要多重审批，属于 P2 流程。

**Domain Evidence (领域证据引用)**: 报废规则 [E5]

#### Scenario 8.1: 报废申请与审批

> **Stable ID**: `SCN-021`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 资产 "ASSET-001" 状态为 InStock，AssetAdmin 发起报废申请
* **When** 部门经理审批通过
* **And** 财务人员复核资产净值
* **Then** 资产状态变为 Retired
* **And** 审计日志记录报废审批

---

#### Scenario 8.2: 处置完成进入终态

> **Stable ID**: `SCN-022`
> **Test Type**: `Integration`
> **Tags**: `@core`

* **Given** 资产 "ASSET-001" 状态为 Retired，执行了数据擦除
* **When** AssetAdmin 执行处置（销毁/回收/转卖）
* **Then** 资产状态变为 Disposed（终态）
* **And** 系统保存处置凭证
* **And** 审计日志记录处置完成

---

### User Story 9 - 审计日志 (Priority: P1)

**Stable ID**: `UC-009`

**As a** Auditor / SystemAdmin
**I want to** 查询和查看所有关键操作的审计日志
**So that** 我能够进行合规审计和问题追溯

**Why this priority**: 审计日志是合规要求的基础，所有关键操作必须可追溯。

**Domain Evidence (领域证据引用)**: 审计日志全覆盖 [E5]

#### Scenario 9.1: 按条件查询审计日志

> **Stable ID**: `SCN-023`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** Auditor 登录系统
* **When** Auditor 按"操作人=张三，时间范围=2026-06-01 至 2026-06-30"查询审计日志
* **Then** 返回符合条件的所有审计记录
* **And** 每条记录包含操作人、时间、对象类型、对象ID、动作、变更前后数据

---

### User Story 10 - 报表统计 (Priority: P1)

**Stable ID**: `UC-010`

**As a** DeptManager / AssetAdmin / Finance
**I want to** 查看资产统计报表，包括资产总量、状态分布、部门占比等
**So that** 我能够了解资产整体状况并支持决策

**Why this priority**: 报表是管理层了解资产状况的主要途径，基础报表属于 P1。

**Domain Evidence (领域证据引用)**: 报表与指标 [E3]

#### Scenario 10.1: 查看 Dashboard 首页统计

> **Stable ID**: `SCN-024`
> **Test Type**: `E2E`
> **Tags**: `@core`, `@happy-path`

* **Given** AssetAdmin 登录系统
* **When** AssetAdmin 访问 Dashboard 首页
* **Then** 显示资产总数卡片
* **And** 显示在库数量卡片
* **And** 显示借用中数量卡片
* **And** 显示维修中数量卡片
* **And** 显示超期借用数量卡片
* **And** 显示资产状态分布图表

---

### User Story 11 - 调拨管理 (Priority: P2)

**Stable ID**: `UC-011`

**As a** AssetAdmin
**I want to** 执行跨部门、跨仓库、跨地点的资产调拨
**So that** 资产能够合理流动到需要的部门或地点

**Why this priority**: 调拨是资产日常管理需求，但不影响核心业务流程，属于 P2。

**Domain Evidence (领域证据引用)**: 调拨规则 [E5]

#### Scenario 11.1: 执行资产调拨

> **Stable ID**: `SCN-025`
> **Test Type**: `Integration`
> **Tags**: `@core`, `@happy-path`

* **Given** 资产 "ASSET-001" 状态为 InStock，AssetAdmin 发起调拨到"市场部"
* **When** 调拨申请经过审批
* **Then** 资产状态变为 InTransit
* **And** 到达目标部门后签收
* **And** 资产状态变为 InStock 或 InUse
* **And** 审计日志记录调拨历史

---

### User Story 12 - 软件许可管理 (Priority: P3)

**Stable ID**: `UC-012`

**As a** AssetAdmin
**I want to** 管理软件许可证的台账、分配数量和到期提醒
**So that** 确保软件使用合规且不超授权

**Why this priority**: 软件许可是 ITAM 的重要组成部分，但复杂度较高，属于 P3。

**Domain Evidence (领域证据引用)**: 软件许可管理 [E1]

#### Scenario 12.1: 软件许可分配和超量提醒

> **Stable ID**: `SCN-026`
> **Test Type**: `Integration`
> **Tags**: `@core`

* **Given** 软件许可证 "Office-365" 授权数量为 100，已分配 95
* **When** AssetAdmin 为员工分配第 96 个许可
* **Then** 系统允许分配
* **And** 当分配达到 100 时，系统阻止第 101 个分配
* **And** 当接近到期（30天）时，系统发送到期提醒

---

### User Story 13 - 云资产管理 (Priority: P3)

**Stable ID**: `UC-013`

**As a** AssetAdmin
**I want to** 管理云主机、云数据库、SaaS 订阅等云资产
**So that** 掌握云资源使用状况、成本和责任人

**Why this priority**: 云资产是现代企业 IT 资源的重要组成部分，属于 P3。

**Domain Evidence (领域证据引用)**: 云资产管理 [E8]

#### Scenario 13.1: 云资源闲置识别

> **Stable ID**: `SCN-027`
> **Test Type**: `Integration`
> **Tags**: `@performance`

* **Given** 云主机 "CVM-001" 连续 30 天 CPU 使用率低于 5%
* **When** 系统执行闲置资源扫描
* **Then** 系统标记 "CVM-001" 为闲置风险
* **And** 发送通知给责任人确认是否需要释放

---

### Edge Cases

- **边界情况 1**: 借用申请时资产已被其他人借用
  - 规则：只有 InStock 状态资产允许发起借用 [E6]
  - 处理：系统返回错误 "资产当前不可借用"

- **边界情况 2**: 报废审批时资产已被借用
  - 规则：借用中资产不能直接报废，必须先归还 [E5]
  - 处理：系统返回错误 "请先归还资产再提交报废"

- **边界情况 3**: 重复提交借用申请
  - 规则：同一资产在同一时间只能有一个有效的借用申请
  - 处理：系统返回错误 "该资产已有待审批的借用申请"

- **边界情况 4**: 部门经理试图审批其他部门的申请
  - 规则：部门经理只能审批本部门员工的申请 [E5]
  - 处理：系统返回 403 Forbidden

- **边界情况 5**: 超期后丢失的资产被找回
  - 规则：Lost 状态不能直接恢复为 InStock [E6]
  - 处理：需要经过特殊审批流程，由 SecurityOfficer 确认

- **边界情况 6**: 维修完成后无法修复
  - 规则：无法修复的资产应进入 Retired 流程 [E5]
  - 处理：系统创建报废申请，状态变为 Retired

---

## 3. Functional Requirements (Derived)

### 3.1 用户与角色

* **FR-001**: 系统必须支持用户登录，使用用户名密码认证
* **FR-002**: 系统必须实现 RBAC 权限模型，每个功能操作必须校验用户角色
* **FR-003**: 系统必须支持 8 种角色：Employee、DeptManager、AssetAdmin、Procurement、Finance、SecurityOfficer、Auditor、SystemAdmin
* **FR-004**: 申请人不能审批自己的申请（SoD）
* **FR-005**: 普通员工不能查看其他部门资产详情
* **FR-006**: 审计员只能只读，不能修改任何业务状态

### 3.2 资产台账

* **FR-010**: 每个资产必须有唯一的 assetTag（组织内唯一）
* **FR-011**: 硬件资产必须有 serialNumber（全局唯一）
* **FR-012**: 资产编号在报废后不可复用
* **FR-013**: 系统必须支持资产多条件查询（类型、状态、部门、责任人、地点）
* **FR-014**: 系统必须支持资产批量导入（Excel/CSV）
* **FR-015**: 系统必须支持资产台账导出（Excel）
* **FR-016**: 系统必须记录资产生命周期历史
* **FR-017**: 系统必须记录资产操作日志

### 3.3 采购与入库

* **FR-020**: 支持采购需求管理
* **FR-021**: 支持到货登记
* **FR-022**: 支持验收流程（通过/不通过）
* **FR-023**: 入库后资产状态必须为 InStock
* **FR-024**: 入库必须生成审计日志
* **FR-025**: 未验收资产不得进入 InStock

### 3.4 借用与归还

* **FR-030**: 借用申请必须填写：借用原因、资产类型、预计归还时间
* **FR-031**: 借用申请必须经过部门经理审批和资产管理员审批（双层审批）
* **FR-032**: 审批通过后资产状态变更为 Borrowed 或 InUse
* **FR-033**: 系统必须在借用到期前发送提醒（3天、1天）
* **FR-034**: 系统必须在借用超期后发送升级提醒（超期1天、3天、7天）
* **FR-035**: 归还验收必须支持 4 种结果：正常、损坏、缺失、丢失
* **FR-036**: 正常归还后资产回到 InStock
* **FR-037**: 损坏归还进入维修流程
* **FR-038**: 丢失归还进入 Lost 流程

### 3.5 维修

* **FR-040**: 支持报修登记
* **FR-041**: 维修中资产状态为 UnderMaintenance
* **FR-042**: 维修中资产禁止借用和分配
* **FR-043**: 维修完成后资产回到 InStock 或 InUse
* **FR-044**: 无法维修的资产进入报废流程

### 3.6 盘点

* **FR-050**: 支持创建盘点任务，按部门、地点、类型范围盘点
* **FR-051**: 盘点结果包括：正常、缺失、多出、位置不一致、责任人不一致、状态异常
* **FR-052**: 缺失资产不得直接删除，必须进入异常处理流程

### 3.7 报废与处置

* **FR-060**: 报废必须经过审批和财务复核
* **FR-062**: 处置前必须完成数据擦除（涉密资产）
* **FR-063**: Disposed 是终态，不允许恢复到任何可用状态
* **FR-064**: 处置必须保存处置凭证

### 3.8 审计日志

* **FR-070**: 所有关键操作必须记录审计日志
* **FR-071**: 审计日志内容包括：操作人、时间、对象类型、对象ID、动作、变更前后数据
* **FR-072**: 审计日志不可被普通业务角色删除或修改
* **FR-073**: 支持按操作人、时间、动作、对象类型查询审计日志

### 3.9 报表

* **FR-080**: 资产总量统计
* **FR-081**: 资产状态分布统计
* **FR-082**: 部门资产占比统计
* **FR-083**: 资产利用率统计（使用中资产/可用资产总数）
* **FR-084**: 借用超期率统计（超期记录数/借用记录总数）
* **FR-085**: 维修趋势统计

---

## 4. Non-Functional Requirements (Constraints)

* **NFR-001**: 性能 - 支持至少 10000 条资产记录的查询与管理 [E3]
* **NFR-002**: 性能 - 资产列表应支持分页（默认每页 20 条）、筛选和排序，响应时间 < 2 秒
* **NFR-003**: 安全 - 所有接口必须进行身份认证
* **NFR-004**: 安全 - 关键操作必须进行权限校验，无权限操作返回 403 Forbidden
* **NFR-005**: 安全 - 导出操作必须校验权限并记录审计日志
* **NFR-006**: 可用性 - 核心流程应具备明确错误提示
* **NFR-007**: 可用性 - 批量操作失败时应返回失败原因
* **NFR-008**: 可用性 - 系统应避免重复提交导致重复数据（幂等性）
* **NFR-009**: 可维护性 - 状态机转换必须统一校验，禁止硬编码状态转换逻辑
* **NFR-010**: 合规 - 审计日志不可删除，满足合规要求

---

## 5. Key Entities (include if feature involves data)

* **User (用户)**: `ENT-001` - 包含用户ID、用户名、密码（加密）、姓名、部门、岗位、角色列表
* **Department (部门)**: `ENT-002` - 包含部门ID、部门名称、父部门ID
* **Asset (资产)**: `ENT-003` - 包含assetTag、serialNumber、类型、品牌、型号、采购日期、采购金额、状态、部门ID、责任人ID、地点、保修期限、附件图片
* **BorrowRequest (借用申请)**: `ENT-004` - 包含申请ID、申请人ID、资产ID、借用原因、预计归还时间、状态、审批历史
* **ApprovalRecord (审批记录)**: `ENT-005` - 包含审批ID、申请ID、审批人ID、审批结果、审批意见、审批时间
* **RepairOrder (维修工单)**: `ENT-006` - 包含工单ID、资产ID、报修人ID、故障描述、维修状态、维修结果、维修费用
* **InventoryTask (盘点任务)**: `ENT-007` - 包含任务ID、盘点范围、盘点人员、创建时间、状态、盘点结果
* **RetirementRequest (报废申请)**: `ENT-008` - 包含申请ID、资产ID、申请人ID、报废原因、财务复核状态、处置方式
* **AuditLog (审计日志)**: `ENT-009` - 包含日志ID、操作人ID、操作时间、对象类型、对象ID、动作、变更前后数据、IP地址、用户代理
* **SoftwareLicense (软件许可证)**: `ENT-010` - 包含许可证ID、软件名称、版本、授权数量、已分配数量、授权类型、到期时间
* **CloudResource (云资产)**: `ENT-011` - 包含资源ID、云服务商、资源类型、资源ID、所属项目、成本中心、开通时间、计费方式、状态
* **Notification (通知)**: `ENT-012` - 包含通知ID、接收人ID、标题、内容、类型、已读状态、创建时间

---

## 6. Asset State Machine (资产状态机)

### 6.1 资产状态定义

| 状态码 | 状态名称 | Code Term | 说明 | 终态 |
|--------|----------|-----------|------|------|
| `PLANNED` | 计划采购 | `Planned` | 资产在采购计划中 | N |
| `ORDERED` | 已下单 | `Ordered` | 已向供应商下单 | N |
| `RECEIVED` | 已到货 | `Received` | 设备已到达等待验收 | N |
| `IN_STOCK` | 在库可用 | `InStock` | 验收通过，资产在库，可以借用或领用 | N |
| `RESERVED` | 已预留 | `Reserved` | 已被预留给特定人员或用途 | N |
| `IN_USE` | 使用中 | `InUse` | 已领用给员工或部门长期使用 | N |
| `BORROWED` | 借用中 | `Borrowed` | 临时借出，有预计归还时间 | N |
| `IN_TRANSIT` | 调拨中 | `InTransit` | 正在跨部门或跨地点调拨 | N |
| `UNDER_MAINTENANCE` | 维修中 | `UnderMaintenance` | 正在维修，禁止借用和分配 | N |
| `QUARANTINED` | 隔离中 | `Quarantined` | 因质量问题或安全事件隔离 | N |
| `RETIRED` | 已退役 | `Retired` | 已审批报废，等待处置 | N |
| `DISPOSED` | 已处置 | `Disposed` | 已完成处置（销毁/回收/转卖） | Y |
| `LOST` | 丢失 | `Lost` | 资产丢失，进入异常处理 | N |
| `STOLEN` | 被盗 | `Stolen` | 资产被盗，进入异常处理 | N |

### 6.2 状态转换规则

| 当前状态 | 允许转换到 | 触发动作 | 转换条件 |
|----------|------------|----------|----------|
| `Planned` | `Ordered` | 采购下单 | 采购人员确认订单 |
| `Ordered` | `Received` | 到货登记 | 设备到达 |
| `Received` | `InStock` | 验收通过 | AssetAdmin 确认验收通过 |
| `Received` | `Planned` | 退货 | 验收不通过，退回供应商 |
| `InStock` | `Reserved` | 预留资产 | 预留给特定人员 |
| `InStock` | `InUse` | 领用出库 | 审批通过，执行领用 |
| `InStock` | `Borrowed` | 借用出库 | 借用申请双层审批通过 |
| `InStock` | `InTransit` | 发起调拨 | 调拨申请审批通过 |
| `Reserved` | `InUse` | 预留确认 | 预留人员确认领用 |
| `Reserved` | `InStock` | 释放预留 | 预留超时或取消 |
| `InUse` | `InStock` | 归还验收 | 领用人归还，验收正常 |
| `InUse` | `UnderMaintenance` | 送修 | 资产故障，申请维修 |
| `Borrowed` | `InStock` | 归还验收 | 借用人归还，验收正常 |
| `Borrowed` | `UnderMaintenance` | 送修 | 借用期间故障 |
| `Borrowed` | `Lost` | 确认丢失 | 借用人无法归还，确认丢失 |
| `InTransit` | `InStock` | 调拨签收 | 到达目标仓库 |
| `InTransit` | `InUse` | 调拨签收 | 到达目标部门并领用 |
| `UnderMaintenance` | `InStock` | 维修完成 | 维修验收通过 |
| `UnderMaintenance` | `Quarantined` | 隔离检查 | 发现质量问题 |
| `UnderMaintenance` | `Retired` | 维修报废 | 无法维修，进入报废 |
| `Quarantined` | `InStock` | 解除隔离 | 安全管理员确认解除 |
| `Quarantined` | `Retired` | 强制报废 | 质量问题无法恢复 |
| `Retired` | `Disposed` | 执行处置 | 完成销毁/回收/转卖 |
| `Lost` | `InStock` | 失物找回 | 特殊审批后恢复（需SecurityOfficer确认） |
| `Lost` | `Retired` | 确认丢失 | 确认为永久丢失 |
| `Stolen` | `Retired` | 确认被盗 | 确认资产被盗 |

### 6.3 借用权限规则

**允许借用的状态**: `InStock`

**禁止借用的状态**:
- `Planned` - 计划中，未入库
- `Ordered` - 已下单，未到货
- `Received` - 已到货，未验收
- `Reserved` - 已预留，不是 InStock
- `InUse` - 使用中，已被领用
- `Borrowed` - 借用中，已有借用人
- `InTransit` - 调拨中，资产不在库
- `UnderMaintenance` - 维修中，禁止出库
- `Quarantined` - 隔离中，禁止使用
- `Retired` - 已退役，等待处置
- `Disposed` - 已处置，终态
- `Lost` - 丢失
- `Stolen` - 被盗

### 6.4 终态规则

**终态**: `Disposed`

终态资产不允许恢复到任何可用状态，不允许再进行任何业务操作（除查询和审计）。

---

## 7. 前端页面需求 (Frontend Page Requirements)

> **重要**: 前端页面需求是正式需求，后续 Plan、Blueprint、Tasks 必须覆盖所有页面。

### 7.1 登录页 (`/login`)

* 用户名密码输入框
* 登录按钮
* 登录失败错误提示
* Token 保存到 localStorage
* 登录成功后跳转到 Dashboard

### 7.2 主布局 (`/layout`)

* 左侧导航菜单（根据权限动态显示）
* 顶部用户信息（姓名、角色）
* 退出登录按钮
* 菜单项：
  - 首页 Dashboard
  - 资产台账
  - 入库管理
  - 借用申请
  - 审批管理
  - 归还验收
  - 维修管理（Release 2）
  - 盘点管理（Release 2）
  - 报废处置（Release 2）
  - 审计日志
  - 报表统计
  - 系统管理（仅 SystemAdmin）

### 7.3 Dashboard 首页 (`/`)

* 资产总数卡片（显示数值）
* 在库数量卡片（显示数值）
* 借用中数量卡片（显示数值）
* 维修中数量卡片（显示数值）
* 超期借用数量卡片（显示数值，带警示色）
* 最近审批待办列表（显示前5条）
* 资产状态分布图表（饼图，使用 mock 数据占位）

### 7.4 资产台账页面 (`/assets`)

* 资产列表表格（分页，每页20条）
* 多条件筛选：
  - 资产类型下拉框
  - 资产状态多选
  - 部门下拉框
  - 责任人输入框
  - 资产编号输入框
* 查看详情按钮
* 新增资产按钮
* 编辑资产按钮（操作列）
* 入库操作按钮（操作列，仅 Planned/Received 状态显示）
* 导出按钮（调用导出 API）

### 7.5 资产详情页面 (`/assets/:id`)

* 基础信息区域：
  - 资产编号、序列号、类型、品牌、型号
  - 采购日期、采购金额、保修期限
  - 所属部门、责任人、所在地点
* 当前状态区域（显示状态标签）
* 当前责任人区域
* 生命周期历史时间线
* 审计日志摘要（显示最近10条）
* 编辑按钮（仅 AssetAdmin 可见）

### 7.6 入库页面 (`/stock-in`)

* 资产基础信息录入表单：
  - 资产类型（硬件/软件/云资产/通用）
  - 品牌型号
  - 序列号
  - 供应商
  - 采购金额
  - 保修期限
* 验收结果选择（通过/不通过）
* 验收说明文本框
* 提交入库按钮
* 取消按钮

### 7.7 借用申请页面 (`/borrow/new`)

* 借用资产选择（从 InStock 资产列表选择）
* 借用原因文本框（必填）
* 预计归还时间日期选择器（必填，不能为空）
* 提交申请按钮
* 取消按钮
* 提交后显示"申请已提交，等待审批"

### 7.8 借用审批页面 (`/approvals`)

* 待审批列表表格：
  - 申请人姓名
  - 资产编号
  - 资产名称
  - 借用原因
  - 预计归还时间
  - 申请时间
* 审批操作：
  - 通过按钮
  - 驳回按钮（需填写驳回原因）
* 审批历史区域（显示审批流程状态）

### 7.9 归还验收页面 (`/return`)

* 待归还列表表格：
  - 借用人
  - 资产编号
  - 资产名称
  - 借用时间
  - 预计归还时间
* 验收操作：
  - 验收结果单选（正常/损坏/缺失/丢失）
  - 验收说明文本框
  - 提交验收按钮
* 验收完成后刷新列表

### 7.10 审计日志页面 (`/audit-logs`)

* 日志列表表格：
  - 操作人
  - 操作时间
  - 对象类型
  - 对象ID
  - 动作
* 筛选条件：
  - 操作人下拉框
  - 对象类型下拉框
  - 动作下拉框
  - 时间范围选择器
* 查看详情按钮（弹窗显示变更前后数据）

### 7.11 报表页面 (`/reports`)

* 资产状态分布图表（饼图，mock 数据）
* 部门资产占比图表（柱状图，mock 数据）
* 资产利用率指标（数值卡片，mock 数据）
* 借用超期率指标（数值卡片，mock 数据）
* 时间范围选择器

---

## 8. Success Criteria (Mandatory)

* **SC-001**: 用户能够使用用户名密码成功登录系统，并获得基于角色的菜单和权限
* **SC-002**: AssetAdmin 能够新增资产、执行入库操作，资产状态正确变更为 InStock
* **SC-003**: Employee 能够提交借用申请，借用申请经过 DeptManager 和 AssetAdmin 双层审批后，资产状态正确变更为 Borrowed
* **SC-004**: AssetAdmin 能够对归还资产进行验收，根据验收结果（正常/损坏/缺失/丢失）正确处理状态变更
* **SC-005**: Auditor 能够查询审计日志，查看到所有关键操作的记录
* **SC-006**: Dashboard 能够显示资产统计卡片和图表
* **SC-007**: 系统支持 10000 条资产记录的查询，响应时间 < 2 秒
* **SC-008**: 所有关键操作必须产生审计日志
* **SC-009**: 违反 SoD 规则的操作必须被系统拒绝并记录
* **SC-010**: 禁止借用状态的资产无法发起借用申请

---

## 9. 证据溯源（Evidence Trace）

- [E1] 企业级资产管理系统领域知识库 > 1. 系统定位 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E2] 企业级资产管理系统领域知识库 > 23. 集成能力 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E3] 企业级资产管理系统领域知识库 > 24. 非功能要求 > 性能 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E4] 企业级资产管理系统领域知识库 > 3. 核心角色 > 3.8 SystemAdmin 系统管理员 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E5] 企业级资产管理系统领域知识库 > 4. 权限与职责分离 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E6] 企业级资产管理系统领域知识库 > 6. 资产台账管理 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E7] 企业级资产管理系统领域知识库 > 3. 核心角色 > 3.7 Auditor 审计员 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md
- [E8] 企业级资产管理系统领域知识库 > 2. 资产范围 > 2.3 云资产 — D:/文件/spec实验/test/eams-full-demo/.myspec/kb/raw/default/enterprise-asset-management.md

---

## 10. 假设（不在证据中）

- **假设 1**: 默认使用简单的用户名密码认证，不涉及 SSO/OAuth 等外部认证系统
  - 风险：如果企业需要集成现有 IDM 系统，需要额外开发
  - 影响：Release 3 可扩展外部认证集成

- **假设 2**: 前端使用 React + Ant Design 技术栈
  - 风险：若企业有其他前端技术偏好，需要替换
  - 影响：Blueprint 阶段需要确认技术栈

- **假设 3**: 后端使用 Python FastAPI 框架
  - 风险：若企业有 Java/.NET 技术栈要求，需要替换
  - 影响：Blueprint 阶段需要确认技术栈

- **假设 4**: 数据库使用 SQLite 做开发环境演示，PostgreSQL 做生产环境
  - 风险：SQLite 不适合高并发场景
  - 影响：Release 1 开发阶段使用 SQLite，生产部署使用 PostgreSQL

- **假设 5**: 借用超期提醒通过站内通知实现，暂不实现邮件/短信通知
  - 风险：用户可能不会主动查看站内通知
  - 影响：Release 2 可扩展邮件/短信通知

- **假设 6**: 批量导入使用 Excel 格式，导出使用 Excel 格式
  - 风险：大型组织可能需要 CSV 或 API 导入
  - 影响：Release 2 可扩展 CSV 导入

- **假设 7**: 维修工单由 AssetAdmin 分配给维修人员，暂不实现维修人员池和派工自动化
  - 风险：维修效率依赖人工分配
  - 影响：Release 2 可扩展智能派工

---

## 11. Release 范围定义

### Release 1 - 核心闭环（可运行的前后端）

**后端实现**:
- 用户登录与 RBAC 权限校验
- 资产台账 CRUD
- 采购入库流程
- 借用申请与双层审批
- 归还验收
- 审计日志
- 基础报表 API

**前端实现**:
- 登录页
- 主布局（菜单、用户信息）
- Dashboard 首页
- 资产台账列表与详情
- 新增资产
- 资产入库
- 借用申请
- 审批列表
- 归还验收
- 审计日志
- 报表页面

**测试**:
- 后端 pytest 单元测试和集成测试
- 前端 build 验证（能编译通过）
- 前端基础组件测试

**验收标准**: 前端页面必须调用对应 API，允许先使用 mock 或空数据兜底，但结构必须可运行。

---

### Release 2 - 扩展功能

- 维修工单管理
- 盘点任务管理
- 报废与处置流程
- 资产调拨
- 通知中心（站内通知）
- 批量导入导出

---

### Release 3 - 高级功能

- 软件许可管理
- 云资产管理
- 合同保修管理
- 财务折旧计算
- 外部系统集成（HR、IAM、财务）
- 高级报表与数据可视化
