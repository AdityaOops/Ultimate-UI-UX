# Layout for pages people read or decide on

For dashboards and tools use `product-ui.md`.

## Start from the visitor's job

| Job | Put first | Sections that belong | Ends with |
|---|---|---|---|
| Try software | the product at work | one real workflow, how it fits their stack, price | start, with what happens next |
| Buy a thing | the thing, price, options | close-ups, use, how it is made, delivery terms | the offer again |
| Book | dates or slots | the room, menu or timetable, prices, how to get there | hours, address, booking |
| Attend | date, place, tickets | line-up, schedule, tiers, travel | tickets or the mailing list |
| Visit | today's hours, address | what is on now, what is next | visit details |
| Hire | the work | selected projects with role and result, how you work | contact |
| Subscribe | name, one line, field | a real sample issue, who writes it, archive | the archive or the field |

Fuller version: `library/hallmark/references/anatomy.md`.

## First screen

- Headline, one sentence, primary action and the thing itself visible at 1280 by 800 without scrolling.
- Headline of about seven words. One supporting sentence. One action, two at most.
- Put the real thing there: an actual screen, dish, room or record with plausible contents. Not an abstract mock-up.
- The brand should be recognisable with the logo covered.
- Size with `svh` or `dvh`, never `vh`.

Centred is fine when what sits below it is real and specific. The template is the combination: pill badge, centred
headline, two vague buttons, faded logos.

## Sections

- As many as the content needs. Five to eight is typical; a thin brief gets fewer. Never fill a quota.
- Each section answers one new question and gives evidence.
- No two neighbours share a skeleton. Vary composition, scale and density.
- Around 80 words on any one screen.
- Keep a section heading closer to its content than to the section above it.

Compositions to draw from: split, full-width showcase, unequal grid, bento with one clear lead tile, hairline rows, table,
steps with real pictures, statement, colour band, form, horizontal rail with the next item cut off, pinned visual with
scrolling panels, switcher, index, schedule, offer. Measurements for each are in `library/hallmark/references/layout.md`.

**Three equal cards** only when there are three true peers, each with a real picture or a claim a competitor could not
copy. **Bento** only when the facts are unequal and one leads. **Numbers** only when supplied. **Logos** only when real,
few, and with a word on what they use it for. **One** real, sourced quote beats a carousel.

## Grid and rhythm

- 4 or 8px base. Pick a spacing scale and keep to it. Tight inside groups, generous between them.
- Cap and centre the container. On very wide screens the margins grow, not the line length.
- Grid tracks that hold media use `minmax(0, 1fr)`.
- Left-align by default. Centre short display moments only.
- Prefer hierarchy from size, weight and space over boxes.

## Phone

- Recompose, do not just stack. The bold move and the main action come first.
- Check at 320 and 375px: headline breaks, button labels on one line, no sideways scroll.
- Tables become labelled rows, or scroll inside their own box with a visible cue.
- Body text at least 16px. Inputs at least 16px, or iOS zooms.

## Docs and articles

The reading column stays calm: 60 to 75 characters, real contrast, nothing moving behind text. Identity goes in the
frame: masthead, navigation, headings, code and table styling. The reader always knows where they are and what is next.
