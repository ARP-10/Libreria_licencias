# 🔐 Librería de licencias

Librería reutilizable de validación de licencias para software de escritorio desarrollado por **Alejandra Rodríguez**.

Diseñada para integrarse fácilmente en aplicaciones Python (PyQt / CLI / servicios) y funcionar tanto en modo **script** como **ejecutable (.exe)**.

---

## 🎯 Objetivo

Proporcionar un **sistema centralizado y reutilizable** para:

- Validar licencias locales asociadas a un **número de serie**.
- Evitar duplicar lógica de licencias en cada software.
- Permitir integración opcional con interfaces gráficas (Qt).
- Funcionar sin conexión a internet.

---

## ✨ Características

- ✅ Validación de archivos de licencia (`.lic`) por número de serie.
- ✅ Firma criptográfica y verificación interna.
- ✅ Búsqueda automática del archivo de licencia en rutas habituales.
- ✅ Soporte para selección manual del archivo (con UI Qt opcional).
- ✅ Persistencia de la ruta de licencia seleccionada.
- ✅ Independiente del software concreto (reutilizable).
- ✅ Compatible con **PyInstaller** y ejecutables `.exe`.
- ✅ Sin dependencias externas críticas.
- ✅ Preparada para múltiples aplicaciones DIKOIN.

## 👷 Créditos

**Desarrollado por:** Alejandra Rodríguez  