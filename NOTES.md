# Engineering Notes — AI Agent 3-Week Sprint

## M1 / D1：工具链、依赖边界与 Pydantic v2

### 1. 核心依赖上限选型与理由

| 依赖包                 | 版本范围             | 上限选型依据                                                                                            |
| :--------------------- | :------------------- | :------------------------------------------------------------------------------------------------------ |
| `fastapi`              | `>=0.162.5,<0.163.0` | 0.x 版本次版本可能带破坏性变更，锁定到当前 minor，避免意外升级破坏路由/校验行为                         |
| `pydantic`             | `>=2.14.4,<3.0.0`    | 严格锁定在 v2 大版本内，避免未来 v3 破坏`model_validate` / `ConfigDict` 语义                            |
| `langgraph`            | `>=1.2.25,<2.0.0`    | 锁定 1.x 大版本，保证`StateGraph` 与 Checkpointer API 稳定                                              |
| `psycopg[binary,pool]` | `>=3.3.10,<4.0.0`    | 统一使用 psycopg3 异步驱动与连接池，为 Day 5 pgvector 与 Day 13 AsyncPostgresSaver 复用同一连接池做准备 |
| `openai` / `anthropic` | `[填入你的范围]`     | 锁定主版本，防止 SDK 流式接口或 Structured Outputs 签名变动                                             |

- **为什么有了 `uv.lock` 还要在 `pyproject.toml` 写上限**：`uv.lock` 保证当前构建的精确复现；`pyproject.toml` 的上限声明是给团队和未来自己看的**可审查升级边界**，防止后续执行 `uv lock --upgrade` 时静默跨大版本引入破坏性更新。

### 2. 环境配置与真实踩坑记录

- **Python 版本对齐**：本地环境为 `3.10.4`（`requires-python = ">=3.10.4"`），初始配置中 `ruff` 与 `pyright` 误设为 `3.12`，已统一对齐，避免静态检查放行低版本不支持的语法。
- **环境复现验证**：执行 `rm -rf .venv && uv sync --frozen` 后 `ruff` / `pyright` / `pytest` 全绿，确认环境可完全复现。

### 3. Pydantic v2 关键笔记

- [用 2–3 句话记下你今天刚摸清的点，例如：`ConfigDict(extra=...)` 控制未声明字段、`@field_validator` 与 `@model_validator` 的分工等]
