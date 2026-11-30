import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[3] / "skills" / "metforge-project" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from validate_project import validate


class ValidateProjectTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.project = self.root / "doc" / "core" / "research" / "sample"
        self.project.mkdir(parents=True)

    def write_docs(self, core, log):
        (self.project / "proj.md").write_text(core, encoding="utf-8")
        (self.project / "log.md").write_text(log, encoding="utf-8")

    def test_current_chinese_documents_and_single_entry_with_anchor(self):
        evidence = self.root / "output" / "证据 表.csv"
        evidence.parent.mkdir()
        evidence.write_text("a,b\n1,2\n", encoding="utf-8")
        self.write_docs(
            "# 核心\n\n更新：2026-11-30 · 文档状态：草案 · 最近记录：[D001](./log.md#d001)\n",
            "# 研究记录\n\n<a id=\"d001\"></a>\n\n## 2026-11-30 · D001 · 结果\n\n"
            "- **已核验的本地证据** [证据](<../../../../output/证据 表.csv>)\n",
        )
        self.assertEqual(validate(self.project), [])

    def test_current_english_documents_with_anchor_after_heading(self):
        (self.project / "field.csv").touch()
        self.write_docs(
            "# Project\n\n- **Status:** Confirmed\n\n[D002](log.md#d002) · [heading](log.md#method-notes)\n",
            "# Log\n\n## D002 — Methods\n<a name='d002'></a>\n\n### Method notes\n\n"
            "- **Local evidence verified:** [field](./field.csv)\n",
        )
        self.assertEqual(validate(self.project), [])

    def test_legacy_documents_unknown_original_intent(self):
        self.write_docs(
            "# 旧记录\n历史原话未知。当前意图已商定。[历史](log.md#old-entry)\n",
            "# 工作记录\n\n## Old entry\n\n保留用户笔记。\n",
        )
        findings = validate(self.project)
        self.assertEqual([item.level for item in findings], ["WARNING"])
        self.assertIn("legacy format", findings[0].message)

    def test_legacy_explicit_heading_anchor(self):
        self.write_docs(
            "# Project\nStatus: Draft\n[自定义标题](log.md#typed-coupling) [稳定条目](log.md#d004)\n",
            "# Log\n\n### 分型后的环流 {#typed-coupling .report}\n\n"
            "## D004 — 路径比较 {#d004}\n",
        )
        self.assertEqual(validate(self.project), [])

    def test_duplicate_entry_headings_with_one_explicit_anchor(self):
        self.write_docs(
            "# Project\nStatus: Draft\n",
            "<a id='d001'></a>\n\n## D001 — First\n\nWork.\n\n## 2026-11-30 · D001 · Second\n",
        )
        findings = validate(self.project)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].level, "ERROR")
        self.assertIn("duplicate log entry D001", findings[0].message)

    def test_broken_log_reference_and_legacy_bare_id(self):
        self.write_docs(
            "# Project\nStatus: draft\n[Missing](log.md#d099) [Old ID](log.md#d001)\n",
            "# Log\n\n## D001 First\n\n[Typo](#bad-anchor) [Good](#d001-first)\n",
        )
        findings = validate(self.project)
        self.assertEqual([item.level for item in findings], ["ERROR", "WARNING", "ERROR"])
        self.assertIn("#d099", findings[0].message)
        self.assertIn("#bad-anchor", findings[-1].message)

    def test_hpc_and_external_evidence_are_distinct_from_missing_local_path(self):
        self.write_docs(
            "# Project\n文档状态：确认\n",
            "# Log\n<a id='d001'></a>\n## D001 — Inputs\n"
            "- 已核验的本地证据 [HPC](/gws/nopw/j04/nonexistent-metforge-check.tar)\n"
            "- Local evidence verified [off-host](ssh://baxter/archive/data.nc)\n"
            "- Local evidence verified [missing](missing.csv)\n"
            "- Evidence awaiting review [old](also-missing.csv)\n",
        )
        findings = validate(self.project)
        self.assertEqual([item.level for item in findings], ["UNVERIFIED", "UNVERIFIED", "ERROR"])
        self.assertIn("missing.csv", findings[-1].message)

    def test_fenced_examples_do_not_create_anchors_or_broken_links(self):
        self.write_docs(
            "# Project\nStatus: draft\n[Real](log.md#d001)\n~~~md\n"
            "[Example](log.md#example-only)\n~~~\n",
            "# Log\n<a id='d001'></a>\n## D001 — First\n~~~html\n<a id='d001'></a>\n~~~\n",
        )
        self.assertEqual(validate(self.project), [])

    def test_cli_is_read_only_and_returns_nonzero_for_errors(self):
        self.write_docs("# Project\nStatus: draft\n[Broken](log.md#d002)\n", "# Log\n")
        before = {path: path.read_bytes() for path in self.project.iterdir()}
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "validate_project.py"), str(self.project)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("ERROR", result.stdout)
        self.assertEqual({path: path.read_bytes() for path in self.project.iterdir()}, before)

    def test_missing_required_file(self):
        (self.project / "proj.md").write_text("# Project\nStatus: draft\n", encoding="utf-8")
        findings = validate(self.project)
        self.assertEqual([(item.file, item.level) for item in findings], [("log.md", "ERROR")])


if __name__ == "__main__":
    unittest.main()
