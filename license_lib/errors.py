from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class LicenseError(Exception):
    code: str
    details: Optional[str] = None

    def __str__(self) -> str:
        if self.details:
            return f"{self.code}|{self.details}"
        return self.code


# Códigos (constantes)
LICENSE_NOT_SELECTED = "LICENSE_NOT_SELECTED"
LICENSE_INVALID_JSON = "LICENSE_INVALID_JSON"
LICENSE_WRONG_MACHINE = "LICENSE_WRONG_MACHINE"
LICENSE_MISSING_SIGNATURE = "LICENSE_MISSING_SIGNATURE"
LICENSE_INVALID_SIGNATURE = "LICENSE_INVALID_SIGNATURE"
LICENSE_NOT_YET_VALID = "LICENSE_NOT_YET_VALID"
LICENSE_EXPIRED = "LICENSE_EXPIRED"
LICENSE_FILE_NOT_FOUND = "LICENSE_FILE_NOT_FOUND"
