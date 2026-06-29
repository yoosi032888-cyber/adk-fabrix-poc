from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel, Field

from agent import run_root_agent
from common.runtime_context import set_runtime_context


class AgentChatRequest(BaseModel):
    contents: list[str] = Field(default_factory=list)
    extraParams: dict[str, Any] = Field(default_factory=dict)
    organizationConfig: dict[str, Any] = Field(default_factory=dict)


app = FastAPI(title="Fabrix ADK Agent PoC")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/agent/chat")
def chat(request: AgentChatRequest) -> dict[str, Any]:
    set_runtime_context(request.extraParams, request.organizationConfig)
    return run_root_agent(request.contents)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)
