"""Tests for the skill-specific content check in scripts/validate.py."""

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import test_validate as tv

validate = tv.validate
SKILL = validate.SKILL


class ContentTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        for rel in tv.tracked_files():
            if (tv.ROOT / rel).is_file():
                (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(tv.ROOT / rel, self.root / rel)

    def tearDown(self):
        self._tmp.cleanup()

    def edit(self, rel, old, new):
        path = self.root / rel
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture text not found in {rel}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def errors(self, check):
        with contextlib.redirect_stdout(io.StringIO()):
            return check(self.root)

    def assertReports(self, check, fragment):
        errors = self.errors(check)
        self.assertTrue(any(fragment in e for e in errors), errors)

    def test_repository_passes(self):
        self.assertEqual([], self.errors(validate.check_sections))

    def test_missing_section_fails(self):
        self.edit(SKILL, "## 3. Autonomous mode", "## Autonomous")
        self.assertReports(validate.check_sections, "missing heading")

    def test_out_of_order_fails(self):
        self.edit(SKILL, "## 1. Determine the mode", "## 0. Placeholder")
        self.edit(SKILL, "## What this skill is not", "## 1. Determine the mode\n\n## What this skill is not")
        self.assertReports(validate.check_sections, "out of order")

    def test_missing_queue_field_fails(self):
        self.edit(SKILL, "**Blocked:**", "Blocked:")
        self.assertReports(validate.check_sections, "lacks **Blocked:**")

    def test_demoted_heading_fails(self):
        self.edit(SKILL, "## 2. Interactive mode", "### 2. Interactive mode")
        self.assertReports(validate.check_sections, "missing heading")

    def test_field_only_in_prose_fails(self):
        self.edit(SKILL, "  - **Blocked:**", "  - Blocked:")
        self.edit(SKILL, "## What this skill is not", "## What this skill is not\n\nMention **Blocked:** here.")
        self.assertReports(validate.check_sections, "lacks **Blocked:**")

    def test_missing_template_fails(self):
        self.edit(SKILL, "```markdown", "```text")
        self.assertReports(validate.check_sections, "fenced operator-queue entry template")

    def test_field_in_section_prose_outside_template_fails(self):
        self.edit(SKILL, "  - **Blocked:**", "  - Blocked:")
        self.edit(SKILL, "- Keep the queue short", "- Mention **Blocked:** here.\n- Keep the queue short")
        self.assertReports(validate.check_sections, "lacks **Blocked:**")

    def test_missing_heading_reports_once(self):
        self.edit(SKILL, "## 3. Autonomous mode", "## Autonomous")
        errors = self.errors(validate.check_sections)
        self.assertFalse(any("fenced" in e for e in errors), errors)
