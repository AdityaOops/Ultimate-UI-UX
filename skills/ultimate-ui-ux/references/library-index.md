# Library index

The bundled sources, trimmed to guidance and working tools. Read one file for one question; do not load a whole folder.
Read files in place: their relative links resolve from their own folder. `GUIDE.md` is each source's original `SKILL.md`,
renamed so that only this skill registers.

| Need | Open |
|---|---|
| **Components** (React, AI, SaaS) | `affectui/guide/GUIDE.md`, `affectui/components/*.tsx`, `affectui/guide/references/items/<slug>.md` |
| **Layout and structure tells** | `design-anti-slop/patterns/structural.md` |
| Iterating on an accepted design | `design-anti-slop/workflows/iterative-polish.md` |
| **Self review** | `impeccable/reference/critique-rubric.md`, `audit.md`, `polish.md` |
| Bolder, quieter, simpler, more delightful | `impeccable/reference/bolder.md`, `quieter.md`, `distill.md`, `delight.md` |
| Type, colour or layout pass | `impeccable/reference/typeset.md`, `colorize.md`, `layout.md` |
| Edge cases, onboarding | `impeccable/reference/harden.md`, `onboard.md` |
| **UX rules and data** | `ui-ux-pro-max/references/quick-reference.md`; search with `scripts/uiux.py` |
| **Landing pages** | `taste/GUIDE.md`, `taste/references/sections.md`, `story.md`, `layouts.md`, `photos.md` |
| Copy | `taste/copywriting/GUIDE.md`, `taste/references/copy-tells.md`, `copy-voice.md` |
| Illustration, mascot, brand mark, print | `taste/subskills/*/GUIDE.md` |
| **Dashboards** | `no-slop-ui/GUIDE.md`, `no-slop-ui/references/banned-patterns.md`, `no-slop-ui/examples/review-checklist.md` |
| **Official Anthropic guidance** | `anthropic/frontend-design/GUIDE.md`, `anthropic/theme-factory/` |
| **Moodboard first** | `no-slop-design/references/moodboard.md`, `inspiration-sources.md`, `no-slop-design/templates/` |
| Design tokens | `no-slop-design/references/design-tokens.md`, `no-slop-design/templates/tokens/` |
| iOS and Android | `no-slop-design/references/mobile-ios.md`, `mobile-android.md` |
| UX patterns by screen | `no-slop-design/references/ux-patterns.md` |
| **Brand pages** | `hallmark/references/anatomy.md`, `layout.md`, `macrostructures.md`, `themes/<slug>.md`, `brand-truth.md` |
| Images and photo sourcing | `hallmark/references/imagery.md` |
| **Motion polish** | `emil/skills/animate/GUIDE.md`, `choreograph`, `gestures`, `review-animations`, `remove-animations` |
| **Springs and timed scenes** | `d3motion/references/motion-engine.md`, `interactions.md`, `ui-patterns.md`, `d3motion/scripts/d3motion-core.js`. Ignore `design-tokens.md`, its house style |
| Native feel, Swift, Expo | `emil/skills/apple-design`, `mobile-native`, `write-swift`, `animate-expo` |

## Left out, on purpose

These need tools or media that are not bundled. If a file calls them, skip the step:

- `impeccable` commands (its downloaded engine, live browser mode and hooks)
- `taste` scripts and its large photo, icon and scene kits
- `hallmark` theme pictures: use each theme's written description
- uploading to d3motion.pro: offer it, never do it unasked
- demo sites, tests and install scripts

The full originals are pinned in `library/SOURCES.txt`; run `uiux.py originals <folder>` to download them (about 600 MB, needs git).
