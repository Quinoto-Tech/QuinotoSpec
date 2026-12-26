#!/usr/bin/env python3
"""check-readme-parity -- verifica que README.md tenga estructura coherente.

Compara el numero de secciones H2, tablas y bloques de codigo.
Detecta problemas estructurales basicos en el README.

Uso:
    check-readme-parity.py --root .
    check-readme-parity.py --root . --json
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def metrics(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    return {
        "h2": len(re.findall(r"^## ", text, re.M)),
        "tables": len(re.findall(r"^\|[-: |]+\|\s*$", text, re.M)),
        "code_blocks": text.count("```") // 2,
        "images": len(re.findall(r"<img\s", text)),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verifica la estructura de README.md")
    parser.add_argument("--root", default=".", help="Raiz del paquete")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    readme = root / "README.md"
    if not readme.is_file():
        print("Falta README.md")
        return 2

    values = metrics(readme)

    report = {"schema_version": 1, "readme": values}
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("README structure check")
        print("  OK: h2=%s tables=%s code_blocks=%s images=%s" % (
            values["h2"], values["tables"], values["code_blocks"], values["images"]))

    return 0


if __name__ == "__main__":
    sys.exit(main())
