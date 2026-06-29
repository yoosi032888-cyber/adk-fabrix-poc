from typing import Any


def search_works_mails(query: dict[str, Any]) -> dict[str, Any]:
    """Mock Works mail search. Replace this function with the real Works API client later."""
    sender = query.get("sender") if query.get("sender") != "N" else "김철수"

    return {
        "status": "success",
        "query": {
            "userId": query.get("userId"),
            "tenantId": query.get("tenantId"),
            "worksUserId": query.get("worksUserId"),
            "systemId": query.get("systemId"),
            "domain": query.get("domain"),
            "sender": sender,
            "receiver": query.get("receiver"),
            "content": query.get("content"),
            "startAt": query.get("startAt"),
            "endAt": query.get("endAt"),
            "searchInSentItems": query.get("searchInSentItems"),
        },
        "mails": [
            {
                "title": "업무 협의 요청",
                "sender": sender,
                "receivedAt": "2026-06-18T10:30:00+09:00",
                "summary": "지난주 업무 협의 관련 메일입니다.",
            }
        ],
    }
