# Ultimate UI UX

One design skill for AI coding agents, built from ten open-source ones. It helps Claude Code, Codex, Cursor and similar
agents design, build and review interfaces that do not look AI-generated.

![Sample page: a bike repair shop with a live price picker](examples/bike-repair.png)

*A sample page made with the skill: [examples/bike-repair.html](examples/bike-repair.html)*

## Install

**One command, any system with Node 18+** (installs for Claude Code, and in `~/.agents/skills` for Codex, Cursor, Gemini CLI and others):

```bash
npx github:AdityaOops/Ultimate-UI-UX
```

**macOS or Linux without Node:**

```bash
curl -fsSL https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.sh | bash
```

**As a Claude Code plugin:**

```
/plugin marketplace add AdityaOops/Ultimate-UI-UX
/plugin install ultimate-ui-ux@ultimate-ui-ux
```

**With the skills CLI:** `npx skills add AdityaOops/Ultimate-UI-UX`

Pick one method. Options for the first two: `--project` installs into the current folder only, `--claude` or `--agents` picks one location,
`--uninstall` removes it. With `curl`, put options after `bash -s --`. Run the command again to update.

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

They need Python 3.8+. Node adds the craft checks, themes and photo search. Chrome is needed for screenshots.

## Good to know

- The install is about 14 MB. Large photo kits, demo sites and Impeccable's downloaded engine are not included.
  `scripts/fetch-originals.sh` downloads the full originals at the versions used here.
- affectUI's paid Pro components are not included.
- The checker finds known patterns. It cannot tell you a design is good.

## License

The original parts are MIT. Each bundled source keeps its own license, MIT or Apache 2.0. See [NOTICE.md](NOTICE.md).
This is an independent project, not endorsed by the authors of the ten sources.
