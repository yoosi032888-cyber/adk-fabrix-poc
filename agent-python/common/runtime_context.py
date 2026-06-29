from contextvars import ContextVar
from typing import Any


_runtime_context: ContextVar[dict[str, Any]] = ContextVar("runtime_context", default={})


def set_runtime_context(extra_params: dict[str, Any], organization_config: dict[str, Any]) -> None:
    _runtime_context.set(
        {
            "extraParams": extra_params,
            "organizationConfig": organization_config,
        }
    )


def get_extra_params() -> dict[str, Any]:
    return _runtime_context.get().get("extraParams", {})


def get_organization_config() -> dict[str, Any]:
    return _runtime_context.get().get("organizationConfig", {})


def get_works_config() -> dict[str, Any]:
    return get_organization_config().get("works", {})
