# CrewAI 智能营销工作流系统 - 项目技术文档

## 一、项目概述

本项目是基于 CrewAI 框架构建的**智能营销自动化系统**，通过多代理（Multi-Agent）协作的方式，实现从市场分析到内容创作的全流程自动化，并对外提供 RESTful API 服务。

---

## 二、STAR 法则描述

### 🅿️ Situation（背景）

- 企业在营销过程中需要**市场分析**和**内容创作**两个核心环节
- 传统方式依赖人工完成，效率低下且成本高昂
- 随着 AI 技术的发展，需要一个自动化的解决方案来提升营销效率
- 市面上的营销自动化工具价格昂贵且缺乏灵活性

### 🎯 Task（任务）

构建一个**多代理协作系统**，自动化完成：

1. **市场分析**：分析客户产品、竞争对手，生成市场洞察报告
2. **内容创作**：制定营销战略、开发创意活动、制作营销文案
3. **API 服务**：提供 RESTful 接口，支持与现有系统集成
4. **流式响应**：支持 SSE 流式输出，提升用户体验

### ⚡ Action（行动）

#### 1. 技术选型

| 技术类别 | 选型 | 说明 |
|---------|------|------|
| 核心框架 | CrewAI 0.74.2 | 多代理协作框架 |
| Web 框架 | FastAPI | 高性能异步 API 服务 |
| 大语言模型 | MiniMax M2.7 | 国产大模型（支持 OpenAI 兼容格式） |
| 数据验证 | Pydantic | Python 数据验证 |
| 异步处理 | asyncio | Python 异步编程 |

#### 2. 系统架构

```
                    ┌─────────────────────────────────────────┐
                    │           FastAPI Server                │
                    │           端口: 8012                     │
                    │    /v1/chat/completions                  │
                    └─────────────────────────────────────────┘
                                     │
                                     ▼
                    ┌─────────────────────────────────────────┐
                    │           Flow 编排器                   │
                    │         testFlow (工作流)               │
                    └─────────────────────────────────────────┘
                          │                      │
                          ▼                      ▼
         ┌────────────────────┐    ┌────────────────────┐
         │  marketAnalystCrew │───▶│ contentCreatorCrew │
         │    市场分析代理     │    │    内容创作代理     │
         └────────────────────┘    └────────────────────┘
                │                           │
                ▼                           ▼
         ┌────────────────┐         ┌────────────────┐
         │ 首席市场分析师  │         │ 首席营销策略师  │
         │ 研究任务        │         │ 项目理解任务    │
         │                │         │ 营销策略任务    │
         │                │         │ 活动创意任务    │
         │                │         │ 文案创作任务    │
         └────────────────┘         └────────────────┘
                │                           │
                └───────────┬───────────────┘
                            ▼
                    ┌─────────────────────┐
                    │   MiniMax M2.7 LLM  │
                    │  openai/MiniMax-M2.7│
                    └─────────────────────┘
```

#### 3. 核心模块

| 模块 | 文件 | 功能 |
|------|------|------|
| API 服务 | `main.py` | FastAPI 服务入口，提供 `/v1/chat/completions` 接口 |
| Flow 编排 | `flows.py` | 协调多个 Crew 顺序执行 |
| LLM 封装 | `utils/myLLM.py` | 支持 MiniMax、Ollama、OpenAI 等多模型 |
| 市场分析 | `crews/marketAnalystCrew/` | 1 Agent + 1 Task |
| 内容创作 | `crews/contentCreatorCrew/` | 2 Agent + 4 Tasks |
| Flow 测试 | `flowstest/` | 独立 Flow 示例 |

#### 4. Crew 配置详情

**marketAnalystCrew（市场分析代理）**
- Agent：首席市场分析师（lead_market_analyst）
- Task：研究任务（research_task）
  - 分析客户产品和竞争对手
  - 生成市场洞察报告

**contentCreatorCrew（内容创作代理）**
- Agent 1：首席营销策略师（chief_marketing_strategist）
  - Task：项目理解任务
  - Task：营销策略任务
