# Third-party notices

This project includes files from the projects below. Their licenses require these notices to stay with the files.
Ultimate UI UX is independent. None of these authors made it, reviewed it or endorses it.

| Folder in `skills/ultimate-ui-ux/library/` | Source | License |
|---|---|---|
| `affectui` | [flohoeller/affectui](https://github.com/flohoeller/affectui), Florian Höller | MIT |
| `design-anti-slop` | [prathameshagrawal/design-anti-slop](https://github.com/prathameshagrawal/design-anti-slop), Prathamesh Agrawal | MIT, as stated in its README (the repository has no separate license file) |
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Paul Bakaus. Its own notices are in `impeccable/NOTICE.md` | Apache 2.0 |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), Next Level Builder | MIT |
| `taste` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), Leonxlnx | MIT |
| `no-slop-ui` | [LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui), Leo Stehlik | MIT |
| `anthropic` | [anthropics/skills](https://github.com/anthropics/skills), Anthropic (`frontend-design`, `theme-factory`) | Apache 2.0 |
| `no-slop-design` | [agshinrajabov/no-slop-design](https://github.com/agshinrajabov/no-slop-design), Agshin Rajabov and contributors | MIT |
| `hallmark` | [Nutlope/hallmark](https://github.com/Nutlope/hallmark), Hallmark contributors | MIT |
| `emil` | [emilkowalski/skills](https://github.com/emilkowalski/skills), Emil Kowalski | MIT |
| `d3motion` | [uxbyrishi/d3motion-pro-skill](https://github.com/uxbyrishi/d3motion-pro-skill), Copyright (c) 2026 D3 Motion (d3motion.pro) | MIT |

Exact versions are in `library/SOURCES.txt`. The license text sits in each folder.

## Changes made to the sources

- Only guidance and working tools were kept. Demo sites, tests, large media and installers were left out.
- Every `SKILL.md` was renamed `GUIDE.md`, and mentions of that file name inside the Markdown files were updated.
- A `hooks` block was removed from the front matter of `taste/GUIDE.md`, because the script it calls is not bundled.
- `no-slop-design/scripts/shoot.py` was changed to build file addresses in a way that works on Windows.
- `d3motion/scripts/d3motion-core.js`: `createSpring` now copies its preset, so overriding one spring no longer changes the rest.
- Hallmark's theme pictures and Anthropic's theme showcase PDF were removed.

`tools/build-library.sh` performs all of these steps, so they can be checked or repeated.

The files in `references/` and `SKILL.md` were newly written from the ideas in these sources.
Photographs listed by `uiux.py photos` are on Wikimedia Commons under the license shown beside each one.
