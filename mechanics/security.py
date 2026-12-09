"""Request hardening for user-generated text endpoints."""

from __future__ import annotations

import hashlib
import re

from django.core.cache import cache
from django.utils.html import strip_tags

CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
MULTI_SPACE = re.compile(r"[ \t]{2,}")


def sanitize_plain_text(value: str, *, max_length: int = 2000) -> str:
    text = strip_tags(value or "")
    text = CONTROL_CHARS.sub("", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    text = MULTI_SPACE.sub(" ", text).strip()
    if len(text) > max_length:
        text = text[:max_length]
    return text


def client_fingerprint(request) -> str:
    raw = f"{request.META.get('REMOTE_ADDR', '')}|{request.META.get('HTTP_USER_AGENT', '')[:180]}"
    return hashlib.sha256(raw.encode("utf-8", "ignore")).hexdigest()[:32]


def rate_limit(key: str, *, limit: int, window_seconds: int) -> bool:
    """Return True if allowed, False if limited."""
    cache_key = f"rl:{key}"
    count = cache.get(cache_key)
    if count is None:
        cache.set(cache_key, 1, window_seconds)
        return True
    if int(count) >= limit:
        return False
    try:
        cache.incr(cache_key)
    except ValueError:
        cache.set(cache_key, 1, window_seconds)
    return True


def assert_no_files(request) -> None:
    if request.FILES:
        raise ValueError("file uploads are not allowed on this endpoint")
