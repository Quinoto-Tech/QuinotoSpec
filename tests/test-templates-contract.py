#!/usr/bin/env python3
"""Completa las plantillas reales de agent-dist/templates y las valida con contract.py --strict.

Tambien verifica que todos los lectores de metadata acepten etiquetas en ingles y en espanol.
"""
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "agent-dist"
TEMPLATES = DIST / "templates"
SKILLS = DIST / "skills"
CONTRACT_PY = SKILLS / "quinotospec-contract/contract.py"
CONSTITUTION_PY = SKILLS / "quinotospec-rules-enforce/constitution_validate.py"
FIXTURES = ROOT / "tests/fixtures/quinoto-contract"

PREFIX = "DEMO-a1b2"
DATE = "2026-12-29"
SLUG = "demo-feature"
PROPOSAL_ID = DATE + "-" + SLUG
STORY_ID = "US-DEMO-a1b2-001"
TASK_ID = "TSK-DEMO-a1b2-001"
VALUES = {
    "PROPOSAL_NAME": "Demo Feature",
    "PROPOSAL_ID": PROPOSAL_ID,
    "DATE_PREFIX": DATE,
    "DATE": DATE,
    "SLUG": SLUG,
    "PREFIX": PREFIX,
    "SERVICES": "auth-service, gateway",
    "SERVICE": "auth-service",
    "USER_STORY_ID": STORY_ID,
    "FILES": "src/login.py, tests/test_login.py",
    "TITLE": "Add login",
    "SUMMARY": "- Added login",
    "HUMAN_TIME": "1h",
    "AI_TIME": "5m",
}


def load(path, name):
    sys.path.insert(0, str(path.parent))
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        return module
    finally:
        sys.path.remove(str(path.parent))


CONTRACT = load(CONTRACT_PY, "tpl_contract")
READERS = load(DIST / "ui/readers.py", "tpl_readers")
MIMIR_INDEX = load(SKILLS / "quinotospec-mimir/index.py", "index")
MIMIR_SEARCH = load(SKILLS / "quinotospec-mimir/search.py", "tpl_mimir_search")
SEARCH = load(SKILLS / "quinotospec-search/search.py", "tpl_search")
PREDICTOR = load(SKILLS / "quinotospec-blood-bond-predictor/predictor.py", "tpl_predictor")


def fill(template):
    text = (TEMPLATES / template).read_text(encoding="utf-8")
    return re.sub(r"\{\{([^}]*)\}\}", lambda m: VALUES.get(m.group(1).strip(), "sample"), text)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(script, *args):
    return subprocess.run(
        [sys.executable, "-B", str(script)] + [str(a) for a in args],
        capture_output=True, text=True, encoding="utf-8",
        env=dict(os.environ, PYTHONIOENCODING="utf-8"),
    )


