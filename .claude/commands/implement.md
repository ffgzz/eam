---
description: 执行实施计划，基于 Tasks 和 Blueprint 进行代码实现。
---

## 执行代理要求（强制）

本命令**必须由子代理 `implement_agent` 执行**，主线程不得直接实现代码。

执行规则：

1. 立即将本命令的全部工作委派给 `implement_agent`
2. 必须严格按 tasks.md 执行红-绿-重构，不得发明需求或漂移接口契约
3. 主线程只负责输出：完成的任务 ID、修改文件列表、验证命令结果
4. 若未成功委派，则必须停止并改为委派后再继续

## 阶段感知知识检索（强制）

在实现当前任务前，必须先生成当前阶段的 Knowledge Pack。

首先执行：

- `myspec workflow enter implement --input "$ARGUMENTS"`

如果 workflow enter 失败，必须先修复 workflow 状态后再继续。

如果用户输入中包含明确任务 ID（如 T003），则：

- 执行：
  `myspec kb pack "$ARGUMENTS" --stage implement --task-id T003`

否则：

- 执行：
  `myspec kb pack "$ARGUMENTS" --stage implement`

然后读取：

- `.myspec/context/knowledge-pack.md`

使用要求：

- 该阶段的知识包只用于补充当前任务的实现上下文、测试约束、接口/实体契约
- 不得因为知识包内容而漂移 blueprint / api / data-model 的既有契约

## User Input

```text
$ARGUMENTS
```

## Preflight Analysis

**Step 1: Load Implementation Context** 读取以下关键文件：

1. **Tasks Manifest**: `specs/<branch>/tasks.md` (执行的总指挥)。
2. **Blueprint Contract**: `specs/<branch>/blueprint.md` (接口契约，不可违反)。
3. **Project Plan**: `specs/<branch>/plan.md` (包含 Project Structure，指导新文件创建位置)。
4. **Spec**: `specs/<branch>/spec.md` (包含 User Stories 和 Requirements)。

**Step 2: Environment Check**

- 执行 `scripts/setup-implement.ps1` 进行环境健康检查。

### 结构化任务与 TDD Evidence（强制）

执行实现任务前必须读取：

- `specs/<branch>/tasks.md`
- `specs/<branch>/tasks.ir.yaml`
- `specs/<branch>/blueprint.ir.yaml`

执行规则：

1. 根据 `tasks.ir.yaml` 确认当前任务 ID、任务类型、依赖、`verification.command`。
2. 如果当前任务是 RED：
   - 只能修改测试文件、测试夹具、测试配置。
   - 运行任务中的 `verification.command`。
   - 结果必须是失败，且失败原因是功能未实现或契约未满足。
   - 完成后可在 `tasks.md` / `tasks.ir.yaml` 中标记 RED 任务完成。
3. 如果当前任务是 GREEN：
   - 必须先运行其 `requires_red_task` 对应的测试命令，确认失败。
   - 编写最小生产代码使测试通过。
   - 运行当前 GREEN 任务 `verification.command`。
   - 通过后必须生成：`.myspec/tdd/<TASK_ID>.yaml`
   - 生成 evidence 后，将 `tasks.ir.yaml` 中当前任务的 `status` 更新为 `completed`，再运行 TDD verifier。
4. 如果当前任务是 REFACTOR：
   - 不允许新增功能。
   - 重构后必须运行 `verification.command` 并通过。
   - 通过后必须生成：`.myspec/tdd/<TASK_ID>.yaml`
   - 生成 evidence 后，将 `tasks.ir.yaml` 中当前任务的 `status` 更新为 `completed`，再运行 TDD verifier。
5. TDD evidence 文件必须包含：
   - `task_id`
   - `task_type`
   - `feature_id`
   - `red.command`
   - `red.status`
   - `red.failed_tests`
   - `green.command`
   - `green.status`
   - `green.passed_tests`
   - `changed_files.test_files`
   - `changed_files.production_files`
6. 完成 GREEN 或 REFACTOR 后必须执行：

   ```bash
   myspec verify tdd
   myspec workflow complete implement
   ```

7. 如果 TDD 验证失败：
   - 不得报告任务完成
   - 必须根据 `.myspec/verification/report.md` 修复 evidence 或实现
8. 如果 workflow 返回 `BLOCKED`，必须读取 `.myspec/workflow/repair-hints.md`，修复后重新执行 `myspec workflow complete implement`。
9. 只有 `myspec verify tdd` 和 `myspec workflow complete implement` 都通过后，才允许在 `tasks.md` 中勾选任务完成，并在最终输出中报告该任务完成。

