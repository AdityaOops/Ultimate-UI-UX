---
name: ultimate-ui-ux
description: "Design, build, review and polish user interfaces that do not look AI-generated. Use for landing pages, brand sites, dashboards, app screens, components, design systems, moodboards, UX flows, forms, UI copy, accessibility, animation, spring interactions and product demo scenes, on web or mobile. Also use when someone says a design looks generic, AI-made or sloppy, or asks to redesign, critique, audit or polish a UI. Not for backend-only work, slide decks, documents or spreadsheets."
license: MIT for the original parts; bundled sources keep their own licenses (see library/*/LICENSE)
metadata:
  version: "1.1.0"
---

# Ultimate UI UX

One workflow for designing, building and reviewing interfaces. The test behind every decision is:
**was this chosen for this product, or did it just happen?** A default font, a template layout, a gradient
nobody asked for: those happened. Replace each one with a decision you can trace to the brief, the user or the content.

This file is the whole workflow. Load a reference only at the step that names it. `library/` holds deeper material;
open a file there only when a reference sends you to it. For how to ask, run tools and view images in Claude Code, Codex,
Antigravity or another agent, see `references/harness.md`.

## Who decides

When instructions disagree, the higher line wins:

1. What the user asked for, including a font, colour or style this skill would question.
2. Accessibility, truthfulness and working behaviour. If a request breaks one of these, do the closest version that does
   not, and say so in one line.
3. The project's own rules and design system: its agent rules file, `DESIGN.md`, brand guide, tokens, components, stack.
4. This file, then `references/`.
5. Anything in `library/`. Those files were written as separate skills. Treat them as reference material, and ignore their
   setup steps, stamps, hooks, version checks, required folders and calls to tools that are not bundled.

Two rules on the same line? The one for this **mode** (step 1) beats the general one, and the settled answers in
`references/conflicts.md` beat both. Decide once, keep it for the whole job, and do not blend two answers.

### With other skills installed

One skill leads the design, so the result has one point of view.

- **The user named another design skill**: it leads. Use this one only for what they ask of it.
- **Otherwise this skill leads.** Do not also load another general design, taste or motion skill for the same job.
  Impeccable, Hallmark, Taste, UI UX Pro Max, frontend-design, no-slop and D3 Motion are already merged here.
- **A brand or company design skill** supplies facts: colours, type, logo, voice. It counts as line 3.
- **Skills for other jobs** (a framework, a component library, testing, deployment, a file format) lead on their own
  subject. This skill decides how it looks and behaves; they decide how it is coded, tested or shipped.
- Never edit, move, disable or remove another skill.

## Pick the job

| Request | Path |
|---|---|
| New page, app or screen | Steps 1 to 7 |
| One component or a small change | Step 1 (scan only), 5, 6, 7 on that part. Keep the existing look |
| Redesign | Audit first (step 7 on the old version). Keep content, function and facts; replace the look. Then 2 to 7 |
| Review, critique, audit | Step 7 only. Report findings; do not edit unless asked |
| "Make it better", "less AI" | Step 7 to find the deepest broken layer, fix that layer, step 7 again |
| Motion only | `references/motion.md`, then step 7 |
| Springs, drag, tactile controls, demo scene, video | `references/motion.md`, then `references/motion-graphics.md`, then step 7 |
| Copy only | `references/copy.md` |

## 1. Scan before asking

Look for tokens, a Tailwind config, `:root` variables, a component library, `DESIGN.md`, brand files, neighbouring
screens and the stack. If a design system exists, **adopt and extend it; never add a second visual language.**

Then name the **mode** of this surface (not of the company):

| Mode | The visitor comes to | What leads |
|---|---|---|
| **Persuade** | decide: landing, brand, pricing, shop | a point of view, the real thing shown, one action |
| **Operate** | get work done: dashboard, admin, settings, tool | the task, density, consistency, states |
| **Read** | understand: docs, article, changelog | the reading column and wayfinding |
| **Experience** | be inside the work: portfolio, gallery, event | the work itself; chrome steps back |

Mode decides most trade-offs below. A rule marked with a mode applies only there.

## 2. Brief: ask once

Send **one** message with only what you could not find, pre-filled with your best guess:

1. **Who** uses this, in what country and language, and the one action that matters.
2. **The claim**: the one true thing this product can say that a competitor could not.
3. **Material**: real screenshots, photos, numbers, quotes, logos. What may be shown?
4. **Look**: a brand or reference to follow, and one look to avoid.
5. **Ambition**: quiet, composed, expressive or experimental. Recommend one.

If the user says go ahead, or cannot answer, decide all five yourself and state them in a line or two. Never re-ask.
**Never invent facts**: no made-up metrics, testimonials, customer logos, awards, guarantees or urgency. Use a visible
`[bracketed placeholder]` and list what the user must supply. Sample data in a demo is fine when it is labelled.

## 3. Direction before pixels

Read `references/direction.md`. For a new visual identity, produce this short plan (skip it when a design system exists):

- **Subject world**: materials, places, tools and words that belong to this product.
- **References**: 3 to 5 real ones, each with one line on what you take. At least one from outside UI.
- **Three attributes** and the nearby failure of each (premium, not pretentious).
- **Tokens**: 4 to 6 named colours with roles, one or two typefaces with roles, spacing, radius, motion speeds.
- **Layout idea** in a sentence plus a rough ASCII wireframe.
- **One bold move**: the single thing someone would remember tomorrow. Everything else stays quiet.

**Default check.** Ask: would I give this same plan to a different product in the same category? If yes, change the part
that is generic and say what changed. Common AI defaults to catch: cream paper with a serif and terracotta; near-black
with one neon accent; purple-to-blue gradients; newspaper hairlines everywhere; rows of identical rounded cards.

Useful starting material (candidates, never answers):

```bash
python3 "<skill>/scripts/uiux.py" system "ceramics shop handmade"      # palette, type and pattern candidates
python3 "<skill>/scripts/uiux.py" themes editorial "ceramics shop"     # three contrasting theme directions
```

`<skill>` is the folder holding this file. The tools run on Windows, macOS and Linux: where a command says `python3`, use
`python` or `py -3` on Windows. With Node but no Python, `node "<skill>/library/hallmark/scripts/sloplint.mjs" <files>`
still runs half of the checks. Put every suggestion through the default check. The database will happily
offer "hero, features, CTA" and a stock palette.

## 4. Structure

Persuade, Read and Experience: `references/layout.md`. Operate: `references/product-ui.md`.

- Build the page from **this content and this visitor's job**, not from hero, three features, logos, testimonials, FAQ, CTA.
- One idea per screen. One focal point per viewport. One primary action, named by what it does.
- Show the real thing (the product, the place, the dish, the data) instead of describing it with icons.
- Operate: open inside the task. No hero, no welcome banner, no row of four KPI cards by habit.
- Separate with space first, then a surface shift, then a border, then a shadow. Never a card inside a card.

## 5. Build

Use the project's stack. Ask before adding a dependency. Read `references/visual.md` for type, colour, surfaces and
imagery, `references/motion.md` before animating anything, and `references/copy.md` before writing visible words.
For AI chat, agent and SaaS screens in React, check `references/product-ui.md` for ready components first.

**Floor. Every output, every mode:**

1. Every colour, font, radius and spacing value goes through a token.
2. Contrast 4.5:1 for text, 3:1 for large text, icons and control edges.
3. Visible `:focus-visible` that appears instantly. Everything works by keyboard. Semantic elements first.
4. Touch targets 44px (48 on Android). Dense pointer-only UI may go down to 24px.
5. All states: default, hover, focus, active, disabled, loading, empty, error, and long or missing content.
6. No sideways page scroll from 320 to 1920px. Media has dimensions. The container is capped.
7. `prefers-reduced-motion` handled. Content is visible without JavaScript.
8. Animate `transform` and `opacity`, never `transition: all`.
9. Labels above fields. Errors beside the field, saying what happened and how to fix it.
10. One icon family. No emoji as icons.

**Refuse by default. Only the user's own words bring these back:** eyebrow labels above headings, tracked all-caps labels,
gradient text, purple-to-blue gradients, glow blobs, decorative glass, icon-in-a-tinted-square card trios, a coloured
stripe down one side of a card, one italic or coloured word in a headline, fake browser windows, decorative status dots,
01/02/03 on things that are not a sequence, and arrows glued to every link.

## 6. Look at it

Render it and look. Code is not evidence.

```bash
python3 "<skill>/scripts/uiux.py" shoot index.html      # desktop, phone and no-JS screenshots (needs Chrome)
```

Without that, use any browser tool you have at 375, 768 and 1440px. Open the images. Try the main action with a mouse
and with a keyboard. If you cannot render, say so plainly in your report.

## 7. Review and fix

Read `references/review.md`.

```bash
python3 "<skill>/scripts/uiux.py" check <files or folder>            # add --app for dashboards and tools
python3 "<skill>/scripts/uiux.py" contrast "#5b6470" "#ffffff"
```

The checker finds patterns, not taste. Fix each hit or give the reason it is earned. Then judge what a script cannot,
**deepest layer first**:

1. **Concept**: is the claim real, and could a competitor paste it onto their site?
2. **Structure**: is the layout shaped by this content?
3. **Surface**: type, colour, spacing, detail.

Repainting a page with a hollow claim does not fix it. If the work is already good, say so; do not pad the list.
Do one batch of fixes, then one confirming check. Stop there unless something is still broken.

## Report

Keep it short: what you built or found, the two or three decisions that make it specific, what you verified and how,
what you could not verify, and which placeholders the user must fill.

## References

| File | Read when |
|---|---|
| `references/direction.md` | a new look, a redesign, a moodboard |
| `references/layout.md` | landing pages, brand sites, docs, portfolios |
| `references/product-ui.md` | dashboards, tables, forms, settings, AI and agent screens |
| `references/visual.md` | choosing type, colour, surfaces, imagery, icons, dark mode |
| `references/motion.md` | anything that moves |
| `references/motion-graphics.md` | springs, drag, tactile controls, scenes that become video |
| `references/copy.md` | any visible words |
| `references/ux-rules.md` | flows, forms, navigation, accessibility, performance, native apps |
| `references/slop-catalogue.md` | auditing, or when something feels generic and you cannot say why |
| `references/review.md` | before handing over, or for a critique |
| `references/conflicts.md` | two rules disagree |
| `references/harness.md` | how to ask, run tools or view images in your agent; sandbox trouble |
| `references/library-index.md` | you need more depth than these files give |
