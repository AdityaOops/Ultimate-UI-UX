# Working in your agent

The workflow is the same everywhere. Only these details differ. Use the row for the agent you are running in.

| | Claude Code | Codex | Antigravity | Any other agent |
|---|---|---|---|---|
| User starts it with | `/ultimate-ui-ux` | `$ultimate-ui-ux` | `/ultimate-ui-ux` | "use the ultimate-ui-ux skill" |
| Installed in | `.claude/skills` | `.agents/skills` | `.agents/skills` | `.agents/skills` |
| Project rules to respect | `CLAUDE.md` | `AGENTS.md` | `AGENTS.md`, `GEMINI.md`, `.agents/rules` | its own rules file |

Folders are in the project or in the user's home folder. A plugin install lives elsewhere, so never hard-code one:
`<skill>` always means the folder this skill's `SKILL.md` was loaded from.

## Do each step with what you have

| Step | Best | Otherwise |
|---|---|---|
| Ask the brief | your question tool, all questions in one go | one plain message |
| No one can answer (automated run) | decide, and state the assumptions in the report | never stop and wait |
| Run a tool | the shell | follow the reference by hand and say the check was not run |
| Look at the page | `uiux.py shoot`, then open the PNG files with your image viewer | your built-in browser, or a browser tool |
| No way to see images | check the code against the floor, and say the look is unverified | |

## Sandboxes

- The tools read the skill folder and write only where you point them. Pass `--out` with a folder in the project or the
  system's temporary folder.
- Only `originals`, `photos --save` and `shoot` on a web address use the network. Everything else works offline.
- Chrome often cannot start inside a sandbox. If `shoot` fails for that reason, ask for approval to run that one command
  outside it. If refused, use another way to look, or report it as not checked.
- Do not install packages, browsers or dependencies just to run a check.

## Save context

Open `SKILL.md`, then only the reference its current step names. Never read all of `library/`: it is over a thousand files.
Find the one you need in `library-index.md`.
