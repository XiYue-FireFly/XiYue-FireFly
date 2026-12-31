#!/usr/bin/env python3
"""Time-gated seasonal theme resolution for XiYue-FireFly profile builds."""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DEFAULT_TIMEZONE = "Asia/Shanghai"
CST_FALLBACK = timezone(timedelta(hours=8))


def get_timezone(tz_name: str = DEFAULT_TIMEZONE):
    """Return ZoneInfo for tz_name, falling back to UTC+8 when tzdata is absent."""
    try:
        return ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        if tz_name in ("Asia/Shanghai", "Asia/Chongqing", "PRC", "CST"):
            return CST_FALLBACK
        return timezone.utc


def parse_date_in_tz(date_override: str | None, tz_name: str = DEFAULT_TIMEZONE, now: datetime | None = None) -> date:
    """Resolve the active calendar date in the target timezone."""
    tz = get_timezone(tz_name)
    if date_override:
        raw = date_override.strip()
        if "T" in raw or " " in raw:
            normalized = raw.replace("Z", "+00:00")
            dt = datetime.fromisoformat(normalized)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=tz)
            return dt.astimezone(tz).date()
        return date.fromisoformat(raw)
    current = now if now is not None else datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    return current.astimezone(tz).date()


def is_month_day_in_window(
    month: int,
    day: int,
    start_month: int,
    start_day: int,
    end_month: int,
    end_day: int,
) -> bool:
    """Check whether (month, day) falls inclusively within [start, end] (supports year wrap)."""
    cur = (month, day)
    start = (start_month, start_day)
    end = (end_month, end_day)
    if start <= end:
        return start <= cur <= end
    return cur >= start or cur <= end


def resolve_seasonal_theme(
    config: dict[str, Any],
    *,
    theme_override: str | None = None,
    date_override: str | None = None,
    now: datetime | None = None,
) -> dict[str, Any] | None:
    """Return the active seasonal theme dict from config, or None for default Starlight theme."""
    themes = config.get("seasonal_themes") or []
    override = (theme_override or "auto").strip().lower()

    if override in ("default", "starlight", "none", "off"):
        return None

    if override != "auto":
        for entry in themes:
            if str(entry.get("id", "")).strip().lower() == override:
                return dict(entry)
        valid_ids = [str(t.get("id", "")) for t in themes if t.get("id")]
        raise ValueError(
            f"Unknown theme '{theme_override}'. Expected 'auto', 'default', or one of: {', '.join(valid_ids) or '(none)'}"
        )

    for entry in themes:
        tz_name = str(entry.get("timezone") or DEFAULT_TIMEZONE)
        active_date = parse_date_in_tz(date_override, tz_name=tz_name, now=now)
        if is_month_day_in_window(
            active_date.month,
            active_date.day,
            int(entry["start_month"]),
            int(entry["start_day"]),
            int(entry["end_month"]),
            int(entry["end_day"]),
        ):
            return dict(entry)

    return None
