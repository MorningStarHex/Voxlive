"""Runtime configuration for the VoxLive backend."""

from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()


def _int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, "").strip() or default)
    except ValueError:
        return default


# Euler Stream API key (https://www.eulerstream.com). Optional: without it the
# TikTok connection uses the public endpoints, which are rate limited.
EULER_API_KEY = os.getenv("EULER_API_KEY", "").strip()

# Comma separated list of allowed browser origins. "*" allows every origin,
# which is fine for a mobile app but can be narrowed for web deployments.
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "*").split(",")
    if origin.strip()
]

# How long to wait before retrying in each situation.
RETRY_NOT_FOUND_SECONDS = _int("RETRY_NOT_FOUND_SECONDS", 15)
RETRY_BLOCKED_SECONDS = _int("RETRY_BLOCKED_SECONDS", 120)
RETRY_MAX_SECONDS = _int("RETRY_MAX_SECONDS", 60)
