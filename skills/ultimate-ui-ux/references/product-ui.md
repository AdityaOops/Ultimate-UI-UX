# Product UI: dashboards, tools, forms, AI screens

The user came to finish something. Distinction shows as precision, not decoration.

## Before drawing

- Name the decision or action this screen supports. "Compare blocked releases and reassign one" is a screen. "Overview" is not.
- Look at the neighbouring screen and reuse its patterns. Breaking a pattern needs a user reason.
- Shape navigation around the product's real objects, not Dashboard / Analytics / Reports / Settings.

## Defaults where nothing is decided

| Part | Default |
|---|---|
| Sidebar | fixed, 240 to 260px, solid, one hairline; not a floating rounded shell |
| Controls | 32 to 40px tall with pointer, 44px for touch; radius 6 to 10px |
| Cards | only for repeated objects or a truly separate scope; radius 8 to 12px |
| Shadow | none, or up to `0 2px 8px rgb(0 0 0 / .08)`; more for layers that really float |
| Text | 14 to 16px, one sans family, tabular numbers |
| Spacing | 4, 8, 12, 16, 24, 32 |
| Colour | neutral shell plus one accent; status colours only for status. A committed brand colour in the shell is welcome |
| Title | one plain heading. No subtitle that repeats it |

You may add **one** signature move if it makes the job easier to see, such as service health as a transit map.

## Dashboards

- Start with the work: the queue, the exception, the thing that changed. Put metrics where they inform a decision.
- A number needs a unit, a period and a comparison, or it is decoration.
- Every chart answers a question you can say aloud. Otherwise delete it. No filler sparklines or rings.
- Totals agree with the rows after filtering. "2 of 8" explains a filter.
- Show how fresh the data is, and what failed to load.
- Charts: line for change, bar for comparison, no pie above about five parts. Label directly when possible. Never colour alone.
  `uiux.py search "<data>" --domain chart` for more.

## Tables

- Text left, numbers right, header aligned with its column. The first column identifies the row.
- Sticky header, visible sort, row hover, real pagination or virtual scrolling past about 50 rows.
- Row actions are visible or reachable by keyboard, not hover-only. Bulk actions appear on selection.
- Design empty, no results, loading, partial error, one row and very long text.

## Forms

- Label above the field. Placeholder is an example, never the label.
- One column. Ask only for what is needed now. Never ask twice for the same thing.
- Validate on blur or submit, not on each keystroke. Keep what the user typed.
- Long forms also get an error summary that receives focus and links to the fields.
- Right input type and `autocomplete`. Let people paste, including codes and passwords.
- Button names the result: "Send invoice". Show progress on it and prevent double submits.
- Prefer undo to "Are you sure?". For real destruction, name the item and the consequence.

## Feedback

- Under 300ms show nothing. Beyond a second use a skeleton that matches the content. Long work gets progress and a way out.
- Do not toast what the user can already see. Never print "Sent" unless it was.
- Nothing jumps: rows and cards keep their size across states.
- Empty states say what will be here and offer the first action.

## AI chat and agent screens

- Show what the agent is doing in plain steps, with stop always reachable.
- Anything with outside effects waits for approval that names the action, the target and the consequence.
- Tie answers to sources. Mark uncertainty and failure honestly.
- One moving element per message or card. Use real state, never a fake timer.
- Let people edit, retry, copy and undo.

**Ready components.** `library/affectui/` bundles free React 19 components, each a single `.tsx` file with no other
dependency: composer, message actions, tool-call and approval cards, tables, charts, inputs, toasts and more.

1. List `library/affectui/components/` and pick a file. `-clean` is the plain bordered style; use one style per app.
2. Read `library/affectui/guide/references/items/<slug>.md` for its props. Never guess a prop.
3. Copy the file in, set the tokens in `library/affectui/guide/theming.md`, and wire real state.

The guide also describes paid "Pro" items that are not bundled. Suggest one only if the user has that plan.
Not on React? Use the item docs for behaviour and build it in the project's stack.

Depth: `library/no-slop-ui/`, `library/impeccable/reference/operate.md`, `library/no-slop-design/references/ux-patterns.md`.
