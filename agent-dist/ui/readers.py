#!/usr/bin/env python3
"""readers -- lectores read-only del estado .quinoto-spec/ para la UI.

Solo stdlib. Cada funcion devuelve estructuras JSON-serializables y no
modifica archivos.
"""

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from quinotospec_common import constitution_state, load_module_from_path  # noqa: E402

# Unico parser de artefactos: la UI solo adapta la forma de los datos.
CONTRACT = load_module_from_path(
    Path(__file__).resolve().parents[1] / "skills" / "quinotospec-contract" / "contract.py",
    "quinotospec_contract_ui",
)


def _read(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def first_heading(text):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def _split_table_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def read_tasks(root, proposal_dir, prefix):
    """Tareas primarias; `all_tasks.md` es un indice derivado y solo se usa si no hay otras."""
    files = sorted(proposal_dir.glob("*_tasks.md"))
    primary = [path for path in files if path.name != "all_tasks.md"]
    tasks = []
    for path in primary or files:
        for task in CONTRACT.parse_tasks(path, root, prefix or None):
            if not task.raw_id.upper().startswith("TSK-"):
                continue
            tasks.append(
                {
                    "id": task.raw_id,
                    "title": task.title,
                    "story": task.story_raw_id,
                    "files": ", ".join(task.files),
                    "deps": ", ".join(task.dependencies),
                    "status": task.status,
                    "source": path.name,
                }
            )
    return tasks


def read_evidence(root, task_id):
    directory = Path(root) / ".quinoto-spec" / "evidence" / task_id
    if not directory.is_dir():
        return []
    return sorted(p.name for p in directory.iterdir() if p.is_file())


def read_stories(root, proposal_dir, prefix):
    path = proposal_dir / "user-stories.md"
    if not path.is_file():
        return []
    return [{"id": story.raw_id, "title": story.title} for story in CONTRACT.parse_stories(path, root, prefix or None)]


def read_proposal(root, proposal_dir, archived=False):
    proposal_dir = Path(proposal_dir)
    text = _read(proposal_dir / "proposal.md")
    proposal = CONTRACT.parse_proposal(proposal_dir / "proposal.md", Path(root))
    tasks = read_tasks(Path(root), proposal_dir, proposal.prefix)
    for task in tasks:
        task["evidence"] = read_evidence(root, task["id"])
    stories = read_stories(Path(root), proposal_dir, proposal.prefix)
    title = first_heading(text) or proposal_dir.name
    title = re.sub(r"^(?:Propuesta T[eé]cnica|Technical Proposal):\s*", "", title)
    for task in tasks:
        task["evidence_count"] = len(task["evidence"])
    return {
        "slug": proposal_dir.name,
        "title": title,
        "content": text,
        "prefix": proposal.prefix,
        "date": proposal.date,
        "status": proposal.status,
        "status_raw": CONTRACT.meta_value(CONTRACT.metadata_from_lines(text.splitlines()), "status", "estado"),
        "priority": proposal.priority,
        "complexity": proposal.complexity,
        "services": proposal.services,
        "archived": archived,
        "path": str(proposal_dir),
        "stories": stories,
        "tasks": tasks,
        "task_counts": _count_by_status(task["status"] for task in tasks),
        "has_delta_specs": (proposal_dir / "delta-specs").is_dir(),
    }


def _count_by_status(statuses):
    counts = {"pending": 0, "in_progress": 0, "completed": 0, "blocked": 0, "cancelled": 0, "unknown": 0}
    for status in statuses:
        counts[status] = counts.get(status, 0) + 1
    return counts


def read_proposals(root):
    root = Path(root)
    base = root / ".quinoto-spec" / "proposals"
    proposals = []
    if not base.is_dir():
        return proposals
    for directory in sorted(base.iterdir()):
        if not directory.is_dir() or directory.name.startswith("_"):
            continue
        if (directory / "proposal.md").is_file():
            proposals.append(read_proposal(root, directory))
    archived_base = base / "_archived"
    if archived_base.is_dir():
        for directory in sorted(archived_base.iterdir()):
            if directory.is_dir() and (directory / "proposal.md").is_file():
                proposals.append(read_proposal(root, directory, archived=True))
    return proposals


def read_changelog(root):
    root = Path(root)
    parsed, _ = CONTRACT.parse_changelog(root)
    entries = [
        {
            "date": entry.date,
            "title": entry.title or Path(entry.path).stem,
            "prefix": entry.prefix,
            "type": "legacy" if entry.format == "v1" else entry.type,
            "summary": entry.summary[:5] if entry.format == "v1" else entry.summary,
            "time_saved": entry.time_saved,
            "file": Path(entry.path).name,
            "format": entry.format,
        }
        for entry in parsed
    ]
    entries.sort(key=lambda item: (item["date"], item["file"]), reverse=True)
    return entries


def read_discovery_file(root, name):
    root = Path(root)
    directory = (root / ".quinoto-spec" / "discovery").resolve()
    target = (directory / name).resolve()
    if directory not in target.parents and target != directory:
        return {"name": name, "exists": False, "content": ""}
    if not target.is_file():
        return {"name": name, "exists": False, "content": ""}
    return {"name": name, "exists": True, "content": _read(target)}


def read_discovery(root):
    root = Path(root)
    directory = root / ".quinoto-spec" / "discovery"
    files = []
    project_date = ""
    age_days = None
    if directory.is_dir():
        for path in sorted(directory.glob("*.md")):
            text = _read(path)
            match = re.search(r"\*\*Discovery Date:\*\*\s*([0-9-]+)", text)
            file_date = match.group(1) if match else ""
            if path.name.startswith("01-") and file_date:
                project_date = file_date
            try:
                mtime = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
            except OSError:
                mtime = ""
            files.append({"name": path.name, "date": file_date or mtime, "size": path.stat().st_size if path.exists() else 0})
    if project_date:
        try:
            age_days = (date.today() - date.fromisoformat(project_date)).days
        except ValueError:
            age_days = None
    return {
        "present": directory.is_dir(),
        "files": files,
        "project_date": project_date,
        "age_days": age_days,
        "stale": age_days is not None and age_days > 30,
    }


def read_constitution(root):
    root = Path(root)
    path = root / ".quinoto-spec" / "constitution.md"
    if not path.is_file():
        return {"present": False, "status": "", "content": "", "principles": []}
    text = _read(path)
    status, raw, principles = constitution_state(text)
    return {
        "present": True,
        "status": status,
        "status_raw": raw,
        "content": text,
        "principles": [{"id": pid, "text": ptext} for pid, ptext in principles],
    }


def read_prefix_registry(root):
    root = Path(root)
    path = root / ".quinoto-spec" / "prefix-registry.md"
    entries = []
    if not path.is_file():
        return entries
    for line in _read(path).splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = _split_table_row(line)
        if not cells or cells[0].lower() in ("prefijo", "prefix") or set(cells[0]) <= set("-: "):
            continue
        entries.append({"prefix": cells[0], "name": cells[1] if len(cells) > 1 else "", "date": cells[2] if len(cells) > 2 else ""})
    return entries


def build_summary(root):
    root = Path(root)
    spec = root / ".quinoto-spec"
    proposals = read_proposals(root)
    tasks = [task for proposal in proposals for task in proposal["tasks"]]
    stories = [story for proposal in proposals for story in proposal["stories"]]
    discovery = read_discovery(root)
    constitution = read_constitution(root)
    changelog = read_changelog(root)
    specs = read_specs(root)
    evidence = read_evidence_all(root)
    gates = read_gates(root)
    total_tasks = _count_by_status(task["status"] for task in tasks)
    return {
        "root": str(root),
        "name": root.name,
        "initialized": spec.is_dir(),
        "discovery": discovery,
        "constitution": {"present": constitution["present"], "status": constitution["status"], "principles": len(constitution["principles"])},
        "proposals": proposals,
        "changelog": changelog,
        "specs": specs,
        "evidence_all": evidence,
        "gates": gates,
        "prefixes": read_prefix_registry(root),
        "counts": {
            "proposals": len(proposals),
            "proposals_active": len([p for p in proposals if not p["archived"]]),
            "stories": len(stories),
            "tasks": len(tasks),
            "tasks_by_status": total_tasks,
            "changelog": len(changelog),
            "specs_domains": len(specs["domains"]),
            "evidence": len([task for task in tasks if task["evidence_count"] > 0]),
        },
    }


def read_specs(root):
    root = Path(root)
    base = root / ".quinoto-spec" / "specs"
    domains = []
    if base.is_dir():
        for domain_dir in sorted(base.iterdir()):
            if not domain_dir.is_dir():
                continue
            spec_file = domain_dir / "spec.md"
            if not spec_file.is_file():
                continue
            text = _read(spec_file)
            title = first_heading(text) or domain_dir.name
            requirements = []
            for m in re.finditer(r"^###\s+Requirement:\s*(.+)$", text, re.M):
                requirements.append(m.group(1).strip())
            domains.append(
                {
                    "domain": domain_dir.name,
                    "title": title,
                    "requirements": requirements,
                    "req_count": len(requirements),
                    "size": spec_file.stat().st_size if spec_file.exists() else 0,
                }
            )
    return {"present": base.is_dir(), "domains": domains}


def read_spec_file(root, domain):
    root = Path(root)
    base = (root / ".quinoto-spec" / "specs").resolve()
    target = (base / domain / "spec.md").resolve()
    if base not in target.parents:
        return {"exists": False, "content": "", "domain": domain}
    if not target.is_file():
        return {"exists": False, "content": "", "domain": domain}
    return {"exists": True, "content": _read(target), "domain": domain}


def read_evidence_all(root):
    root = Path(root)
    base = root / ".quinoto-spec" / "evidence"
    items = []
    if base.is_dir():
        for task_dir in sorted(base.iterdir()):
            if not task_dir.is_dir():
                continue
            files = []
            for f in sorted(task_dir.iterdir()):
                if f.is_file():
                    try:
                        txt = f.read_text(encoding="utf-8", errors="replace")
                        if len(txt) > 5000:
                            txt = txt[:5000] + "\n... [truncado]"
                    except OSError:
                        txt = ""
                    files.append({"name": f.name, "content": txt})
            items.append({"task_id": task_dir.name, "files": files})
    return {"present": base.is_dir(), "items": items}


def read_gates(root):
    root = Path(root)
    tasks = []
    proposals = read_proposals(root)
    for proposal in proposals:
        for task in proposal["tasks"]:
            gates = []
            for kind in ("tdd", "debug", "verify-before-done"):
                p = root / ".quinoto-spec" / "evidence" / task["id"] / (kind + ".json")
                gates.append({"kind": kind, "present": p.is_file()})
            tasks.append({"task_id": task["id"], "proposal": proposal["title"], "gates": gates})
    return {"present": True, "tasks": tasks}


def to_json(root):
    return json.dumps(build_summary(root), ensure_ascii=False, indent=2)


def build_multi_summary(roots):
    """Agrega el estado de varios roots (panel central multi-proyecto)."""
    roots = [Path(r) for r in roots]
    summaries = [build_summary(r) for r in roots]

    all_proposals = []
    for summary in summaries:
        for proposal in summary["proposals"]:
            tagged = dict(proposal)
            tagged["project"] = summary["name"]
            all_proposals.append(tagged)

    all_changelog = []
    for summary in summaries:
        for entry in summary["changelog"]:
            tagged = dict(entry)
            tagged["project"] = summary["name"]
            all_changelog.append(tagged)
    all_changelog.sort(key=lambda item: (item.get("date", ""), item.get("file", "")), reverse=True)

    all_tasks = [task for proposal in all_proposals for task in proposal["tasks"]]

    return {
        "multi": True,
        "root": str(roots[0]) if roots else "",
        "roots": [str(r) for r in roots],
        "name": "Multi-proyecto (%d)" % len(roots),
        "initialized": all(s["initialized"] for s in summaries),
        "projects": summaries,
        "selected_project": None,
        "discovery": summaries[0]["discovery"] if summaries else {"present": False, "files": [], "project_date": "", "age_days": None, "stale": False},
        "constitution": summaries[0]["constitution"] if summaries else {"present": False, "status": "", "principles": 0},
        "specs": summaries[0].get("specs", {"present": False, "domains": []}) if summaries else {"present": False, "domains": []},
        "evidence_all": summaries[0].get("evidence_all", {"present": False, "items": []}) if summaries else {"present": False, "items": []},
        "gates": summaries[0].get("gates", {"present": True, "tasks": []}) if summaries else {"present": True, "tasks": []},
        "proposals": all_proposals,
        "changelog": all_changelog,
        "prefixes": [prefix for summary in summaries for prefix in summary["prefixes"]],
        "counts": {
            "proposals": len(all_proposals),
            "proposals_active": len([p for p in all_proposals if not p.get("archived")]),
            "stories": sum(s["counts"]["stories"] for s in summaries),
            "tasks": len(all_tasks),
            "tasks_by_status": _count_by_status(task["status"] for task in all_tasks),
            "changelog": len(all_changelog),
            "specs_domains": sum(s["counts"].get("specs_domains", 0) for s in summaries),
            "evidence": len([task for task in all_tasks if task.get("evidence_count", 0) > 0]),
            "projects": len(summaries),
        },
    }
