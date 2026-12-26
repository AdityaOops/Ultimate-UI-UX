<p align="center">
  <img src="assets/banner.png" alt="Ultimate UI UX. A design skill for AI coding agents. Every choice gets a reason." width="100%">
</p>

<p align="center">
  <a href="https://github.com/AdityaOops/Ultimate-UI-UX/actions/workflows/test.yml"><img src="https://github.com/AdityaOops/Ultimate-UI-UX/actions/workflows/test.yml/badge.svg?branch=main" alt="Test status"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-1B1710" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/runs%20on-Windows%20%7C%20macOS%20%7C%20Linux-1B1710" alt="Runs on Windows, macOS and Linux">
</p>

<p align="center">
  <a href="#install">Install</a> &nbsp; <a href="#use-it">Use it</a> &nbsp; <a href="#how-it-decides">How it decides</a> &nbsp;
  <a href="#tools">Tools</a> &nbsp; <a href="#troubleshooting">Troubleshooting</a>
</p>

AI agents tend to build the same page every time: a purple gradient, three icon cards, a vague headline. **Ultimate UI UX**
teaches your agent to work like a designer. It learns who the page is for, picks a direction, builds it, looks at the
result, and fixes what is weak.

It works in **Claude Code, Codex, Antigravity** and other agents that read the
[Agent Skills](https://agentskills.io) format.

## Install

Run one command. It sets up every agent at once. Run it again to update.

**Windows** (PowerShell)

```powershell
irm https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.ps1 | iex
```

**Mac or Linux** (Terminal)

```bash
curl -fsSL https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.sh | bash
```

**Any system with Node 18+ and Git**

```bash
npx github:AdityaOops/Ultimate-UI-UX
```

Then start a new session in your agent.

<details>
<summary><b>Install as a plugin instead</b></summary>

<br>

Use this **or** a command above, not both, or your agent will list the skill twice.

Claude Code:

```
/plugin marketplace add AdityaOops/Ultimate-UI-UX
/plugin install ultimate-ui-ux@ultimate-ui-ux
```

Codex:

```bash
codex plugin marketplace add AdityaOops/Ultimate-UI-UX
codex plugin add ultimate-ui-ux@ultimate-ui-ux
```

</details>

<details>
<summary><b>One project only, one agent only, or uninstall</b></summary>

<br>

| | npx, Mac and Linux | Windows PowerShell |
|---|---|---|
| This project only | `--project` | `-Project` |
| Claude Code only | `--claude` | `-Claude` |
| Codex, Antigravity and others only | `--agents` | `-Agents` |
| Uninstall | `--uninstall` | `-Uninstall` |

Add the option like this:

```bash
npx github:AdityaOops/Ultimate-UI-UX --uninstall
```

```bash
curl -fsSL https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.sh | bash -s -- --uninstall
```

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.ps1))) -Uninstall
```

The installer only replaces or removes its own folder, never another skill.

</details>

## Use it

| Agent | Start it with | Installed in |
|---|---|---|
| **Claude Code** | `/ultimate-ui-ux`, or just ask | `~/.claude/skills` |
| **Codex** | `$ultimate-ui-ux` | `~/.agents/skills` |
| **Antigravity** | `/ultimate-ui-ux`, or just ask | `~/.agents/skills` |
| **Cursor, Gemini CLI and others** | "Use the ultimate-ui-ux skill to..." | `~/.agents/skills` |

Then say what you want in plain words:

- *Design a landing page for my bakery.*
- *This dashboard looks AI-made. Find out why and fix it.*
- *Review this page and tell me what to change. Don't edit anything.*
- *Make this slider feel good to drag.*
- *Build a six-second product demo I can turn into a video.*

![A bike repair shop page: the headline What's your bike doing?, buttons to pick the problem, and a live price](examples/bike-repair.png)

*Made with the skill. [See the source.](examples/bike-repair.html)*

## What it covers

| Area | Includes |
|---|---|
| **Pages** | landing pages, brand sites, shops, portfolios, docs |
| **Product UI** | dashboards, tables, forms, settings, AI chat and agent screens |
| **Look** | type, colour, layout, imagery, icons, dark mode, design tokens |
| **Motion** | transitions, springs, drag, tactile controls, demo scenes for video |
| **Words** | headlines, buttons, errors, empty states |
| **UX** | accessibility, touch, flows, speed, iOS and Android |
| **Review** | scored critique, a pattern checker, screenshots |

## How it works

1. **Scan** the project for an existing design system.
2. **Ask** once, only for what it could not find.
3. **Choose a direction** that belongs to this product.
4. **Structure** the page around what the visitor came to do.
5. **Build** in your stack.
6. **Look** at the result on desktop and phone.
7. **Review** it and fix the weakest part first.

Small jobs skip steps. A button change does not start a brand workshop, and a review never edits your files.

## How it decides

When two instructions disagree, the higher one wins:

1. **You.** What you ask for beats any rule here.
2. **People using it.** Accessible, truthful, working.
3. **Your project.** Its rules, brand, components and stack.
4. **This skill.**
5. **The reference library.**

**Other skills installed?** One skill leads the design. If you name another design skill, that one leads. Skills for other
jobs, such as testing or a framework, keep their own subject. `doctor` (below) lists any that overlap.

Known disagreements, such as springs or curves and borders or shadows, are settled in
[conflicts.md](skills/ultimate-ui-ux/references/conflicts.md).

## Tools

Your agent runs these. You can too, from the installed `ultimate-ui-ux` folder. On Windows, type `python` instead of
`python3`.

| Command | What it does |
|---|---|
| `python3 scripts/uiux.py check page.html` | finds AI-looking patterns. Add `--app` for dashboards |
| `python3 scripts/uiux.py shoot page.html` | desktop, phone and no-JavaScript screenshots |
| `python3 scripts/uiux.py contrast "#555" "#fff"` | measures contrast |
| `python3 scripts/uiux.py search "error summary" --domain ux` | searches the UX rules |
| `python3 scripts/uiux.py doctor` | shows what works on your machine, and overlapping skills |

They need Python 3.9 or later. Node adds more checks, and screenshots need Chrome, Edge or Chromium. The design guidance
works without any of them.

## Troubleshooting

<details>
<summary><b>My agent does not use the skill</b></summary>

<br>

Start a new session, then call it by name as shown under [Use it](#use-it). Codex shows its model only skill names by
default, so naming it is the most reliable way. To have a project always use it, add this line to its `AGENTS.md`, or
`CLAUDE.md` for Claude Code:

```
For any interface work, use the ultimate-ui-ux skill.
```

</details>

<details>
<summary><b>The skill appears twice</b></summary>

<br>

It is installed both as a plugin and by command, or both for you and for the project. Remove one.

</details>

<details>
<summary><b>Screenshots fail</b></summary>

<br>

Run `doctor`. If Chrome is missing, install it or set `CHROME` to its full path. If your agent runs in a sandbox, approve the
one command it asks about.

</details>

<details>
<summary><b>"Something else is already there"</b></summary>

<br>

A different folder already uses the name `ultimate-ui-ux`. The installer leaves it alone. Move it, then run the command again.

</details>

## What is in this repo

```
skills/ultimate-ui-ux/
  SKILL.md         the workflow, read first
  references/      one short guide per topic, read when needed
  library/         deeper material, components and data
  scripts/         the tools
install.ps1        Windows installer
install.sh         Mac and Linux installer
installer/         npx installer
tests/             run on Windows, macOS and Linux for every change
```

Want to improve it? See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE). Bundled third-party files keep their own licenses: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
