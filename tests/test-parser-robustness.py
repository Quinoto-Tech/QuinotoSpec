#!/usr/bin/env python3
"""Estados negados, tareas con varias stories, UI = contrato y salida en consolas Windows."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "agent-dist/skills"
CONTRACT_PY = SKILLS / "quinotospec-contract/contract.py"
SAMPLE = ROOT / "tests/fixtures/quinoto-spec-sample"
EXAMPLE = ROOT / "examples/python-fastapi"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


CONTRACT = load(CONTRACT_PY, "robust_contract")
READERS = load(ROOT / "agent-dist/ui/readers.py", "robust_readers")

PROPOSAL = (
    "# Technical Proposal: Demo\n\n**ID:** demo\n**Prefix:** DEMO-a1b2\n**Creation Date:** 2026-12-29\n"
    "**Status:** Proposed\n\n## Executive Summary\n\nDemo\n"
)
STORIES = "| ID | User Story |\n|---|---|\n| US-DEMO-a1b2-001 | One |\n| US-DEMO-a1b2-002 | Two |\n"


class StatusTest(unittest.TestCase):
    def check(self, expected, *values):
        for value in values:
            with self.subTest(value=value):
                self.assertEqual(CONTRACT.normalize_status(value), expected)

    def test_unfinished_is_never_completed(self):
        self.check("pending", "Incomplete", "Incompleta", "Not completed", "Not yet completed", "No completada",
                   "Not done", "Sin completar", "Sin terminar", "To be completed", "Pendiente de completar",
                   "Pending completion", "Unfinished", "❌ Incomplete")
        self.check("in_progress", "Partially completed", "Parcialmente completada", "In progress, 3 of 5 completed")

    def test_unblocked_is_not_blocked(self):
        self.check("pending", "Unblocked", "Desbloqueada")
        self.check("in_progress", "In progress, no blockers")
        self.check("blocked", "Blocked", "🔴 Bloqueada")

    def test_known_statuses_are_preserved(self):
        self.check("completed", "Completed", "completada", "Completado", "✅ Done", "Cerrada", "Finalizada", "[x]", "✅")
        self.check("in_progress", "in_progress", "in-progress", "En Curso", "En Progreso", "WIP")
        self.check("proposed", "Proposed", "Propuesta", "Planificada", "Draft", "todo")
        self.check("archived", "Archived", "Archivada", "Completed (archived)")
        self.check("cancelled", "Cancelled", "Cancelada", "Descartada")
        self.check("pending", "Pending", "Pendiente", "Open", "[ ]")
        self.check("unknown", "", "✅ Approved")


class ProjectTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.proposal = self.root / ".quinoto-spec/proposals/demo"
        self.proposal.mkdir(parents=True)
        (self.proposal / "proposal.md").write_text(PROPOSAL, encoding="utf-8")
        (self.proposal / "user-stories.md").write_text(STORIES, encoding="utf-8")

    def tasks(self, *rows, name="US-DEMO-a1b2-001_tasks.md"):
        table = "| ID | Title | Related Story | Files to Modify | Status |\n|---|---|---|---|---|\n"
        for number, (story, status) in enumerate(rows, 1):
            table += "| TSK-DEMO-a1b2-%03d | T | %s | `a.py`<br>`b.py` | %s |\n" % (number, story, status)
        (self.proposal / name).write_text(table, encoding="utf-8")
        return CONTRACT.scan_project(self.root)

    @staticmethod
    def codes(data):
        return [item["code"] for item in data["diagnostics"] if item["severity"] == "error"]

    def test_task_with_several_stories_or_all(self):
        both = ["US-DEMO-a1b2-001", "US-DEMO-a1b2-002"]
        for value in ("US-DEMO-a1b2-001, US-DEMO-a1b2-002", "US-DEMO-a1b2-001<br>US-DEMO-a1b2-002", "all", "Todas", "*"):
            with self.subTest(value=value):
                data = self.tasks((value, "[x]"))
                self.assertEqual(self.codes(data), [])
                self.assertEqual((data["tasks"][0]["story_ids"], data["tasks"][0]["story_id"]), (both, both[0]))
                self.assertEqual([story["status"] for story in data["stories"]], ["completed", "completed"])

    def test_shared_task_keeps_every_story_open(self):
        data = self.tasks(("US-DEMO-a1b2-001", "[x]"), ("all", "[ ]"))
        self.assertEqual([story["status"] for story in data["stories"]], ["in_progress", "pending"])

    def test_missing_story_in_a_list_is_reported(self):
        self.assertEqual(self.codes(self.tasks(("US-DEMO-a1b2-001, US-DEMO-a1b2-009", "[ ]"))), ["task.story.missing"])

    def test_all_without_stories_is_reported(self):
        (self.proposal / "user-stories.md").unlink()
        self.assertEqual(self.codes(self.tasks(("all", "[ ]"))), ["task.story.missing"])

    def test_files_split_on_line_breaks(self):
        self.assertEqual(self.tasks(("all", "[ ]"))["tasks"][0]["files"], ["a.py", "b.py"])

    def test_ui_ignores_derived_task_index(self):
        self.tasks(("all", "[ ]"))
        self.tasks(("all", "[ ]"), name="all_tasks.md")
        self.assertEqual(len(READERS.read_proposal(self.root, self.proposal)["tasks"]), 1)

    def test_invalid_utf8_is_reported_and_does_not_break_the_ui(self):
        (self.proposal / "proposal.md").write_bytes(PROPOSAL.encode() + "Creación".encode("latin-1"))
        self.assertEqual(self.codes(CONTRACT.scan_project(self.root)), ["artifact.encoding.invalid"])
        self.assertEqual(READERS.read_proposal(self.root, self.proposal)["status"], "proposed")


class ConsistencyTest(unittest.TestCase):
    def test_official_example_has_no_contract_errors(self):
        self.assertEqual(CONTRACT.validate_project(EXAMPLE)["errors"], [])

    def test_ui_matches_contract(self):
        for root in (SAMPLE, EXAMPLE):
            with self.subTest(root=root.name):
                data = CONTRACT.scan_project(root)
                ui = [item for item in READERS.read_proposals(root) if not item["archived"]]
                self.assertEqual([(p["prefix"], p["date"], p["status"], p["services"]) for p in ui],
                                 [(p["prefix"], p["date"], p["status"], p["services"]) for p in data["proposals"]])
                self.assertEqual([(t["id"], t["status"]) for p in ui for t in p["tasks"]],
                                 [(t["raw_id"], t["status"]) for t in data["tasks"]])
                self.assertEqual([s["id"] for p in ui for s in p["stories"]], [s["raw_id"] for s in data["stories"]])


class WindowsConsoleTest(unittest.TestCase):
    """Simula en cualquier sistema una consola cp1252 sin modo UTF-8 (Windows con Python < 3.15)."""

    ENV = dict(os.environ, PYTHONUTF8="0", PYTHONIOENCODING="cp1252", PYTHONDONTWRITEBYTECODE="1")

    def run_script(self, *args):
        result = subprocess.run([str(arg) for arg in args], capture_output=True, env=self.ENV)
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        return result.stdout.decode("utf-8")

    def test_scripts_print_utf8(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / ".quinoto-spec/proposals/demo"
            target.mkdir(parents=True)
            text = PROPOSAL.replace("Demo", "Sesión → 🟡 Demo")
            (target / "proposal.md").write_text(text, encoding="utf-8")
            (target / "user-stories.md").write_text(STORIES.replace("One", "Uno → 🟡"), encoding="utf-8")
            self.assertIn("→ 🟡", self.run_script(sys.executable, CONTRACT_PY, "inspect", "--root", root, "--json"))
            self.assertIn("→ 🟡", self.run_script(sys.executable, ROOT / "agent-dist/ui/server.py", "--root", root, "--json"))
            self.run_script(sys.executable, SKILLS / "quinotospec-mimir/index.py", "--root", root)
            found = self.run_script(sys.executable, SKILLS / "quinotospec-search/search.py", "--root", root, "--query", "Sesión", "--type", "proposal", "--cite")
            self.assertIn(".quinoto-spec/proposals/demo/proposal.md", found)
            self.assertIn("→ 🟡", found)
            self.run_script(sys.executable, SKILLS / "quinotospec-valkyrie/rank.py", "--root", root)
            self.run_script(sys.executable, SKILLS / "quinotospec-help/help.py", "--root", root)

    def test_every_entrypoint_forces_utf8(self):
        for path in sorted((ROOT / "agent-dist").rglob("*.py")):
            text = path.read_text(encoding="utf-8")
            if "__main__" not in text or "print(" not in text:
                continue
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                self.assertTrue(any(mark in text for mark in ('reconfigure(encoding="utf-8")', "quinotospec_common", "from index import", "import readers")))


if __name__ == "__main__":
    unittest.main()
