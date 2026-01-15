from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Dict, Any
from .config import SECRET_MASK_B64, SECRET_XOR_B64

from .errors import (
    LicenseError,
    LICENSE_NOT_SELECTED,
    LICENSE_FILE_NOT_FOUND,
)
from .paths import candidate_license_paths
from .validator import validate_license_file
from .secret import embedded_secret_b64url, decode_b64url_nopad


@dataclass
class LicenseConfig:
    app_folder_name: str 
    licenses_subdir: str = "licencias"
    settings_key: str = "license/path"
    secret_mask_b64: str = SECRET_MASK_B64
    secret_xor_b64: str = SECRET_XOR_B64



class LicenseManager:
    """
    API principal reutilizable.
    - Busca licencia en rutas candidatas
    - Si no está, puede pedirla vía UI (si le pasas ui)
    - Valida JSON, serial, fechas, firma
    """

    def __init__(
        self,
        config: LicenseConfig,
        base_dir: Path,
        get_saved_path,     # callable -> str
        set_saved_path,     # callable (str) -> None
        ui=None,            # QtLicenseUI o similar
    ):
        self.config = config
        self.base_dir = base_dir
        self.get_saved_path = get_saved_path
        self.set_saved_path = set_saved_path
        self.ui = ui

        secret_b64url = embedded_secret_b64url(config.secret_mask_b64, config.secret_xor_b64)
        self.secret_bytes = decode_b64url_nopad(secret_b64url)

    def ensure_valid(self, serial_number: str) -> Dict[str, Any]:
        serial_number = str(serial_number).strip()

        saved = (self.get_saved_path() or "").strip() or None

        paths = candidate_license_paths(
            serial_number=serial_number,
            saved_path=saved,
            base_dir=self.base_dir,
            app_folder_name=self.config.app_folder_name,
        )

        lic_path = None
        for p in paths:
            if p.exists():
                lic_path = p
                break

        if lic_path is None:
            # Si hay UI, pedir fichero
            if self.ui is not None:
                selected = self.ui.ask_for_license_file()
                if not selected:
                    raise LicenseError(LICENSE_NOT_SELECTED)
                lic_path = Path(selected)
                self.set_saved_path(str(lic_path))
            else:
                raise LicenseError(LICENSE_FILE_NOT_FOUND)

        # validar
        lic_data = validate_license_file(
            license_path=lic_path,
            expected_serial=serial_number,
            secret_bytes=self.secret_bytes,
        )
        return lic_data
