from __future__ import annotations
from pathlib import Path
import os
import sys
from typing import Iterable, Optional, List


def default_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent  # si lo pones como paquete, esto apunta al paquete


def candidate_license_paths(
    serial_number: str,
    saved_path: Optional[str] = None,
    base_dir: Optional[Path] = None,
    app_folder_name: Optional[str] = None,
) -> List[Path]:
    serial_number = str(serial_number).strip()
    fname = f"{serial_number}.lic"
    base = base_dir or default_base_dir()

    paths: List[Path] = []

    # 0) .\licencias\<serial>.lic (en carpeta del ejecutable/script)
    paths.append(base / "licencias" / fname)

    # 1) .\<serial>.lic
    paths.append(base / fname)

    progdata = os.environ.get("PROGRAMDATA")
    if progdata:
        paths.append(Path(progdata) / app_folder_name / fname)

    if saved_path:
        paths.append(Path(saved_path))

    appdata = os.environ.get("APPDATA")
    if appdata:
        paths.append(Path(appdata) / app_folder_name / fname)

    paths.append(Path.home() / app_folder_name / fname)

    # quitar duplicados preservando orden
    uniq: List[Path] = []
    for p in paths:
        if p not in uniq:
            uniq.append(p)
    return uniq
