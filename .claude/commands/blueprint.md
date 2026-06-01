---
description: 基于技术方案 (Plan) 生成代码契约，包括类型定义、接口签名和测试骨架（不包含业务逻辑）。
handoffs:
  - label: 任务拆解
    agent: speckit.tasks
    prompt: 基于 blueprint.md 和生成的代码桩进行任务拆解
---

## 执行代理要求（强制）

本命令**必须由子代理 `blueprint_agent` 执行**，主线程不得直接生成蓝图或代码骨架。

执行规则：

1. 立即将本命令的全部工作委派给 `blueprint_agent`
2. 只能生成“代码桩/骨架/接口签名/测试骨架”，禁止实现业务逻辑
3. 主线程只负责输出 blueprint.md 与新增/修改文件清单
4. 若未成功委派，则必须停止并改为委派后再继续

## 阶段感知知识检索（强制）

在生成 blueprint 之前，必须先生成当前阶段的 Knowledge Pack：

- 执行：
  `myspec workflow enter blueprint --input "$ARGUMENTS"`

- 如果 workflow enter 失败，必须先修复 workflow 状态后再继续。

- 执行：
  `myspec kb pack --stage blueprint`

- 然后读取：
  `.myspec/context/knowledge-pack.md`

使用要求：

- 该阶段的知识包用于补充接口签名、模块边界、代码骨架和测试脚手架设计
- 不得擅自修改 plan.md / api.md / data-model.md 已定义的契约

## User Input

```text
$ARGUMENTS
```

## Preflight Analysis

**Step 1: Context Loading** 读取当前分支下的以下关键文件：

1. `plan.md`: **重点提取 Section 6 (Project Structure)** 以及 `Executive Summary` 中的技术栈 (Language/Framework)。
2. `data-model.md`: 用于生成具体的类型定义/数据库模型。
3. `api.md`: 用于生成 API 接口的函数签名。
4. `spec.md`: 用于生成测试用例的名称和 Docstring。

**Step 2: Structure Mapping** 基于 **`plan.md` 定义的项目结构**，规划代码文件的物理路径。

- _例如_: 如果 Plan 中定义了 `src/domain/models/`，那么 Blueprint 生成的实体类型必须放在该目录下。

## Execution Steps

### 1. Initialization

执行脚本 `scripts/setup-blueprint.ps1`。

- 该脚本会创建 `blueprint.md` 模板文件。

### 2. Scaffold Implementation (生成代码桩)

**关键规则：不要实现业务逻辑。只编写接口、类型和签名。**

你需要直接在项目中创建/写入以下**物理代码文件**（不仅仅是 Markdown）：

#### A. Type/Entity Definitions (基于 `data-model.md`)

- 在项目结构的对应位置（如 `types/`, `models/`）创建文件。
- 将 `data-model.md` 中的实体转换为具体语言的代码（TypeScript Interfaces, Python Pydantic Models, Go Structs）。
- 包含完整的字段类型定义和注释。

#### B. API Signatures (基于 `api.md`)

- 在项目结构的对应位置（如 `controllers/`, `api/`）创建文件。
- 定义 Controller 类或路由处理函数。
- **内容要求**:
  - 函数名、参数类型、返回值类型。
  - **Body**: 仅包含 `throw new NotImplementedError()` 或 `pass`。
  - **Docstring**: 引用 `api.md` 中的描述。

#### C. Test Skeletons (基于 `spec.md` Test Contracts)

- 必须为 `spec.md` 中每个 **P1 Scenario** 创建真实的物理测试文件和测试函数
- 如时间允许，P2 也应生成测试骨架；P1 为强制
- 测试文件必须放在 `plan.md` 定义的测试目录中
- 测试必须满足以下要求：

**内容要求**:

1. 测试函数名应能直接映射到对应 Scenario
2. 测试必须可被测试框架发现并执行
3. 测试必须包含清晰的 Given / When / Then 注释或结构
4. 测试初始状态下必须失败，并且失败原因应当是“功能未实现/契约未满足”，而不是语法错误或环境错误
5. 禁止使用 `skip`、`todo`、空测试、永远成功的断言来伪造测试存在

**允许的失败形式**:

- 明确断言当前返回值/状态不符合预期
- 调用尚未实现接口并得到 `NotImplementedError`
- 使用失败断言表达“功能尚未实现”

**不允许的形式**:

- 空测试函数
- `pass`
- `assert true`
- 无意义的占位测试

**输出要求**:

- 在 `blueprint.md` 中记录每个 Scenario 对应的测试文件路径与测试函数名
- 在 Verification 中明确写出如何执行这些测试

### 3. Blueprint Documentation (`blueprint.md`)

读取并填充 `blueprint.md` 模板：

- **Structure Manifest (文件清单)**: 列出你刚刚创建的**所有**文件路径及其职责。
- **Interface Signatures **: 记录核心接口的签名摘要。
- **Test Scaffolding Plan**: 测试覆盖率映射

### 4. 生成结构化 Blueprint IR（强制）

在 `blueprint.md` 和代码骨架生成完成后，必须同步生成机器可读的 Blueprint IR，禁止只生成 Markdown。

1. 读取 `templates/ir/blueprint-ir-template.yaml`。
2. 基于 `blueprint.md`、实际生成的代码骨架、`plan.ir.yaml` 生成：
   - `specs/<branch>/blueprint.ir.yaml`
3. Blueprint IR 必须体现：
   - `project_structure`
   - `files`
   - `interfaces`
   - `dtos`
   - `test_skeletons`
   - `traceability`
4. `files[].path` 必须对应实际生成或计划生成的文件。
5. `interfaces[].api_refs` 必须引用 `plan.ir.yaml` 中真实存在的 API。
6. `test_skeletons[].covers.scenarios` 必须引用 `spec.ir.yaml` 中真实存在的 scenario。
7. 生成后必须执行：

   ```bash
   myspec ir validate specs/<branch>/blueprint.ir.yaml
   myspec verify blueprint
   ```

8. 如果任一命令失败，读取 `.myspec/verification/report.md`，修复 `blueprint.md`、代码骨架和 `blueprint.ir.yaml`，然后重新运行校验。
9. 校验通过后必须执行：

   ```bash
   myspec workflow complete blueprint
   ```

10. 如果 workflow 返回 `BLOCKED`，必须读取 `.myspec/workflow/repair-hints.md`，修复后重新执行 `myspec workflow complete blueprint`。
11. 未通过 IR 校验、`myspec verify blueprint` 和 `myspec workflow complete blueprint` 前，不得报告 blueprint 阶段完成，也不得进入下一阶段。

### 5. Constitution Check (宪法检查)

检查生成的**代码桩**是否符合 `context/constitution.md`：

- 命名规范是否符合宪法要求？
- 是否引入了未被允许的外部依赖？
- 文件路径是否符合 Plan 中的定义？
- 如有冲突，修正代码桩文件，直到通过。

## Quality Checks

- [ ] 所有 `data-model.md` 中的实体是否都已生成对应的代码文件？
- [ ] 所有 `spec.md` 中的 Scenario 是否都有对应的测试函数？
- [ ] **关键检查**: 确认代码文件中**没有**包含具体的业务逻辑实现（只有类型和签名）。
- [ ] 确认生成的文件路径严格遵循了 `plan.md` 的 Section 6。

## Output

汇报生成的文件列表（包括 `blueprint.md`、`blueprint.ir.yaml` 和所有代码桩文件）以及 `myspec verify blueprint` 结果。
