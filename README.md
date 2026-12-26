# Ultimate UI UX

One design skill for AI coding agents, built from ten open-source ones. It helps Claude Code, Codex, Cursor and similar
agents design, build and review interfaces that do not look AI-generated.

![Sample page: a bike repair shop with a live price picker](examples/bike-repair.png)

*A sample page made with the skill: [examples/bike-repair.html](examples/bike-repair.html)*

## Install

Works on **Windows, macOS and Linux**. Pick one.

| You have | Run |
|---|---|
| **Node 18+ and Git, any system** | `npx github:AdityaOops/Ultimate-UI-UX` |
| **Windows**, nothing else needed | `irm https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.ps1 \| iex` in PowerShell |
| **Mac or Linux**, nothing else needed | `curl -fsSL https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.sh \| bash` in Terminal |

Each one installs the skill for Claude Code, and in `~/.agents/skills` for Codex, Cursor, Gemini CLI and others.
Run it again to update.

**As a Claude Code plugin instead:**

```
/plugin marketplace add AdityaOops/Ultimate-UI-UX
/plugin install ultimate-ui-ux@ultimate-ui-ux
```

**With the skills CLI:** `npx skills add AdityaOops/Ultimate-UI-UX`

<details>
<summary>Options and uninstall</summary>

| | npx | Windows PowerShell | Mac or Linux |
|---|---|---|---|
| This project only | `--project` | `-Project` | `--project` |
| Claude Code only | `--claude` | `-Claude` | `--claude` |
| Other agents only | `--agents` | `-Agents` | `--agents` |
| Remove it | `--uninstall` | `-Uninstall` | `--uninstall` |

Put npx options at the end of the command. For the other two:

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.ps1))) -Uninstall
```

```bash
curl -fsSL https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.sh | bash -s -- --uninstall
```

</details>

## Use

Start a new session and ask in plain words:

- "Use ultimate-ui-ux to design a landing page for my bakery."
- "This dashboard looks AI-made. Find out why and fix it."
- "Review this page and tell me what to change. Don't edit anything."
- "Make these animations feel better."

## What it does

It scans your project, asks one short set of questions, settles a direction, builds, looks at the rendered result, and
reviews it from the idea down to the details. The main file is short; deeper guidance loads only when needed.

| From | It takes |
|---|---|
| [affectUI](https://github.com/flohoeller/affectui) | ready React components for AI and SaaS screens |
| [design-anti-slop](https://github.com/prathameshagrawal/design-anti-slop) | fixing concept, then structure, then surface |
| [Impeccable](https://github.com/pbakaus/impeccable) | design modes and self review |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | searchable UX rules, palettes, type and stack notes |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | landing pages and plain copy |
| [No Slop UI](https://github.com/LeoStehlik/no-slop-ui) | dashboards, tables and forms |
| [Anthropic skills](https://github.com/anthropics/skills) | official frontend design guidance |
| [no-slop-design](https://github.com/agshinrajabov/no-slop-design) | moodboard first, tokens, screenshots |
| [Hallmark](https://github.com/Nutlope/hallmark) | brand pages, themes and craft checks |
| [Emil Kowalski's skills](https://github.com/emilkowalski/skills) | motion |

The ten contradict each other in places, on fonts, motion, section counts and more.
[conflicts.md](skills/ultimate-ui-ux/references/conflicts.md) lists each disagreement and the answer this skill uses.

## The tools

The agent runs these for you, and you can too, from `skills/ultimate-ui-ux`:

```bash
python3 scripts/uiux.py check page.html          # find AI-looking patterns; add --app for dashboards
python3 scripts/uiux.py shoot page.html          # desktop, phone and no-JavaScript screenshots
python3 scripts/uiux.py contrast "#555" "#fff"
python3 scripts/uiux.py search "error summary" --domain ux
python3 scripts/uiux.py doctor                   # what works on this machine
```

On Windows, type `python` or `py -3` instead of `python3`.

They need Python 3.9+. Node adds the craft checks, themes and photo search. Screenshots need Chrome, Edge or Chromium.
The design guidance itself works without any of them. `doctor` shows what is missing.

## Good to know

- The install is about 14 MB. Large photo kits, demo sites and Impeccable's downloaded engine are not included.
  `uiux.py originals` downloads the full originals at the versions used here.
- affectUI's paid Pro components are not included.
- The checker finds known patterns. It cannot tell you a design is good.

## License

The original parts are MIT. Each bundled source keeps its own license, MIT or Apache 2.0. See [NOTICE.md](NOTICE.md).
This is an independent project, not endorsed by the authors of the ten sources.
