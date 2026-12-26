# Settled conflicts

The library files were written separately and contradict each other in places. These are the final answers. If a library
file says otherwise, follow this page.

**Not listed here?** Go down this list and stop at the first line that decides it:

1. The order in `SKILL.md`, "Who decides".
2. The option that fits the mode: Persuade, Operate, Read or Experience.
3. The option more people can use.
4. The option that comes from this product's content.
5. The simpler option, and the one easier to undo.

Say the choice in one line if the user would notice it. Do not ask about it unless it changes what they get.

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
| Default look | d3motion: blue accent, near-black surfaces, Plus Jakarta Sans; others: from the subject | From the subject. No house style |
| Accent per topic | d3motion: green for finance, indigo for AI, rose for health | One accent from the brand. Status colours only for status |
| Springs or curves | d3motion: springs for all physical UI; emil: curves by default | Curves by default. Springs for drag, release and shape changes |
| Constant movement | d3motion: every card must feel alive; others: one moment | One moment on a page. Timed scenes may do more, within one story |
| Strong bounce (`pop`) | d3motion: icons, badges, code inputs | Rare celebrations in a playful product only |
| Animated blur | d3motion uses it in shape changes | At most 4px, on a small element, for a crossfade. Never on a page-size layer |
| Numbered or capital section tags | d3motion uses "01 · SOURCE" | Refused by default, as in step 5 |
| Several design skills installed | each claims to lead | "With other skills installed" in `SKILL.md` |
