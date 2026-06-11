import asyncio
import json
import time
import uuid
from typing import Dict

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from config import settings
from flows import MarketingFlow
from schemas import (
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatCompletionResponseChoice,
    ResponseMessage,
)
from utils.myLLM import init_llm


app = FastAPI(title="CrewAI Marketing Automation API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "healthy"}


@app.post("/v1/chat/completions")
async def chat_completions(request: ChatCompletionRequest):
    message = request.messages[-1]
    input_data = {
        "customer_domain": message.customer_domain,
        "project_description": message.project_description,
        "supplemental_domains": message.supplemental_domains,
    }

    if request.stream:
        return StreamingResponse(
            _stream_completion(input_data),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
            },
        )

    try:
        content = await run_in_threadpool(_run_marketing_flow, input_data)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return _build_completion_response(content)


def _run_marketing_flow(input_data: Dict[str, str]) -> str:
    llm = init_llm()
    flow = MarketingFlow(llm=llm)
    return flow.kickoff(input_data)


def _build_completion_response(content: str) -> ChatCompletionResponse:
    return ChatCompletionResponse(
        id=f"chatcmpl-{uuid.uuid4().hex}",
        created=int(time.time()),
        choices=[
            ChatCompletionResponseChoice(
                index=0,
                message=ResponseMessage(content=content),
                finish_reason="stop",
            )
        ],
    )


async def _stream_completion(input_data: Dict[str, str]):
    stream_id = f"chatcmpl-{uuid.uuid4().hex}"
    started_at = time.time()
    task = asyncio.create_task(run_in_threadpool(_run_marketing_flow, input_data))

    try:
        yield _build_stream_status_chunk(
            stream_id,
            "workflow_started",
            "工作流已启动，正在执行市场分析。",
            started_at,
        )

        while not task.done():
            await asyncio.sleep(15)
            if not task.done():
                yield _build_stream_status_chunk(
                    stream_id,
                    "workflow_running",
                    "CrewAI 仍在运行，等待市场分析和内容创作完成。",
                    started_at,
                )

        content = task.result()
    except Exception as exc:
        error_chunk = {
            "id": stream_id,
            "object": "chat.completion.chunk",
            "created": int(time.time()),
            "status": "workflow_error",
            "elapsed_seconds": int(time.time() - started_at),
            "choices": [
                {
                    "index": 0,
                    "delta": {"role": "assistant", "content": f"执行失败：{exc}"},
                    "finish_reason": "error",
                }
            ],
        }
        yield f"data: {json.dumps(error_chunk, ensure_ascii=False)}\n\n"
        yield "data: [DONE]\n\n"
        return

    lines = content.splitlines() or [content]

    for line in lines:
        chunk = {
            "id": stream_id,
            "object": "chat.completion.chunk",
            "created": int(time.time()),
            "status": "content_delta",
            "elapsed_seconds": int(time.time() - started_at),
            "choices": [
                {
                    "index": 0,
                    "delta": {"role": "assistant", "content": f"{line}\n"},
                    "finish_reason": None,
                }
            ],
        }
        yield f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"

    done_chunk = {
        "id": stream_id,
        "object": "chat.completion.chunk",
        "created": int(time.time()),
        "status": "workflow_done",
        "elapsed_seconds": int(time.time() - started_at),
        "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}],
    }
    yield f"data: {json.dumps(done_chunk, ensure_ascii=False)}\n\n"
    yield "data: [DONE]\n\n"


def _build_stream_status_chunk(
    stream_id: str,
    status: str,
    message: str,
    started_at: float,
) -> str:
    chunk = {
        "id": stream_id,
        "object": "chat.completion.chunk",
        "created": int(time.time()),
        "status": status,
        "status_message": message,
        "elapsed_seconds": int(time.time() - started_at),
        "choices": [
            {
                "index": 0,
                "delta": {"role": "assistant", "content": ""},
                "finish_reason": None,
            }
        ],
    }
    return f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=False)