- Agent 2：创意内容创作者（creative_content_creator）
  - Task：活动创意任务
  - Task：文案创作任务

### 📊 Result（结果）

- ✅ **自动化流程**：从市场分析到内容创作全自动完成
- ✅ **API 服务**：支持 RESTful 接口调用
- ✅ **流式响应**：支持 SSE 流式输出
- ✅ **模型灵活性**：支持 MiniMax、OpenAI、Ollama 等多模型
- ✅ **可扩展性**：易于添加新的 Crew 或任务

---

## 三、量化数据

| 指标 | 数据 |
|------|------|
| 代理（Agent）数量 | **4 个**（市场分析1 + 内容创作2 + Flow测试1） |
| 任务（Task）数量 | **6 个**（市场分析1 + 内容创作4 + Flow测试1） |
| API 响应时间 | **< 5 秒**（取决于模型和网络） |
| 支持模型 | MiniMax M2.7 / GPT-4o-mini / Qwen-max / Ollama |
| 并发能力 | FastAPI 异步架构，支持高并发 |
| 代码文件数 | **15+ 个** Python 文件 |
| 配置文件数 | **6 个** YAML 配置文件 |

---

## 四、快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置模型

在 `main.py` 或 `utils/myLLM.py` 中配置：

```python
os.environ["OPENAI_API_BASE"] = "https://api.minimax.chat/v1"
os.environ["OPENAI_API_KEY"] = "your-minimax-api-key"
os.environ["OPENAI_MODEL_NAME"] = "openai/MiniMax-M2.7"
```

### 3. 启动服务

```bash
python main.py
```

服务启动于 `http://localhost:8012`

### 4. 调用 API

```bash
curl -X POST http://localhost:8012/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {
        "role": "user",
        "customer_domain": "https://example.com",
        "project_description": "智能家居产品推广"
      }
    ],
    "stream": false
  }'
```

---

## 五、项目结构

```
crewAIWithFlows/
├── main.py                      # FastAPI 主入口（API 服务）
├── flows.py                     # Flow 编排器
├── flowsTest.py                # Flow 测试脚本
├── apiTest.py                  # API 测试脚本
├── utils/
│   ├── myLLM.py               # LLM 封装模块
│   └── models.py              # Pydantic 数据模型
├── crews/
│   ├── marketAnalystCrew/      # 市场分析代理
│   │   ├── config/
│   │   │   ├── agents.yaml
│   │   │   └── tasks.yaml
│   │   └── marketAnalystCrew.py
│   └── contentCreatorCrew/     # 内容创作代理
│       ├── config/
│       │   ├── agents.yaml
│       │   └── tasks.yaml
│       └── contentCreatorCrew.py
├── flowstest/                  # Flow 测试模块
│   └── src/flowstest/
│       ├── main.py
│       ├── crews/poem_crew/
│       └── tools/
├── pyproject.toml              # 项目配置（Poetry）
└── README.md                   # 项目文档
```

---

## 六、可配置项

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `LLM_TYPE` | 模型类型 (openai/minimax/ollama) | openai |
| `PORT` | API 服务端口 | 8012 |
| `OPENAI_MODEL_NAME` | 模型名称 | openai/MiniMax-M2.7 |
| `SERPER_API_KEY` | 谷歌搜索 API Key | - |

---

## 七、技术亮点

1. **多代理协作**：使用 CrewAI 实现多个 Agent 协同工作
2. **Flow 编排**：使用 Flows 功能实现工作流自动化
3. **异步处理**：FastAPI + asyncio 实现高并发
4. **流式响应**：SSE 实现实时输出
5. **模型兼容**：支持多种 LLM 提供商
6. **状态管理**：Flow 内置状态共享机制

## 八、参考资料

- CrewAI 官方文档：https://docs.crewai.com/
- MiniMax 开放平台：https://platform.minimax.io/
- FastAPI 文档：https://fastapi.tiangolo.com/
