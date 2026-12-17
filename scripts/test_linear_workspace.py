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

    @staticmethod
    def examples(section, next_section):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        content = reference.split(section, 1)[1].split(next_section, 1)[0]
        return re.findall(r"`{3}markdown\n(.+?)\n`{3}", content, re.S)

    def test_both_write_examples_keep_titles_outside_collapsible_metadata(self):
        action, project = self.examples("### Checklists in Next actions and Projects", "| Section")
        for title, example in (("Confirm the demo slot", action), ("Prepare the demo", project)):
            with self.subTest(title=title):
                first, opening, ident, created, *_, closing = example.splitlines()
                self.assertEqual(first, f"- [ ] {title}")
                self.assertEqual(opening, "  +++ Details")
                self.assertRegex(ident, r"^  - \*\*ID:\*\* [\da-f-]{36}$")
                self.assertTrue(created.startswith("  - **Created:** "))
                self.assertEqual(closing, "  +++")
        self.assertIn("  - **Status:** Active", project)
        self.assertIn("  - **Outcome:** The demo is ready to present.", project)
        self.assertNotIn("**Status:**", action)
        self.assertEqual(
            re.search(r"\*\*Project:\*\* (\S+)", action)[1],
            re.search(r"\*\*ID:\*\* (\S+)", project)[1],
        )

    def test_checked_example_matches_linear_readback_and_preserves_fields_in_done(self):
        action, _ = self.examples("### Checklists in Next actions and Projects", "| Section")
        checked, done = self.examples("## Reconcile checked actions", "## Reconcile checked projects")
        original_lines = action.splitlines()
        self.assertEqual(
            [original_lines[0].replace("[ ]", "[X]", 1), "", "  >>> Details",
             *(line.replace("  - ", "  * ", 1) for line in original_lines[2:-1]),
             "", "  >>>"],
            checked.splitlines(),
        )
        title, _, _, ident, *fields, _, closing = checked.splitlines()
        extracted_id = ident.split("**ID:** ", 1)[1]
        self.assertEqual(closing, "  >>>")
        self.assertEqual(
            [f"- **{extracted_id}** · {title.removeprefix('- [X] ')}",
             *(field.replace("  * ", "  - ", 1) for field in fields)],
            done.splitlines(),
        )

    def test_contract_reads_legacy_and_direct_bullets_beside_details(self):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        for phrase in (
            "Existing UUID-first records, checkboxes with plain nested fields, and checkboxes with Details can coexist",
            "A legacy UUID-first next action is open; a legacy project's Status controls its state.",
            "both `[x]` and `[X]` for checked",
            "a Details block and some direct nested field bullets, read both and preserve the fields",
        ):
            self.assertIn(phrase, reference)

    def test_project_completion_keeps_its_section_and_does_not_complete_tasks(self):
        reference = (REFERENCES / "linear.md").read_text(encoding="utf-8")
        project_rules = reference.split("## Reconcile checked projects", 1)[1].split("## Filing", 1)[0]
        for phrase in (
            "one exact replacement in **Projects**",
            "Do not move the project to Done",
            "do not complete, unlink, or move any of its actions",
            "keep the checkbox checked for `Complete` and unchecked for `Active` or `On hold`",
            "require an explicit reopen before setting it Active",
            "Someday / Maybe keeps its existing format",
        ):
            self.assertIn(phrase, project_rules)
