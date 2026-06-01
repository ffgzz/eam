# Implementation Tasks: [FEATURE NAME]

**Status**: Draft
**Spec Ref**: `specs/[branch]/spec.md`

> **结构化 IR 同步要求**：本 Markdown 生成后必须同步生成 `specs/[branch]/tasks.ir.yaml`。任务 ID 必须使用 `T001`、`T002` 等稳定格式，任务类型必须明确为 `SETUP / RED / GREEN / REFACTOR / VERIFY`。
> 行为类任务必须拆成 `RED / GREEN / REFACTOR`，并在 `tasks.ir.yaml` 中记录依赖、验证命令、预期结果和 TDD 证据文件。

## 1. Executive Dashboard (任务看板)

> **Legend**: `[P]` = Parallelizable (可并行执行)

### Phase 1: Infrastructure & Setup

- [ ] **T001** [SETUP] Initialize project & dependencies
- [ ] **T002** [SETUP] Configure test runner and fixtures (Depends on: T001)

### Phase 2: User Story 1 (Priority P1)

- [ ] **T003** [RED] Add failing tests for [Story 1 core scenario] (Depends on: T002)
- [ ] **T004** [GREEN] Implement minimal code for [Story 1 core scenario] (Depends on: T003)
- [ ] **T005** [REFACTOR] Refactor [Story 1 core scenario] and keep tests green (Depends on: T004)

### Phase 3: User Story 2 (Priority P1/P2)

- [ ] **T006** [RED] Add failing tests for [Story 2 scenario] (Depends on: T002)
- [ ] **T007** [GREEN] Implement minimal code for [Story 2 scenario] (Depends on: T006)
- [ ] **T008** [REFACTOR] Refactor [Story 2 scenario] and keep tests green (Depends on: T007)

---

## 2. Detailed Task Definitions

### Task T003: [Title]

**Task Kind**: RED  
**Priority**: P1  
**Parallel**: No  
**Depends On**: T002

**Objective**:  
仅编写/修改测试，准确表达目标行为，并让测试可运行且按预期失败。

**Context & References**:

- `specs/[branch]/spec.md`
- `specs/[branch]/blueprint.md`

**Target Files (To Create/Edit)**:

- `tests/[path/to/test_file]`

**Implementation Steps**:

1. [ ] 根据 spec 中对应 Scenario 编写测试
2. [ ] 如果 blueprint 已生成测试骨架，则在骨架基础上补全断言
3. [ ] 确保测试运行时失败原因与“功能尚未实现”一致

**Red Verification**:

- [ ] 运行 `[TEST COMMAND]`
- [ ] 确认新增/修改的测试失败
- [ ] 确认失败原因与预期行为对应，而不是语法错误/环境错误

**Done Criteria**:

- [ ] 存在物理测试文件
- [ ] 测试可运行
- [ ] 测试按预期失败

---

### Task T004: [Title]

**Task Kind**: GREEN  
**Priority**: P1  
**Parallel**: No  
**Depends On**: T003

**Objective**:  
编写最小实现，使 T003 中失败的测试通过。

**Context & References**:

- `specs/[branch]/plan.md`
- `specs/[branch]/blueprint.md`
- `specs/[branch]/tasks.md`

**Target Files**:

- `[Production Code Files]`

**Implementation Steps**:

1. [ ] 仅实现使当前 RED 测试通过所需的最小逻辑
2. [ ] 不额外扩展功能，不修改接口契约
3. [ ] 保持审计/权限/状态机等关键约束生效

**Green Verification**:

- [ ] 运行与 T003 相同的测试命令
- [ ] 确认测试通过
- [ ] 确认未引入新的失败

**Done Criteria**:

- [ ] T003 对应测试通过
- [ ] 代码满足 blueprint 契约
- [ ] 未引入额外行为

---

### Task T005: [Title]

**Task Kind**: REFACTOR  
**Priority**: P1  
**Parallel**: No  
**Depends On**: T004

**Objective**:  
在不改变外部行为的前提下优化代码结构与可读性。

**Context & References**:

- `specs/[branch]/blueprint.md`
- `specs/[branch]/tasks.md`

**Target Files**:

- `[Production/Test Files]`

**Implementation Steps**:

1. [ ] 提炼重复逻辑
2. [ ] 优化命名/结构/注释
3. [ ] 保持所有测试通过

**Green Verification**:

- [ ] 运行相关测试集
- [ ] 确认全部通过

**Done Criteria**:

- [ ] 测试全部保持通过
- [ ] 代码更清晰，无行为变化
