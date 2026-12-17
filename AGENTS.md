# Repository guidance

- Skills live in `.agents/skills/<name>/`. Keep supporting references with each skill.
- `gtd-setup/references/workspace.md` is the single schema for the Notion workspace. `gtd-capture` and `gtd-weekly-review` read it by relative path. Change the schema there, then update `docs/workspace.md` to match.
- `gtd-setup/references/backend.md` handles backend discovery. `gtd-setup/references/linear.md` and `linear-template.md` define the private Linear document; update `docs/linear.md` with changes to that workflow.
- Store no workspace, document, or database ID, or personal record in this repository. The skills discover the setup through the connector.
- Keep the root README concise. User-facing detail goes in `docs/`.
- Read and follow sibling skills by a relative path from the file that mentions them, at least once per file. Use `[**name**](../name/SKILL.md)`, with another `../` from `references/`. Run `python3 scripts/check_skill_refs.py` to check references.
