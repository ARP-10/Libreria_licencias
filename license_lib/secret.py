from __future__ import annotations
import base64


def embedded_secret_b64url(secret_mask_b64: str, secret_xor_b64: str) -> str:
    """
    Devuelve el secreto como base64url sin '=' a partir de máscara + xor.
    """
    mask = base64.b64decode(secret_mask_b64)
    xval = base64.b64decode(secret_xor_b64)
    secret_bytes = bytes(a ^ b for a, b in zip(xval, mask))
    return base64.urlsafe_b64encode(secret_bytes).decode("ascii").rstrip("=")


def decode_b64url_nopad(s: str) -> bytes:
    pad = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + pad)
