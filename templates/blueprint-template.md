# Blueprint Contract: [FEATURE NAME]

**Status**: Draft
**Plan Ref**: `specs/[branch]/plan.md`

> **结构化 IR 同步要求**：本 Markdown 生成后必须同步生成 `specs/[branch]/blueprint.ir.yaml`，并确保文件、接口、DTO、测试骨架的稳定 ID 与 IR 一致。

## 1. Structure Manifest (文件清单)

> **追踪**: 记录基于 Plan 结构生成的物理文件。
> 每个文件必须使用稳定 ID，例如 `FILE-001`，并同步到 `blueprint.ir.yaml` 的 `files[].id`。

| Category  | File Path                       | Responsibility (Mapped to Plan) |
| :-------- | :------------------------------ | :------------------------------ |
| **Types** | `src/types/user.ts`             | 定义 UserInput 和 User 实体     |
| **API**   | `src/api/user_controller.ts`    | 定义 RESTful 接口签名           |
| **Tests** | `tests/unit/test_user_model.ts` | 对应 User Story 1 的测试桩      |

## 2. Interface Signatures (Snapshot)

> **契约快照**: 在此列出 3-5 个最核心的函数/类签名（无需列出所有，仅供快速Review）。
> 接口签名必须使用稳定 ID，例如 `IFACE-001`，并通过 `api_refs` 引用 `plan.ir.yaml` 中真实存在的 `API-xxx`。

```typescript
// Example Snapshot
interface IUserService {
  register(input: CreateUserDto): Promise<User>;
  // throws DuplicateEmailError
}
```

## 3. Test Scaffolding Plan

> **测试覆盖率映射**: 确保 Spec 中的每个 Scenario 都有归宿。
> 每个测试骨架必须使用稳定 ID，例如 `TEST-001`，并引用 `spec.ir.yaml` 中真实存在的 `SCN-xxx`。

| **User Story** | **Scenario**           | **Mapped Test Function**         |
| -------------- | ---------------------- | -------------------------------- |
| Story 1        | 1.1 Valid Registration | `test_register_success()`        |
| Story 1        | 1.2 Duplicate Email    | `test_register_duplicate_fail()` |

## 4. Verification

> 在进入 Task 阶段前，请确认：

- [ ] `spec.md` 中每个 P1 Scenario 都有对应的物理测试文件
- [ ] 测试文件可被测试框架发现并执行
- [ ] 测试当前按预期失败（红状态）
- [ ] 接口签名完全满足 `api.md` 的输入输出要求
- [ ] 类型定义与 `data-model.md` 一致
- [ ] 代码桩中未包含业务逻辑实现
