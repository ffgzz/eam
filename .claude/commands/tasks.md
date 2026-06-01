---
description: 基于 Blueprint 和全量设计文档，生成一份包含并行策略的原子化任务清单 (tasks.md)。
handoffs:
  - label: 填充实施
    agent: speckit.implement
    prompt: 读取 tasks.md，按顺序或并行执行编码任务
---

## 执行代理要求（强制）

本命令**必须由子代理 `tasks_agent` 执行**，主线程不得直接拆分任务清单。

执行规则：

1. 立即将本命令的全部工作委派给 `tasks_agent`
2. tasks.md 的每个任务必须包含：files/steps/verification/done criteria，并标注依赖与并行性
3. 主线程只负责输出 tasks.md 路径、任务总数、P1 闭环任务集合
4. 若未成功委派，则必须停止并改为委派后再继续

## 阶段感知知识检索（强制）

在拆分 tasks 之前，必须先生成当前阶段的 Knowledge Pack：

- 执行：
  `myspec workflow enter tasks --input "$ARGUMENTS"`

- 如果 workflow enter 失败，必须先修复 workflow 状态后再继续。

- 执行：
  `myspec kb pack --stage tasks`

- 然后读取：
  `.myspec/context/knowledge-pack.md`

使用要求：

- 该阶段的知识包用于补充任务拆分粒度、依赖关系、并行策略与验证方式
- 不得发明 spec / plan / blueprint 中不存在的新需求

## User Input

```text
$ARGUMENTS
```

## 注意事项：

**Dynamic Content Rule (No Copying)**: 模板中的所有文件路径（如 `src/models/user.ts`）、实现步骤和验证命令均为 **格式示例 (Placeholders)**。

- **严禁照抄**: 你必须忽略模板中的具体业务内容。
- **真实生成**: 必须依照当前的项目实际来填充模板的内容。
- **数量动态**: 步骤和检查项等的条目数量应根据任务的实际复杂度决定，不要死板地对应模板中的行数。

## Preflight Analysis (Context Loading)

**Step 1: Load Full Context** 读取当前分支下的所有设计资产，构建完整上下文：

1. **Spec** (`spec.md`): 获取 User Stories 优先级和验收标准。
2. **Plan** (`plan.md`): 获取技术栈、分层架构决策以及项目结构。
3. **Data Model** (`data-model.md`): 获取实体定义。
4. **API** (`api.md`): 获取接口契约。
5. **Quickstart** (`quickstart.md`): 获取启动和测试命令。
6. **Blueprint** (`blueprint.md` & code stubs): 获取已生成的物理代码桩路径。

## Execution Steps

### 1. Initialization

执行脚本 `scripts/setup-tasks.ps1`。

- 该脚本会在 `specs/<branch>/` 下创建 `tasks.md` 模板。

### 2. Dependency & Parallelism Analysis (依赖与并行分析)

在生成任务前，先构建依赖图 (DAG)：

- **依赖原则**:
  - Model (实体) -> Service (逻辑) -> API/UI (表现)。
  - Infrastructure (基础) -> Feature (功能)。
- **并行原则 ([P])**:
  - 如果两个任务修改的是完全不同的文件，且没有逻辑依赖（例如：实现 User 模块 vs 实现 Product 模块），则标记为 **Parallel**。
  - 同一模块的 Unit Test 和 Implementation 往往不能完全并行（通常先 Test 后 Code），但在 TDD 中可视作紧密配合的原子操作。

### 3. Task Generation Strategy

**Strategy Rules (Generation Logic):**

- **Infrastructure First**: 任何 User Story 相关的任务生成前，必须先生成完所有的 **Infrastructure & Setup** 任务。
- **Mandatory TDD Triplet**: 对于任何“新增或修改系统行为”的任务，必须拆分为以下三个连续任务：
  1. **RED Task**：只编写/修改测试，使其能够运行且按预期失败
  2. **GREEN Task**：编写最小实现，使对应 RED Task 中的测试通过
  3. **REFACTOR Task**：在不改变外部行为的前提下整理代码，且所有测试保持通过
- **No Code Before Red**: 如果某项功能没有明确的 RED Task，则不得生成对应的 GREEN Task
- **Dependency Linking**:
  - GREEN Task 必须显式依赖对应的 RED Task
  - REFACTOR Task 必须显式依赖对应的 GREEN Task
