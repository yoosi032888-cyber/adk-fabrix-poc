from datetime import date, datetime, time, timedelta
from typing import Any
from zoneinfo import ZoneInfo

from common.runtime_context import get_works_config
from tools.mail_tools import search_mails


def handle_mail_search(question: str) -> dict[str, Any]:
    works_config = get_works_config()
    timezone_name = works_config.get("timezone", "Asia/Seoul")
    sender = _extract_sender(question)
    receiver = _extract_receiver(question)
    start_at, end_at = _extract_period(question, timezone_name)
    search_in_sent_items = "Y" if "보낸" in question or "내가 보낸" in question else "N"

    tool_result = search_mails(
        sender=sender,
        receiver=receiver,
        start_at=start_at,
        end_at=end_at,
        search_in_sent_items=search_in_sent_items,
    )

    mails = tool_result.get("mails", [])
    if mails:
        first_mail = mails[0]
        answer = (
            f"지난주 {first_mail['sender']}님이 보낸 메일 {len(mails)}건을 찾았습니다. "
            f"제목은 '{first_mail['title']}'이며, 수신 시각은 "
            f"{_format_received_at(first_mail['receivedAt'], timezone_name)}입니다."
        )
    else:
        answer = "조건에 맞는 메일을 찾지 못했습니다."

    return {
        "answer": answer,
        "usedTool": "search_mails",
        "toolResult": tool_result,
    }


def _extract_sender(question: str) -> str:
    for marker in ("한테", "에게", "로부터"):
        if marker in question:
            candidate = question.split(marker, 1)[0].split()[-1]
            return candidate.strip()
    return "N"


def _extract_receiver(question: str) -> str:
    if "보낸" in question or "내가 보낸" in question:
        return "N"
    return "N"


def _extract_period(question: str, timezone_name: str) -> tuple[str, str]:
    tz = ZoneInfo(timezone_name)
    today = date.today()

    if "지난주" in question:
        start = today - timedelta(days=today.weekday() + 7)
        end = start + timedelta(days=6)
    else:
        start = today
        end = today

    start_dt = datetime.combine(start, time.min, tzinfo=tz)
    end_dt = datetime.combine(end, time(23, 59, 59), tzinfo=tz)
    return start_dt.isoformat(), end_dt.isoformat()


def _format_received_at(value: str, timezone_name: str) -> str:
    tz = ZoneInfo(timezone_name)
    received_at = datetime.fromisoformat(value).astimezone(tz)
    return received_at.strftime("%Y-%m-%d %H:%M")
