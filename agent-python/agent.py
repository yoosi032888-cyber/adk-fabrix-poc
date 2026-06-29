from typing import Any

from agents.mail_search_agent import handle_mail_search
from common.runtime_context import get_organization_config

try:
    from google.adk.agents import Agent
except Exception:  # pragma: no cover - keeps the PoC runnable if ADK is not installed yet.
    Agent = None


if Agent is not None:
    root_agent = Agent(
        name="root_agent",
        model="gemini-2.0-flash",
        description="Routes Fabrix PoC user requests to specialized agents.",
        instruction="메일 검색 의도는 mail_search_agent로 위임한다.",
    )
else:
    root_agent = {"name": "root_agent"}


def run_root_agent(contents: list[str]) -> dict[str, Any]:
    question = contents[-1] if contents else ""
    organization_config = get_organization_config()

    if _is_mail_search(question):
        result = handle_mail_search(question)
        return {
            "answer": result["answer"],
            "debug": {
                "rootAgentId": organization_config.get("rootAgentId"),
                "selectedAgent": "mail_search_agent",
                "usedTool": result["usedTool"],
                "tenantId": result["toolResult"]["query"].get("tenantId"),
                "query": result["toolResult"]["query"],
            },
        }

    return {
        "answer": "현재 PoC에서는 메일 검색 요청만 처리할 수 있습니다.",
        "debug": {
            "rootAgentId": organization_config.get("rootAgentId"),
            "selectedAgent": "none",
            "usedTool": "none",
        },
    }


def _is_mail_search(question: str) -> bool:
    return "메일" in question and any(keyword in question for keyword in ("찾", "검색", "온", "보낸"))
