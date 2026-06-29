from typing import Any

from common.runtime_context import get_extra_params, get_works_config
from tools.works_client import search_works_mails


def search_mails(
    content: str = "N",
    sender: str = "N",
    receiver: str = "N",
    start_at: str = "N",
    end_at: str = "N",
    search_in_sent_items: str = "N",
) -> dict[str, Any]:
    """Search mail using only question-derived arguments plus runtime context."""
    extra_params = get_extra_params()
    works_config = get_works_config()

    query = {
        "userId": extra_params.get("userId"),
        "tenantId": extra_params.get("tenantId"),
        "email": extra_params.get("email"),
        "deptCode": extra_params.get("deptCode"),
        "roles": extra_params.get("roles", []),
        "worksUserId": extra_params.get("worksUserId"),
        "baseUrl": works_config.get("baseUrl"),
        "systemId": works_config.get("systemId"),
        "domain": works_config.get("domain"),
        "timezone": works_config.get("timezone"),
        "content": content,
        "sender": sender,
        "receiver": receiver,
        "startAt": start_at,
        "endAt": end_at,
        "searchInSentItems": search_in_sent_items,
    }
    return search_works_mails(query)
