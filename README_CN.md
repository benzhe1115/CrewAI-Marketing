# CrewAI 智能营销自动化 Demo

这是一个基于 CrewAI + FastAPI + React 的智能营销自动化 Demo。默认示例产品为 EMQX 物联网 MQTT 消息中间件，可完成市场与竞品分析、目标受众分析、营销策略生成、活动创意生成和营销文案输出。

## 技术栈

- 后端：FastAPI、CrewAI、Pydantic、Uvicorn
- AI 编排：CrewAI Flow/Crew/Agent/Task
- 搜索：SerperDevTool
- 前端：React、Vite、Ant Design、Axios、Fetch Stream

## 快速开始

1. 复制环境变量：

```bash
copy .env.example .env
```

2. 修改 `.env` 中的模型和 Serper API Key。

3. 安装后端依赖：

```bash
pip install -r requirements.txt
```

4. 启动后端：

```bash
python main.py
```

5. 启动前端：

```bash
cd frontend
npm install
npm run dev
```

6. 打开前端：

```text
http://localhost:3000
```

## API

- `GET /health`
- `POST /v1/chat/completions`

请求示例：

```json
{
  "stream": false,
  "messages": [
    {
      "role": "user",
      "customer_domain": "https://www.emqx.com",
      "project_description": "EMQX 是面向物联网场景的 MQTT 消息中间件。"
    }
  ]
}
```

## 测试

```bash
python -u -X utf8 flowsTest.py
```

后端启动后：

```bash
python -u -X utf8 apiTest.py
```
