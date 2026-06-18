"""Postmark addon routes."""

from __future__ import annotations

from typing import Any

from app.addons.notifications.shared_routes import build_notification_routers


def _parse_postmark_config_form(form: Any) -> tuple[dict[str, Any], bool]:
    return (
        {
            "api_token": form.get("api_token", ""),
            "from_address": form.get("from_address", ""),
        },
        form.get("is_enabled") == "on",
    )


admin_router, jinja_env = build_notification_routers(
    "postmark",
    template_name="postmark_config.html",
    page_title="Postmark Settings",
    secret_keys=("api_token",),
    parse_config_form=_parse_postmark_config_form,
)
