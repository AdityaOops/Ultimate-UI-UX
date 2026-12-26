# Contributing

Bug reports and improvements are welcome. For a design rule, say which real page it would improve and how.

## Change something

1. Edit `skills/ultimate-ui-ux/SKILL.md`, `references/` or `scripts/`.
2. Run `python3 tests/test.py` (`python tests/test.py` on Windows). It uses temporary folders only.
3. Open a pull request. The same tests run on Windows, macOS and Linux.

## Rules of the house

- `SKILL.md` stays short. Detail goes in one reference, linked from the step that needs it.
- A rule says what to do, when, and what beats it. If it disagrees with another rule, settle it in
  `references/conflicts.md`.
- Keep the text neutral between agents. Anything specific to one agent goes in `references/harness.md`.
- Do not edit `library/` by hand. `tools/build-library.sh` creates it, so put changes there. A new source needs a license
  that allows sharing, its license file, and a line in `THIRD_PARTY_NOTICES.md`.
- The version number lives in `SKILL.md`, `package.json` and both files in `.claude-plugin/`. The tests check that they match.