## Execution Strategy

你将按照 `tasks.md` 定义的 **Phases** 顺序执行（每个Phase需要顺序执行，但每个Phase中的的任务，如果有可并行的任务，则派发多个子代理并行执行这些任务，子代理根据任务类型选择项目下的coder、database-architect、qa-engineer、chart-specialist）。在每个 Phase 内部，遵循以下逻辑：

### 1. Task Analysis & Role Assignment

对于每一个任务，首先判断其性质：

- **Type A: Contract Fulfillment (填空)**
  - **特征**: `Target Files` 指向 Blueprint 中定义和已生成的物理文件（在 `blueprint.md` 中的 **Structure Manifest** 部分）。
  - **策略**: **严格填空**。仅实现逻辑，**严禁修改公共接口签名**。
- **Type B: **
  - **特征**: `Target Files` 指向的文件没有在blueprint中定义和生成的（在 `blueprint.md` 中的 **Structure Manifest** 部分）。
  - **策略**: **自己实现**。
    - **位置**: 必须严格遵循 `plan.md` 中定义的 **Project Structure**以及任务的**Target Files**。

### 2. Parallel Fan-Out (MapReduce)

在每个阶段内对于标记为 `[P]` 的可并行任务，同时派发多个子代理（Sub-Agents）并行执行这些任务，子代理根据任务类型选择。

### 3. Implementation Protocol (TDD Hard Gate)

无论任务类型如何，必须遵守以下硬性规则：

#### Rule 1: One Task at a Time

- 一次只允许实现一个任务
- 如果用户没有明确指定任务 ID，则只执行当前 Phase 中最靠前、且其依赖已完成的 1 个任务
- 禁止“一口气顺手做完多个任务”

#### Rule 2: No Code Before Red

- 对于 `RED` 任务：只能修改测试文件、测试夹具、测试数据或测试配置
- 对于 `GREEN` 任务：在开始修改生产代码之前，必须先运行其依赖的 `RED` 任务中定义的测试命令，并确认测试失败
- 如果没有失败测试，必须立即停止实现，并先补齐/修复 RED 测试

#### Rule 3: Red Evidence is Mandatory

在开始写生产代码前，必须记录：

- 执行的测试命令
- 失败的测试名称/数量
- 失败原因摘要

若没有这些信息，不得进入实现。

#### Rule 4: Green Evidence is Mandatory

实现完成后，必须重新执行同一组测试，并确认通过：

- 只有对应 GREEN Verification 通过，任务才允许标记为完成
- 若 GREEN 测试未通过，不得勾选任务

#### Rule 5: Refactor Cannot Change Behavior

- `REFACTOR` 任务不得新增功能
- 完成后必须重新执行相关测试，确保行为不变

#### Step A: Run RED

- 执行任务卡片中的 `Red Verification` 或其依赖 RED 任务定义的测试命令
- 确认测试失败，且失败原因与“功能未实现/契约未满足”一致

#### Step B: Implement Minimal GREEN

- 仅编写使当前 RED 测试通过所需的最小实现
- 禁止顺手扩展范围
- 禁止修改 blueprint 中已冻结的接口契约

#### Step C: Run GREEN

- 执行 `Green Verification`
- 确认测试通过

#### Step D: Record Evidence

- 在最终输出中必须汇报：
  - RED command
  - RED result
  - GREEN command
  - GREEN result

### 4. Progress Tracking

- 每完成一个任务，立即编辑 `specs/<branch>/tasks.md`，将对应的 `[ ]` 标记为 `[x]`
- 只有在 RED/ GREEN 证据都齐全时，才允许勾选 GREEN 或 REFACTOR 任务
- 若任务未通过 Verification，不得勾选

## Quality Gate (Done Criteria)

在结束本命令前，自查：

- [ ] 所有 Phase 的任务是否都已标记为 `[x]`？
- [ ] **契约一致性**: 确认没有修改 Blueprint 定义的任何核心 Interface/Type 签名。
- [ ] **结构一致性**: 确认新建的文件位置符合 `plan.md` 的目录结构要求。
- [ ] **代码质量**: 所有新代码无 Lint 错误。

## Output

汇报完成的任务数量、更新的 `tasks.ir.yaml` 状态、生成的 TDD evidence 文件、修改文件列表，并提供最终测试报告和 `myspec verify tdd` 摘要。
