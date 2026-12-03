"""Convert TikTokLive events into the JSON payloads the app understands."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _user(event: Any) -> tuple[str, str]:
    user = getattr(event, "user", None)
    unique_id = (getattr(user, "unique_id", "") or "").lstrip("@")
    nickname = getattr(user, "nickname", "") or ""
    return unique_id, nickname


def _base(event: Any, kind: str) -> Dict[str, Any]:
    unique_id, nickname = _user(event)
    return {
        "type": kind,
        "at": now_iso(),
        "user": unique_id,
        "nickname": nickname,
    }


def comment_payload(event: Any) -> Dict[str, Any]:
    payload = _base(event, "comment")
    payload["text"] = (getattr(event, "comment", "") or "").strip()
    return payload


def gift_payload(event: Any) -> Dict[str, Any]:
    gift = getattr(event, "gift", None)
    payload = _base(event, "gift")
    payload["gift"] = getattr(gift, "name", "") or "Regalo"
    payload["count"] = int(getattr(event, "repeat_count", 1) or 1)
    return payload


def like_payload(event: Any) -> Dict[str, Any]:
    payload = _base(event, "like")
    payload["count"] = int(getattr(event, "count", 1) or 1)
    return payload


def join_payload(event: Any) -> Dict[str, Any]:
    return _base(event, "join")


def follow_payload(event: Any) -> Dict[str, Any]:
    return _base(event, "follow")


def share_payload(event: Any) -> Dict[str, Any]:
    return _base(event, "share")
