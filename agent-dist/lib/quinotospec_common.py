"""Utilidades compartidas por los scripts de skills (solo stdlib).

Centraliza bloques que estaban duplicados en varios scripts:

- ``resolve_root(argv, env_names)``: extrae ``--root`` de argv y resuelve la
  raiz del proyecto (flag > variables de entorno > cwd).
- ``bold_field(text, *names)``: lee metadata ``**Campo:** valor`` con etiquetas en
  ingles o espanol.
- ``load_module_from_path`` / ``load_contract_module``: cargan un modulo Python
  por ruta sin instalar paquetes.

Los scripts viven en ``agent-dist/skills/<skill>/<script>.py`` y agregan
``agent-dist/lib`` a ``sys.path`` antes de importar este modulo.
"""

import importlib.util
import os
import re
import sys
import unicodedata
from pathlib import Path


def force_utf8_output():
    """Windows con Python < 3.15 usa la codepage local y falla al imprimir emojis."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


force_utf8_output()

BOLD_FIELD_RE = re.compile(r"\*\*([^*\n:]+?)(?::\*\*|\*\*:)[ \t]*([^\r\n]*)")


def _label(value):
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return " ".join(normalized.lower().split())


def bold_field(text, *names):
    """Primer valor de ``**Campo:** valor`` o ``**Campo**: valor`` entre ``names``.

    Ignora mayusculas y acentos. Devuelve ``""`` si ninguna etiqueta aparece.
    """
    wanted = {_label(name) for name in names}
    for match in BOLD_FIELD_RE.finditer(text):
        if _label(match.group(1)) in wanted:
            return match.group(2).strip()
    return ""


def constitution_state(text):
    """``(estado, estado_literal, [(id, principio)])`` de una constitution.md."""
    raw = bold_field(text, "Status", "Estado")
    status = "active" if raw.lower().startswith("active") else ("draft" if "draft" in raw.lower() else "unknown")
    return status, raw, re.findall(r"\*\*([A-Z]{2,}-\d{2,}):?\*\*:?\s*(.+)", text)


def resolve_root(argv, env_names=()):
    """Devuelve ``(root_path, argv_sin_root)``.

    ``--root PATH`` tiene prioridad; si no aparece, se prueban las variables de
    entorno de ``env_names`` en orden; el fallback es el directorio actual.
    """
    args = list(argv)
    root = None
    if "--root" in args:
        i = args.index("--root")
        if i + 1 < len(args):
            root = args[i + 1]
            del args[i:i + 2]
        else:
            del args[i:i + 1]
    if root is None:
        for name in env_names:
            root = os.environ.get(name)
            if root:
                break
    if root is None:
        root = "."
    return Path(root).resolve(), args


def load_module_from_path(path, module_name):
    """Carga un modulo Python por ruta con un nombre estable en ``sys.modules``."""
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def load_contract_module(script_file):
    """Carga ``agent-dist/skills/quinotospec-contract/contract.py`` desde un script de skill."""
    path = Path(script_file).resolve().parents[1] / "quinotospec-contract" / "contract.py"
    return load_module_from_path(path, "quinotospec_contract_shared")
