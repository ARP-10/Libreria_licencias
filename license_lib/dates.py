from __future__ import annotations
from datetime import datetime, timezone
from typing import Optional

from .errors import LicenseError, LICENSE_EXPIRED, LICENSE_NOT_YET_VALID


def parse_iso_dt(s: str) -> Optional[datetime]:
    if not s or not isinstance(s, str):
        return None
    s = s.strip()
    try:
        if s.endswith("Z"):
            return datetime.fromisoformat(s[:-1]).replace(tzinfo=timezone.utc)
        return datetime.fromisoformat(s)
    except Exception:
        try:
            return datetime.strptime(s, "%Y-%m-%d")
        except Exception:
            return None


def check_license_dates(lic: dict) -> None:
    start_keys = ["valid_from", "start_date", "issued_at", "created_at"]
    end_keys = ["valid_to", "end_date", "expires_at", "expires_on", "expiry_date"]

    start_dt = None
    end_dt = None

    for k in start_keys:
        if k in lic:
            start_dt = parse_iso_dt(lic.get(k))
            if start_dt:
                break

    for k in end_keys:
        if k in lic:
            end_dt = parse_iso_dt(lic.get(k))
            if end_dt:
                break

    # Si no hay fechas, no bloqueamos
    if not start_dt and not end_dt:
        return

    now_utc = datetime.now(timezone.utc)

    def to_utc(dt: Optional[datetime]) -> Optional[datetime]:
        if dt is None:
            return None
        if dt.tzinfo is None:
            # naive -> se compara con datetime.now() local
            return dt
        return dt.astimezone(timezone.utc)

    start_cmp = to_utc(start_dt)
    end_cmp = to_utc(end_dt)

    if start_cmp and (
        (start_cmp.tzinfo is None and datetime.now() < start_cmp)
        or (start_cmp.tzinfo is not None and now_utc < start_cmp)
    ):
        raise LicenseError(LICENSE_NOT_YET_VALID, str(start_dt))

    if end_cmp and (
        (end_cmp.tzinfo is None and datetime.now() > end_cmp)
        or (end_cmp.tzinfo is not None and now_utc > end_cmp)
    ):
        raise LicenseError(LICENSE_EXPIRED, str(end_dt))
