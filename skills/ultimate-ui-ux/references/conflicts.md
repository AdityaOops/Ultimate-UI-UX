# Where the ten sources disagree

They were written separately and contradict each other in places. These are the settled answers. If a library file says
otherwise, follow this page.

| Question | Sources say | Settled |
|---|---|---|
| Inter and system fonts | no-slop-ui recommends Inter; most others reject it | Fine in Operate. In Persuade it needs a reason |
| Serifs | taste: only on request; hallmark and theme-factory use them freely | Allowed with a stated reason |
| Movement on controls | no-slop-ui: colour and opacity only, 100 to 200ms; emil: press scale, origin-aware popovers | Emil's values. High-frequency actions stay still |
| Dialog and dropdown entrance | no-slop-ui: none; emil: short scale and fade | Short scale and fade; none when opened by keyboard |
| Which properties to animate | most: transform and opacity only; impeccable: also blur, mask, shadow | Transform and opacity in UI. More only for a page's one authored moment, if it stays smooth |
| Bounce | no-slop-ui: never; emil: small, for gestures | Gestures and playful moments only |
| Border or shadow | no-slop-ui: 1px border; emil: soft transparent shadow | Match the project. New work: hairline in dense UI, soft shadow on layers that float |
| Pills | no-slop-ui: avoid; some hallmark themes use them | Fine when the direction chose them. Never as an unexamined default |
| Section count | taste: eight or more; hallmark: six to nine; no-slop-design: four to six | What the content needs, typically five to eight |
| Bento, glass, aurora, gradients | ui-ux-pro-max offers them as styles | Candidates only. They must pass the default check in step 3 |
| "Hero, features, CTA" patterns | ui-ux-pro-max suggests them | Use the visitor's job in `layout.md` instead |
| Ready palettes | no-slop-ui and ui-ux-pro-max list them, several with indigo or violet | Last resort for internal tools. Never for a brand page |
| Social proof sections | ui-ux-pro-max recommends them | Only with real, supplied proof |
| Missing headline | design-anti-slop leaves it empty; others use brackets | Visible bracketed placeholder, and tell the user |
| Trays around cards | affectUI's classic style puts a card on a tray; others ban nested cards | Allowed inside affectUI components. Prefer the `-clean` variant |
| Status dots | affectUI and dashboards use them; hallmark bans them | Only for a real, live status, with text beside it |
| Target size | 24px (WCAG), 44pt (Apple), 48dp (Material) | 44 and 48 for touch; 24 is the floor for dense pointer UI |
| How many questions | from one to five | One message, five topics, only what is unknown |
| Process files | several demand their own stamps, logs and folders | None required. `DESIGN.md` when the project has more than one screen |
| Sub-agents for review | impeccable requires two | Optional. Judge first, run the checker second |
