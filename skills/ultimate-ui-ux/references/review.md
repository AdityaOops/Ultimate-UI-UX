# Review

## Evidence

1. Render at 375, 768 and 1440px, plus dark mode if it exists. Look at the pictures before reading the code.
2. `uiux.py check <path>` and, if you have a page to open, `uiux.py shoot <page>`.
3. Do the main task once with a mouse and once by keyboard. Trigger one error and recover.

Write your own judgement **before** reading the checker's output, so its list does not set your opinion.

## Judge

**Concept.** What will someone remember after three seconds? Cover the logo: whose product is this? Could a competitor use
this page? Is anything invented?

**Structure.** Is there one focal point per screen? Does the reading path end at the main action? Would this layout make
sense for different content? If yes, it was not designed for this.

**Surface.** Squint: does the hierarchy hold? Type steps, spacing groups, alignment, colour roles, image quality.

**Use.** States, keyboard, contrast, touch, long content, slow network, no more than about four choices at once.

**Motion.** Can you name why each thing moves?

## Score (new pages and full critiques)

1 to 5 each, with one sentence of evidence: **idea, memorability, craft, type and rhythm, completeness, usability**.

- Everything at 4 or above: ship.
- Idea below 4: go back to direction. Polishing does not add an idea.
- Otherwise fix the two weakest and score once more.

Report the real score. Do not round up.

## Severity

| Level | Meaning |
|---|---|
| P0 | blocks the task, excludes people, or states something false |
| P1 | hurts most users, or makes the whole thing read as a template |
| P2 | noticeable, worth fixing |
| P3 | polish |

Each finding: where, what is wrong, why it matters, the exact fix. Order by layer, then severity. Name what works too, so
it survives the fixes.

## Studio test

1. Would a good studio put its name on this? What would they change first?
2. Which three decisions would no template have made?
3. Where is the boldness spent? It should be one place.
4. What one thing would you remove? Remove it.

## After fixing

Compare with the previous version side by side. A version that clears every check but is duller is a regression. In a
redesign, confirm that no content, link or function was lost.

Depth: `library/impeccable/reference/critique-rubric.md` (heuristics, personas),
`library/no-slop-design/references/review-checklist.md`, `library/emil/skills/review-animations/STANDARDS.md`.
