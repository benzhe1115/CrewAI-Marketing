# AGENTS.md

本文件是 AI agent 和开发者在本项目中工作的协作准则。目标是让改动贴合当前代码结构，避免破坏 CrewAI 工作流、FastAPI 接口和前端调用链。

## 项目概览

- 项目是一个基于 CrewAI 的智能营销工作流系统。
- 后端入口是 `main.py`，提供 FastAPI 服务和 `/v1/chat/completions` 接口。
- 编排逻辑在 `flows.py`，当前流程依次调用：
  - `crews/marketAnalystCrew/`
  - `crews/contentCreatorCrew/`
- Crew 配置主要放在各自目录的 `config/agents.yaml` 和 `config/tasks.yaml`。
- 通用模型与结构定义放在 `utils/`。
- 前端在 `frontend/`，使用 Vite + React + Ant Design，通过 `frontend/src/services/api.js` 调用后端。
- `flowstest/` 是独立的 CrewAI Flow 示例工程，除非任务明确涉及，不要随意改动。

## 开发原则

- 先读代码，再动手。改动前优先确认调用链：前端请求 -> `main.py` -> `flows.py` -> crew -> YAML 配置。
- 保持小范围修改。不要做与需求无关的重构、格式化或目录整理。
- 延续现有技术栈和风格：Python 后端、CrewAI 配置式 Agent/Task、React + Ant Design 前端。
- 修改 Agent 或 Task 时，同时检查 Python 装配代码和对应 YAML 配置是否一致。
- 修改接口字段时，同步检查：
  - `main.py` 中的 Pydantic 模型
  - `frontend/src/services/api.js`
  - `frontend/src/App.jsx`
  - 相关测试脚本或调用示例
- 不要提交生成缓存，例如 `__pycache__/`、构建产物、临时日志。

## 安全与配置

- 不要新增硬编码密钥、Token、API Key 或私有地址。
- 如果需要新增模型或搜索服务配置，优先使用环境变量，并在文档中说明变量名。
- 当前代码中存在硬编码模型和搜索 API 配置；除非任务要求保留，否则后续改动应逐步迁移到环境变量。
- 不要在日志中打印完整密钥、用户隐私信息或模型服务凭据。

## 后端准则

- 运行后端：

```bash
python main.py
```

- 默认服务端口是 `8012`。
- `main.py` 的接口形态尽量保持 OpenAI-compatible chat completions 风格。
- 流式响应使用 `StreamingResponse` 和 `text/event-stream`，修改时要确认前端仍能解析增量输出。
- CrewAI 任务通常依赖网络和外部模型，调试时要区分代码错误、模型错误、搜索工具错误和网络错误。
- 新增 Crew 时建议遵循现有结构：

```text
crews/<crewName>/
  <crewName>.py
  config/
    agents.yaml
    tasks.yaml
```

## 前端准则

- 进入前端目录后运行：

```bash
npm install
npm run dev
```

- 构建验证：

```bash
npm run build
```

- 前端使用 Ant Design 组件，新增界面优先复用现有布局、表单、提示和加载态。
- 后端默认地址如果需要调整，应优先集中在 `frontend/src/services/api.js`。
- 展示模型输出时要保留换行和可读性，不要把长文本压成单行。

## 验证建议

- Python 依赖安装：

```bash
pip install -r requirements.txt
```

- 后端基本验证：

```bash
python main.py
```

- 前端基本验证：

```bash
cd frontend
npm run build
```

- 如果改动涉及完整 Crew 执行，需要准备有效的模型 API Key 和搜索 API Key，再做端到端验证。
- 如果无法运行端到端验证，要在交付说明中明确原因，例如缺少密钥、网络不可用或外部服务不可达。

## 代码质量

- Python 代码保持清晰的函数边界，避免把业务逻辑全部塞进接口函数。
- Pydantic 模型用于请求和响应结构，不要用松散字典替代已有模型，除非是 CrewAI 原生返回结构。
- 异常处理要保留足够上下文，但不要泄露密钥。
- YAML 中的 prompt、角色和任务描述应使用清晰、稳定的中文或英文，不要混用乱码文本。
- 若修复编码问题，优先确认文件真实编码，再统一保存为 UTF-8。

## 协作方式

- 开始任务时先说明将查看哪些文件和原因。
- 修改文件前说明改动意图。
- 完成后说明改了哪些文件、如何验证、还有哪些风险。
- 遇到用户已有改动时，不要回滚；在现有改动基础上继续工作。
- 对不确定的业务口径先标注假设；如果假设会影响数据结构、接口兼容或生产行为，应先向用户确认。
