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


    def test_next_action_examples_keep_the_title_free_of_metadata(self):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        checklist = reference.split("### Next actions checklist", 1)[1]
        open_block = re.search(r"`{3}markdown\n(.+?)\n`{3}", checklist, re.S)[1]
        first, ident, created, *_ = open_block.splitlines()
        self.assertEqual("- [ ] Confirm the demo slot", first)
        self.assertRegex(ident, r"^  - \*\*ID:\*\* [\da-f-]{36}$")
        self.assertTrue(created.startswith("  - **Created:** "))

    def test_checked_example_uses_linear_readback_and_the_same_completion_metadata(self):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        checklist = reference.split("### Next actions checklist", 1)[1]
        reconciliation = checklist.split("## Reconcile checked actions", 1)[1]
        open_block = re.search(r"`{3}markdown\n(.+?)\n`{3}", checklist, re.S)[1]
        checked, done = re.findall(
            r"`{3}markdown\n(.+?)\n`{3}", reconciliation.split("## Filing", 1)[0], re.S
        )
        self.assertEqual(open_block.replace("[ ]", "[X]", 1).replace("  - ", "  * "), checked)
        title, ident, *fields = checked.splitlines()
        extracted_id = ident.split("**ID:** ", 1)[1]
        self.assertEqual(
            [f"- **{extracted_id}** · {title.removeprefix('- [X] ')}",
             *(field.replace("  * ", "  - ", 1) for field in fields)],
            done.splitlines(),
        )


    def test_checkbox_contract_recognizes_both_checked_states_and_legacy_actions(self):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        self.assertIn("a legacy top-level UUID and title as an open action", reference)
        self.assertIn("`[ ]` as open, and `[x]` or `[X]` as complete", reference)