- **Scope Rule**:
  - RED Task 只允许修改测试文件、测试夹具、测试数据、测试配置
  - GREEN Task 才允许修改生产代码
  - REFACTOR Task 可以同时调整生产代码和测试代码，但不得新增行为
- **Exception Rule**:
  - 纯环境配置/脚手架任务（例如创建项目、安装依赖、配置测试框架）可以不拆成 RED/GREEN/REFACTOR
  - 但这类任务仍必须包含明确的 Verification

在 `tasks.md` 中按以下结构填充内容：

#### A. Executive Dashboard (看板)

- 生成一个紧凑的任务列表。
- **格式**: `- [ ] [ID] [RED/GREEN/REFACTOR/SETUP] [P] 任务标题 (Depends on: X)`
- **[P] 标记**: 仅当任务可并行时打上 `[P]`
- **Organization Rule (Phased Approach)**:
  - **Phase 1: Infrastructure & Setup**
  - **Phase 2..N: User Story [X]**
  - 每个 User Story Phase 中，必须按 **RED -> GREEN -> REFACTOR** 的顺序组织任务

#### B. Detailed Task Definitions (详情)

为每个任务生成详细卡片，并增加以下字段：

- **Task Kind**: `SETUP / RED / GREEN / REFACTOR`
- **Priority**
- **Parallel**
- **Depends On**
- **Objective**
- **Target Files**
- **Context & References**
- **Implementation Steps**
- **Red Verification**（仅 RED 必填）
- **Green Verification**（GREEN / REFACTOR 必填）
- **Done Criteria**

**关键要求：**

- RED Task 的 Verification 必须是“运行测试并确认失败”
- GREEN Task 的 Verification 必须是“运行同一组测试并确认通过”
- REFACTOR Task 的 Verification 必须是“运行全部相关测试并确认保持通过”

### 4. 生成结构化 Tasks IR（强制）

在 `tasks.md` 生成完成后，必须同步生成机器可读的 Tasks IR，禁止只生成 Markdown。

1. 读取 `templates/ir/tasks-ir-template.yaml`。
2. 基于 `tasks.md` 和 `blueprint.ir.yaml` 生成：
   - `specs/<branch>/tasks.ir.yaml`
3. Tasks IR 必须体现：
   - `phases`
   - `tasks`
   - `dependency_graph`
4. 每个任务必须包含：
   - `id`
   - `type`
   - `phase_ref`
   - `depends_on`
   - `target_files`
   - `verification.command`
   - `verification.expected`
   - `done_criteria`
5. 行为类任务必须使用 TDD 三段式：
   - `RED`
   - `GREEN`
   - `REFACTOR`
6. GREEN 任务必须：
   - `depends_on` 对应 RED 任务
   - `tdd.requires_red_task` 指向对应 RED 任务
7. REFACTOR 任务必须依赖 GREEN 任务。
8. 生成后必须执行：

   ```bash
   myspec ir validate specs/<branch>/tasks.ir.yaml
   myspec verify tasks
   ```

9. 如果任一命令失败，读取 `.myspec/verification/report.md`，修复 `tasks.md` 和 `tasks.ir.yaml`，然后重新运行校验。
10. 校验通过后必须执行：

   ```bash
   myspec workflow complete tasks
   ```

11. 如果 workflow 返回 `BLOCKED`，必须读取 `.myspec/workflow/repair-hints.md`，修复后重新执行 `myspec workflow complete tasks`。
12. 未通过 IR 校验、`myspec verify tasks` 和 `myspec workflow complete tasks` 前，不得报告 tasks 阶段完成，也不得进入下一阶段。

### 5. Quality Gate

- [ ] 是否读取了所有 6 个前置文档？
- [ ] 是否正确识别了可并行的任务并打上了 `[P]` 标记？
- [ ] 任务详情中的 `Target Files` 路径是否准确（优先复用 Blueprint）？
- [ ] 是否包含 `Verification` 步骤（TDD 闭环）？

## Output

汇报生成的 `tasks.md`、`tasks.ir.yaml` 路径、任务总数（含并行任务数）和 `myspec verify tasks` 结果。
