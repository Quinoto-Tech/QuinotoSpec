#!/usr/bin/env python3
"""Bifrost -- federacion multi-repo (alcance acotado, sin GitHub real).

Uso:
    python3 bifrost.py --init   [--root PATH] [--repos path1:role1,path2:role2,...] [--name NOMBRE]
    python3 bifrost.py --status [--root PATH]
    python3 bifrost.py --sync   [--root PATH]

Alcance: --sync usa `git notes` (push/fetch de refs/notes/quinotospec-events)
contra el remoto `origin` de cada repo listado en federation.yaml. No requiere
GitHub real -- funciona igual contra un remoto local (bare repo) o cualquier
remoto git configurado. Ver tests/test-nordic-skills.sh para un ejemplo
end-to-end con repos efimeros (git init locales, sin red).

Solo stdlib. Unicas llamadas de red posibles son los `git push/fetch` explicitos
de --sync (heredan la configuracion de remotos de cada repo).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from quinotospec_common import load_contract_module, resolve_root  # noqa: E402




CONTRACT = load_contract_module(__file__)
NOTES_REF = "refs/notes/quinotospec-events"




def sha1_of(path: Path):
    try:
        return hashlib.sha1(path.read_bytes()).hexdigest()
    except OSError:
        return None


def federation_path(root: Path) -> Path:
    return root / ".quinoto-spec" / "federation.yaml"


def parse_federation(root: Path):
    """Parser minimo (sin pyyaml) para el formato fijo que genera --init."""
    fpath = federation_path(root)
    if not fpath.exists():
        return None
    data = {"repos": []}
    cur = None
    section = None
    for raw in fpath.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if not raw.startswith(" "):
            m = re.match(r'^(\w+):\s*(.*)$', raw)
            if m:
                key, val = m.groups()
                section = key
                if key != "repos":
                    data[key] = val if val else {}
            continue
        if section == "repos":
            m_item = re.match(r'^\s*-\s*path:\s*(.+)$', raw)
            if m_item:
                if cur:
                    data["repos"].append(cur)
                cur = {"path": m_item.group(1).strip()}
                continue
            m_field = re.match(r'^\s+(\w+):\s*(.+)$', raw)
            if m_field and cur is not None:
                cur[m_field.group(1)] = m_field.group(2).strip()
        elif section == "bridge":
            m_field = re.match(r'^\s+(\w+):\s*(.+)$', raw)
            if m_field:
                if not isinstance(data.get("bridge"), dict):
                    data["bridge"] = {}
                data["bridge"][m_field.group(1)] = m_field.group(2).strip()
    if cur:
        data["repos"].append(cur)
    return data


def build_federation_yaml(name, repos):
    lines = [
        "# .quinoto-spec/federation.yaml",
        f"federation: {name}",
        "version: 1",
        "repos:",
    ]
    for r in repos:
        lines.append(f"  - path: {r['path']}")
        lines.append(f"    role: {r['role']}")
        lines.append(f"    schema: {r.get('schema', '.quinoto-spec/schema.yaml')}")
        if r.get("schema_sha1"):
            lines.append(f"    schema_sha1: {r['schema_sha1']}")
    lines += [
        "bridge:",
        "  discovery: stack-discovery  # consolida 01-stack-profile.md de cada repo",
        "  specs: federated            # specs/<domain>/spec.md por repo, indice federado",
        "  changelog: aggregated       # changelog-view --federated",
    ]
    return "\n".join(lines) + "\n"


def cmd_init(root: Path, rest):
    repos_arg = None
    if "--repos" in rest:
        i = rest.index("--repos")
        if i + 1 < len(rest):
            repos_arg = rest[i + 1]
    name = "quinoto-falange"
    if "--name" in rest:
        i = rest.index("--name")
        if i + 1 < len(rest):
            name = rest[i + 1]

    repos = []
    if repos_arg:
        for item in repos_arg.split(","):
            parts = item.split(":")
            path = parts[0].strip()
            role = parts[1].strip() if len(parts) > 1 else Path(path).name
            repo_root = (root / path).resolve()
            schema_file = repo_root / ".quinoto-spec" / "schema.yaml"
            repos.append({
                "path": path,
                "role": role,
                "schema": ".quinoto-spec/schema.yaml",
                "schema_sha1": sha1_of(schema_file) if schema_file.exists() else None,
            })
    else:
        repos.append({"path": "../peer-repo", "role": "peer", "schema": ".quinoto-spec/schema.yaml", "schema_sha1": None})

    content = build_federation_yaml(name, repos)
    fpath = federation_path(root)
    fpath.parent.mkdir(parents=True, exist_ok=True)
    fpath.write_text(content, encoding="utf-8")
    print(f"Bifrost --init: {fpath} creado con {len(repos)} repo(s).")
    if not repos_arg:
        print("  (placeholder generado -- edita 'path'/'role' o corre con --repos path1:role1,path2:role2)")
    return 0


def count_proposals(repo_root: Path):
    props_dir = repo_root / ".quinoto-spec" / "proposals"
    if not props_dir.exists():
        return None, None
    try:
        snapshot = CONTRACT.scan_project(repo_root)
    except (OSError, ValueError):
        return None, None
    proposals = snapshot["proposals"]
    en_curso = sum(1 for proposal in proposals if proposal["status"] == "in_progress")
    return len(proposals), en_curso


def latest_s_final(repo_root: Path):
    tiwaz_dir = repo_root / ".quinoto-spec" / "tiwaz-rune"
    if not tiwaz_dir.exists():
        return None
    reports = sorted(tiwaz_dir.glob("*.json"))
    if not reports:
        return None
    try:
        data = json.loads(reports[-1].read_text(encoding="utf-8"))
        return data.get("s_final")
    except (json.JSONDecodeError, OSError):
        return None


def notes_last_sync(repo_root: Path):
    try:
        out = subprocess.run(
            ["git", "-C", str(repo_root), "log", "-1", "--format=%cr", NOTES_REF],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=5,
        )
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return None


def cmd_status(root: Path, rest):
    fed = parse_federation(root)
    if not fed:
        print(f"Bifrost --status: no existe {federation_path(root)}. Corre --init primero.")
        return 1

    print(f"Federacion: {fed.get('federation', '?')} (v{fed.get('version', '?')})")
    print("Repo | S_final | Propuestas | Drift | Bridge")
    any_warn = False
    for r in fed.get("repos", []):
        repo_root = (root / r["path"]).resolve()
        role = r.get("role", r["path"])

        if not repo_root.exists():
            print(f"{role} | N/D | N/D | MISSING ({r['path']} no existe) | -")
            any_warn = True
            continue

        s_final = latest_s_final(repo_root)
        s_final_s = f"{s_final:.2f}" if isinstance(s_final, (int, float)) else "N/D"

        total, en_curso = count_proposals(repo_root)
        if total is None:
            props_s = "sin .quinoto-spec/proposals/"
        elif en_curso:
            props_s = f"{total} activas ({en_curso} en curso)"
        else:
            props_s = f"{total} activas"

        schema_file = repo_root / r.get("schema", ".quinoto-spec/schema.yaml")
        recorded_sha1 = r.get("schema_sha1")
        if not schema_file.exists():
            drift = "MISSING schema"
            any_warn = True
        elif recorded_sha1 and sha1_of(schema_file) != recorded_sha1:
            drift = "WARN contract drift"
            any_warn = True
        else:
            drift = "OK"

        sync_info = notes_last_sync(repo_root)
        bridge_s = f"synced {sync_info}" if sync_info else "sync needed"
        if not sync_info:
            any_warn = True

        print(f"{role} | {s_final_s} | {props_s} | {drift} | {bridge_s}")

    if any_warn:
        print("\n⚠️  Hay repos con drift, schema faltante o sin sincronizar -- revisar antes de mergear cambios cross-repo.")
    return 1 if any_warn else 0


def git_run(repo_root: Path, args):
    try:
        return subprocess.run(["git", "-C", str(repo_root)] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
    except (OSError, subprocess.SubprocessError) as e:
        return subprocess.CompletedProcess(args, 1, stdout="", stderr=str(e))


def _last_line(text: str) -> str:
    lines = [ln for ln in (text or "").strip().splitlines() if ln.strip()]
    return lines[-1] if lines else "error desconocido"


def classify_push(result):
    if result.returncode == 0:
        return "OK"
    err = result.stderr or result.stdout or ""
    if "does not match any" in err or "src refspec" in err:
        return "SKIP (sin notes locales para enviar)"
    return f"ERR: {_last_line(err)}"


def classify_fetch(result):
    if result.returncode == 0:
        return "OK"
    return f"ERR: {_last_line(result.stderr or result.stdout or '')}"


def sync_one(repo_root: Path, label: str):
    if not (repo_root / ".git").exists():
        return f"{label} | push: - | fetch: - | (no es un repo git, omitido)"
    push = git_run(repo_root, ["push", "origin", NOTES_REF])
    fetch = git_run(repo_root, ["fetch", "origin", f"{NOTES_REF}:{NOTES_REF}"])
    return f"{label} | push: {classify_push(push)} | fetch: {classify_fetch(fetch)}"


def cmd_sync(root: Path, rest):
    fed = parse_federation(root)
    if not fed:
        print(f"Bifrost --sync: no existe {federation_path(root)}. Corre --init primero.")
        return 1

    print(f"Bifrost --sync: sincronizando {NOTES_REF} vía git notes\n")
    results = []
    if (root / ".git").exists():
        results.append(sync_one(root, "self (.)"))
    else:
        results.append("self (.) | (root no es un repo git, omitido)")

    for r in fed.get("repos", []):
        repo_root = (root / r["path"]).resolve()
        results.append(sync_one(repo_root, r.get("role", r["path"])))

    for line in results:
        print(line)
    return 0 if all("ERR:" not in r for r in results) else 1


def cmd_backup(root: Path, rest):
    """DR cross-repo: tar.gz de cada .quinoto-spec/ + federation.yaml con manifiesto SHA256."""
    import tarfile
    import tempfile
    import datetime

    fed = parse_federation(root)
    if not fed:
        print(f"Bifrost --backup: no existe {federation_path(root)}. Corre --init primero.")
        return 1
    out = None
    if "--out" in rest:
        i = rest.index("--out")
        if i + 1 < len(rest):
            out = rest[i + 1]
    if not out:
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        out = str(root / f".quinoto-spec-backups" / f"bifrost-dr-{stamp}.tar.gz")
    out_path = Path(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    entries = {}
    import hashlib

    def add_dir(arc_prefix, src_dir):
        if not src_dir.is_dir():
            entries[arc_prefix] = "MISSING"
            return
        for p in sorted(src_dir.rglob("*")):
            if p.is_file():
                arc = f"{arc_prefix}/{p.relative_to(src_dir).as_posix()}"
                entries[arc] = hashlib.sha256(p.read_bytes()).hexdigest()
                tf.add(p, arcname=arc)

    with tarfile.open(str(out_path), "w:gz") as tf:
        # manifiesto
        manifest = []
        for r in fed.get("repos", []):
            repo_root = (root / r["path"]).resolve()
            role = r.get("role", r["path"])
            add_dir(role, repo_root / ".quinoto-spec")
            manifest.append(f"{role} :: {(repo_root / '.quinoto-spec')}")
        add_dir("self", root / ".quinoto-spec")
        # guardar manifiesto como primer archivo
        man_text = "\n".join(f"{k} {v}" for k, v in sorted(entries.items())) + "\n"
        man_bytes = man_text.encode("utf-8")
        from io import BytesIO

        info = tarfile.TarInfo(name="MANIFEST.sha256")
        info.size = len(man_bytes)
        tf.addfile(info, BytesIO(man_bytes))
    print(f"Bifrost --backup: OK -> {out_path} ({len(entries)} archivos)")
    return 0


def cmd_restore(root: Path, rest):
    import tarfile

    src = None
    if "--from" in rest:
        i = rest.index("--from")
        if i + 1 < len(rest):
            src = rest[i + 1]
    if not src or not Path(src).exists():
        print("Bifrost --restore: falta --from <tar.gz existente>")
        return 1
    dest = root
    if "--dest" in rest:
        i = rest.index("--dest")
        if i + 1 < len(rest):
            dest = Path(rest[i + 1])
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(str(src), "r:gz") as tf:
        tf.extractall(str(dest))
    print(f"Bifrost --restore: OK -> {dest} (desde {src})")
    return 0


def main():
    root, rest = resolve_root(sys.argv[1:], ("QUINOTOSPEC_BIFROST_ROOT", "BIFROST_ROOT"))
    if "--init" in rest:
        sys.exit(cmd_init(root, rest))
    if "--status" in rest:
        sys.exit(cmd_status(root, rest))
    if "--sync" in rest:
        sys.exit(cmd_sync(root, rest))
    if "--backup" in rest:
        sys.exit(cmd_backup(root, rest))
    if "--restore" in rest:
        sys.exit(cmd_restore(root, rest))
    print("Uso: bifrost.py --init|--status|--sync|--backup|--restore [--root PATH] [--repos p1:r1,p2:r2] [--name NOMBRE] [--out FILE] [--from TAR] [--dest DIR]")
    sys.exit(1)


if __name__ == "__main__":
    main()
