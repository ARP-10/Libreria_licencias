from __future__ import annotations
import json
import hmac
import hashlib
import base64
from pathlib import Path
from typing import Dict, Any, Optional

from .errors import (
    LicenseError,
    LICENSE_INVALID_JSON,
    LICENSE_WRONG_MACHINE,
    LICENSE_MISSING_SIGNATURE,
    LICENSE_INVALID_SIGNATURE,
)
from .dates import check_license_dates


def load_license_json(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        raise LicenseError(LICENSE_INVALID_JSON, str(e))


def extract_serial(lic: Dict[str, Any]) -> Optional[str]:
    return (
        lic.get("machine_serial")
        or lic.get("serial")
        or lic.get("serial_number")
    )


def verify_signature_hmac_sha256_b64url(
    lic_data: Dict[str, Any],
    secret_bytes: bytes,
) -> None:
    sig = lic_data.get("signature") or lic_data.get("sig")
    if not sig:
        raise LicenseError(LICENSE_MISSING_SIGNATURE)

    payload = dict(lic_data)
    payload.pop("signature", None)
    payload.pop("sig", None)

    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")

    mac = hmac.new(secret_bytes, canonical, hashlib.sha256).digest()
    mac_b64url = base64.urlsafe_b64encode(mac).decode("ascii").rstrip("=")

    if not hmac.compare_digest(mac_b64url, str(sig).strip()):
        raise LicenseError(LICENSE_INVALID_SIGNATURE)


def validate_license_file(
    license_path: Path,
    expected_serial: str,
    secret_bytes: bytes,
) -> Dict[str, Any]:
    lic_data = load_license_json(license_path)

    # serial
    serial_in_file = extract_serial(lic_data)
    if str(serial_in_file).strip() != str(expected_serial).strip():
        raise LicenseError(LICENSE_WRONG_MACHINE)

    # fechas
    check_license_dates(lic_data)

    # firma
    verify_signature_hmac_sha256_b64url(lic_data, secret_bytes)

    return lic_data
