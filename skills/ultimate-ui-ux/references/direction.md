# Direction

Turns a vague request into a point of view, before any layout exists.

## Why generic happens

A model with no constraints produces the average of its training data. Banning a font only moves the average to the next
font. Specific inputs are the only lasting fix, so spend the effort here.

## 1. Find the subject's world

Write down what physically and verbally belongs to this product: materials, tools, places, documents, sounds, jargon,
rituals. A bakery has flour bags, proofing baskets, a 4am start and a price board. A payroll tool has cut-off dates,
payslips and corrections. Distinctive choices come from this list.

If the user gave no subject, propose one concrete subject, audience and job, and say that you did.

## 2. Attributes

Choose three qualities the design must show, each with the failure sitting next to it.

- Specific beats generic: "unhurried" over "calm", "exacting" over "professional".
- Contestable: a good product could reasonably choose the opposite.
- "Clean, modern, minimal" describes everything, so it describes nothing.

## 3. References and moodboard

Collect 3 to 5 real references (6 to 10 for a full brand). For each: the source, the **one** thing you take, and what you
leave behind.

- At least one from outside UI: signage, packaging, print, architecture, film.
- At least one from the audience's own market, and one from outside the category.
- Prefer shipped products over concept shots.
- Never cite a reference you have not seen. If you cannot browse, work from the subject list and say so.

Then **remix**: the type discipline of A, the colour world of B, the density of C. One reference gives a copy.

Deliver a moodboard as an HTML page only when the user wants to choose a direction. A template is in
`library/no-slop-design/templates/moodboard.html`. Offer two directions that differ in kind, not two shades of one.

## 4. Ambition

| Level | Fits | Looks like |
|---|---|---|
| **Quiet** | tools, admin, docs, urgent tasks | nothing competes with the work; craft shows in speed and states |
| **Composed** | services, B2B, most shops | a strong first screen, varied sections, one entrance animation at most |
| **Expressive** | hotels, food, fashion, launches, culture | art-directed image, film or type at full scale |
| **Experimental** | festivals, portfolios, campaigns | the interaction is the page; needs time, budget and a fallback |

Decisions made on facts lean composed. Decisions made on feeling lean expressive. Quiet done well beats experimental done
badly. "Composed" still needs one bold move.

## 5. The bold move

Pick **one** for the first screen and check that it survives on a phone:

- **Type at poster scale**: the claim or name is the image.
- **A dominant picture**: photograph, product, diagram or drawing owning a third of the screen or more.
- **A colour field**: one saturated brand colour owning the view.
- **The product working**: a live, usable piece of it.

Vary the kind between projects. If your last page used giant type, use something else.

## 6. The signature interaction (Persuade)

Consider one interaction that answers the visitor's real question: a price estimate, open dates, a before-and-after, a
live demo. It gives a result in two steps, carries that result into the next action, works by keyboard, and has a static
fallback. Skip it when the page is genuinely just an announcement. It supports the page; it is not the whole design.

## 7. Write the plan, then attack it

Colours (4 to 6, named, with roles), typefaces with roles, layout sentence, ASCII wireframe, bold move, one principle.
Then ask:

- Would a neighbouring brief get this same plan? Change what matches.
- Which part came from habit? Name it and replace it, or give the reason it stays.
- Does it lean on an anti-AI costume (brutalist borders, grain, mono labels, giant italic serif)? Those are defaults now too.

Save the agreed direction to `DESIGN.md` when the project will have more than one screen. Template:
`library/no-slop-design/templates/DESIGN.md`. If one exists, follow it.

Depth: `library/no-slop-design/references/moodboard.md`, `expression-register.md`, `design-language.md`;
`library/anthropic/frontend-design/GUIDE.md`; `library/hallmark/references/direction.md`.