class ProjectCase(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.qspec = self.root / ".quinoto-spec"
        self.proposal_dir = self.qspec / "proposals" / PROPOSAL_ID

    def build_english(self):
        write(self.proposal_dir / "proposal.md", fill("proposal-template.md"))
        write(self.proposal_dir / "user-stories.md", fill("user-stories-template.md"))
        write(self.proposal_dir / (STORY_ID + "_tasks.md"), fill("tasks-template.md"))
        write(self.qspec / "changelog" / ("%s-%s-login.md" % (DATE, PREFIX)), fill("changelog-entry-template.md"))
        write(self.qspec / "prefix-registry.md", "| Prefix | Name | Date |\n|---|---|---|\n| %s | Demo | %s |\n" % (PREFIX, DATE))

    def build_spanish(self):
        self.proposal_dir = self.qspec / "proposals/2026-09-24-contract-fixture"
        self.proposal_dir.mkdir(parents=True)
        shutil.copy(FIXTURES / "proposal-modern.md", self.proposal_dir / "proposal.md")
        shutil.copy(FIXTURES / "stories-modern.md", self.proposal_dir / "user-stories.md")
        shutil.copy(FIXTURES / "tasks-modern.md", self.proposal_dir / "US-TEST-a1b2-001_tasks.md")
        write(self.qspec / "changelog/2026-09-24-TEST-a1b2-fixture.md",
              "## [2026-09-24] - Fixture\n\n### Resumen\n- Fixture\n\n**Tiempo Ahorrado**: ~1h\n")
        write(self.qspec / "prefix-registry.md", "| Prefijo | Nombre | Fecha |\n|---|---|---|\n| TEST-a1b2 | Fixture | 2026-09-24 |\n")

    def strict(self):
        return run(CONTRACT_PY, "validate", "--root", self.root, "--strict")


class TemplateContractTest(ProjectCase):
    def test_filled_templates_pass_strict(self):
        self.build_english()
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Warnings: 0", result.stdout)

    def test_filled_templates_expose_every_field(self):
        self.build_english()
        data = CONTRACT.scan_project(self.root)
        proposal, story, task = data["proposals"][0], data["stories"][0], data["tasks"][0]
        self.assertEqual(
            (proposal["proposal_id"], proposal["prefix"], proposal["date"], proposal["status"],
             proposal["priority"], proposal["complexity"], proposal["services"], proposal["source_format"]),
            (PROPOSAL_ID, PREFIX, DATE, "proposed", "P1", "Medium", ["auth-service", "gateway"], "canonical"))
        self.assertEqual((story["canonical_id"], story["priority"], story["estimate"], story["service"]),
                         (STORY_ID, "P1", "M", "auth-service"))
        self.assertEqual(len(story["criteria"]), 2)
        self.assertEqual(
            (task["canonical_id"], task["story_id"], task["files"], task["title"], task["estimate"], task["status"]),
            (TASK_ID, STORY_ID, ["src/login.py", "tests/test_login.py"], "Add login", "M", "pending"))
        entry = data["changelog"][0]
        self.assertEqual((entry["date"], entry["title"], entry["summary"]), (DATE, "Add login", ["Added login"]))

    def test_broken_related_story_is_detected(self):
        self.build_english()
        path = self.proposal_dir / (STORY_ID + "_tasks.md")
        write(path, path.read_text(encoding="utf-8").replace("| %s |" % STORY_ID, "| US-DEMO-a1b2-999 |"))
        result = self.strict()
        self.assertEqual(result.returncode, 1)
        self.assertIn("task.story.missing", result.stdout)

    def test_spanish_artifacts_pass_strict(self):
        self.build_spanish()
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_statuses_in_both_languages(self):
        for raw, expected in (
            ("🟡 Proposed", "proposed"), ("🟡 Proposal", "proposed"), ("🟡 Propuesta", "proposed"),
            ("🟢 In Progress", "in_progress"), ("🟢 En Curso", "in_progress"),
            ("✅ Completed", "completed"), ("✅ Completada", "completed"),
            ("🔴 Archived", "archived"), ("🔴 Archivada", "archived"),
        ):
            with self.subTest(raw=raw):
                self.assertEqual(CONTRACT.normalize_status(raw), expected)

    def test_v1_changelog_accepts_both_date_labels(self):
        write(self.qspec / "quinoto-spec-changelog.md",
              "# QuinotoSpec Changelog\n\n## [Date: 2026-12-29] - New\n\n### Summary\n- en\n\n**Time Saved**: ~1h\n\n"
              "## [Fecha: 2026-12-28] - Viejo\n\n### Resumen\n- es\n\n**Tiempo Ahorrado**: ~1h\n")
        entries, _ = CONTRACT.parse_changelog(self.root)
        self.assertEqual([(e.date, e.summary) for e in entries], [("2026-12-29", ["en"]), ("2026-12-28", ["es"])])
        self.assertEqual([e["date"] for e in READERS.read_changelog(self.root)], ["2026-12-29", "2026-12-28"])


class ConsumersTest(ProjectCase):
    def test_constitution_gate(self):
        template = fill("constitution-template.md")
        spanish = template.replace("**Status:**", "**Estado:**")
        for text, status in (
            (template, "draft"),
            (template.replace("draft — requires explicit approval", "active"), "active"),
            (spanish, "draft"),
            (spanish.replace("draft — requires explicit approval", "active"), "active"),
        ):
            with self.subTest(status=status, label="Estado" if "Estado" in text else "Status"):
                write(self.qspec / "constitution.md", text)
                result = run(CONSTITUTION_PY, "--root", self.root, "--require", "--json")
                self.assertEqual(json.loads(result.stdout)["status"], status)
                self.assertEqual(result.returncode, 0 if status == "active" else 1)
                self.assertEqual(READERS.read_constitution(self.root)["status"], status)

    def check_ui(self, proposal_id, prefix, date, title, services):
        proposal = READERS.read_proposal(self.root, self.proposal_dir)
        self.assertEqual((proposal["title"], proposal["prefix"], proposal["date"], proposal["status"], proposal["priority"], proposal["services"]),
                         (title, prefix, date, "proposed", "P1", services))
        self.assertTrue(proposal["complexity"])
        task = proposal["tasks"][0]
        self.assertTrue(task["title"] and task["files"])
        self.assertEqual(task["story"], "US-%s-001" % prefix)

    def test_ui_readers(self):
        self.build_english()
        self.check_ui(PROPOSAL_ID, PREFIX, DATE, "Demo Feature", ["auth-service", "gateway"])
        entry = READERS.read_changelog(self.root)[0]
        self.assertEqual((entry["summary"], entry["time_saved"]), (["Added login"], "~1h (AI: 5m vs Human: 1h)"))

    def test_ui_readers_spanish(self):
        self.build_spanish()
        self.check_ui("2026-09-24-contract-fixture", "TEST-a1b2", "2026-09-24", "Contract Fixture", ["auth-service"])
        entry = READERS.read_changelog(self.root)[0]
        self.assertEqual((entry["summary"], entry["time_saved"]), (["Fixture"], "~1h"))

    def check_mimir(self, prefix, date):
        text = (self.proposal_dir / "proposal.md").read_text(encoding="utf-8")
        self.assertEqual(MIMIR_INDEX.extract_meta(text), (prefix, date))
        self.assertEqual(MIMIR_SEARCH.find_proposal_dir(self.root, prefix), (self.proposal_dir, False))
        self.assertEqual(MIMIR_SEARCH.find_proposal_dir(self.root, prefix.split("-")[0]), (self.proposal_dir, False))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            MIMIR_SEARCH.trace(self.root, prefix)
        self.assertIn("[%s]" % date, output.getvalue())
        self.assertNotIn("0000-00-00", output.getvalue())

    def test_mimir(self):
        self.build_english()
        self.check_mimir(PREFIX, DATE)

    def test_mimir_spanish(self):
        self.build_spanish()
        self.check_mimir("TEST-a1b2", "2026-09-24")

    def test_mimir_reindexes_metadata_from_older_index(self):
        self.build_english()
        index_py = SKILLS / "quinotospec-mimir/index.py"
        index_path = self.qspec / "mimir/index.json"
        run(index_py, "--root", self.root)
        data = json.loads(index_path.read_text(encoding="utf-8"))
        data.pop("meta_version", None)
        for chunk in data["chunks"]:
            chunk["prefix"] = chunk["fecha"] = None
        index_path.write_text(json.dumps(data), encoding="utf-8")
        run(index_py, "--root", self.root)
        data = json.loads(index_path.read_text(encoding="utf-8"))
        self.assertIn(PREFIX, {chunk["prefix"] for chunk in data["chunks"]})

    def test_search_status_filter(self):
        for text in ("**Status:** 🟢 In Progress\n", "**Estado:** 🟢 En Curso\n", "**Estado**: En Curso\n"):
            write(self.root / "proposal.md", text)
            for wanted in ("en-curso", "in-progress", "in_progress"):
                with self.subTest(text=text, wanted=wanted):
                    options = {"type": "all", "prefix": None, "since": None, "status": wanted}
                    self.assertTrue(SEARCH.matches_filters(self.root, {"file": "proposal.md"}, options))
            options = {"type": "all", "prefix": None, "since": None, "status": "completed"}
            self.assertFalse(SEARCH.matches_filters(self.root, {"file": "proposal.md"}, options))

    def test_predictor_priority(self):
        for line in ("**Priority:** P1", "**Prioridad:** P1", "**Prioridad**: P1"):
            with self.subTest(line=line):
                write(self.proposal_dir / "proposal.md", line + "\n")
                self.assertEqual(PREDICTOR.find_proposal_priorities(self.root), {PROPOSAL_ID: "P1"})


if __name__ == "__main__":
    unittest.main()
