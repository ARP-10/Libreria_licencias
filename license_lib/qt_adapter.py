from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Dict, Any

from PyQt6.QtWidgets import QMessageBox, QFileDialog

from .errors import LicenseError


@dataclass
class QtLicenseUI:
    parent: object
    translations: Dict[str, Any]
    lang: str

    def _t(self) -> Dict[str, Any]:
        return self.translations.get(self.lang, self.translations.get("en", {})).get("license_dialog", {})

    def ask_for_license_file(self) -> Optional[str]:
        dlg = self._t()

        box = QMessageBox(self.parent)
        box.setIcon(QMessageBox.Icon.Information)
        box.setWindowTitle(dlg.get("not_found_title", "License not found"))
        box.setText(dlg.get("not_found_message", "License file not found. Please locate it."))

        btn_browse = box.addButton(dlg.get("browse_button", "Browse"), QMessageBox.ButtonRole.AcceptRole)
        btn_cancel = box.addButton(dlg.get("cancel_button", "Cancel"), QMessageBox.ButtonRole.RejectRole)

        box.exec()
        if box.clickedButton() != btn_browse:
            return None

        selected, _ = QFileDialog.getOpenFileName(
            self.parent,
            dlg.get("select_title", "Select your license (.lic)"),
            "",
            dlg.get("file_filter", "License Files (*.lic);;All Files (*.*)"),
        )
        return selected or None

    def show_error(self, err: LicenseError) -> None:
        dlg = self._t()

        code = err.code
        details = err.details or ""

        # helper fecha bonita
        def date_only(s: str) -> str:
            if not s:
                return ""
            return s.split("T", 1)[0].split(" ", 1)[0]

        # map
        if code == "LICENSE_NOT_SELECTED":
            body = dlg.get("not_selected", "No license was selected.")

        elif code == "LICENSE_INVALID_JSON":
            body = dlg.get("invalid_json", "The license file is not valid JSON:\n{details}").format(details=details)

        elif code == "LICENSE_WRONG_MACHINE":
            body = dlg.get("wrong_machine", "This license does not match this machine.")

        elif code == "LICENSE_MISSING_SIGNATURE":
            body = dlg.get("missing_signature", "The license does not contain a signature.")

        elif code == "LICENSE_INVALID_SIGNATURE":
            body = dlg.get("invalid_signature", "Invalid license signature.")

        elif code == "LICENSE_NOT_YET_VALID":
            body = dlg.get("not_yet_valid", "License not valid yet.\nValid from: {date}").format(date=date_only(details))

        elif code == "LICENSE_EXPIRED":
            body = dlg.get("expired", "License expired.\nExpiry date: {date}").format(date=date_only(details))

        else:
            body = dlg.get("invalid_body", "The license could not be validated:\n\n{error}").format(error=str(err))

        QMessageBox.critical(
            self.parent,
            dlg.get("invalid_title", "Invalid license"),
            body,
        )
