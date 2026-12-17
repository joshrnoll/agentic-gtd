"""Keep the published v1 document contract stable for existing installs."""

from pathlib import Path
import re
import unittest


SKILLS = Path(__file__).resolve().parent.parent / ".agents" / "skills"
REFERENCES = SKILLS / "gtd-setup" / "references"
V1_SECTIONS = (
    "Inbox", "Next actions", "Waiting for", "Projects",
    "Someday / Maybe", "Reference", "Done",
)


class LinearWorkspaceTests(unittest.TestCase):
    def test_v1_template_has_one_stable_anchor_per_section(self):
        template = (REFERENCES / "linear-template.md").read_text(encoding="utf-8")
        self.assertEqual("Agentic GTD · schema v1", template.splitlines()[0])
        self.assertEqual(V1_SECTIONS, tuple(re.findall(r"^## (.+)$", template, re.M)))
        self.assertNotRegex(template, r"(?m)^\s*[-*] ")

    def test_linear_record_sections_match_the_setup_template(self):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        records = reference.split("| Section | Records and optional fields |", 1)[1]
        fields = records.split("## Write and verify", 1)[0]
        self.assertEqual(V1_SECTIONS, tuple(re.findall(r"^\| (\w[^|]*?) \|", fields, re.M)))
