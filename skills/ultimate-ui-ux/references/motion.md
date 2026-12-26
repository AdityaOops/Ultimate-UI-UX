# Motion

Most interfaces improve when you remove animation. Decide in this order and stop at the first "no".

## 1. Should it move?

| Seen | Decision |
|---|---|
| 100+ times a day, or started by keyboard | no animation |
| Tens of times a day | barely visible, or none |
| Now and then: dialogs, drawers, toasts | standard |
| Rarely: onboarding, success, a first visit | room for delight |

## 2. Why?

Name one: feedback, showing where something came from, making a state change clear, avoiding a jump, explaining. Delight
counts only in the "rarely" row. No reason, no animation. Data people are reading never moves for style.

## 3. Tool

CSS transition, then `@starting-style` for entry, then CSS animation for fixed sequences, then WAAPI, then a motion
library for springs, gestures, layout and exit. Do not install a library for a fade.

## 4. Values

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);      /* entering, leaving, default */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);  /* moving on screen */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);   /* sheets and drawers */
```

| Element | Duration |
|---|---|
| Press feedback | 100 to 160ms |
| Tooltip, small popover | 125 to 200ms |
| Dropdown, select | 150 to 250ms |
| Dialog, drawer | 200 to 500ms |
| Toast | up to 400ms |

Everything else in a UI stays under 300ms. Reuse the project's own tokens when it has them. Never `ease-in` on UI: it
stalls at the moment the user is watching.

## 5. Craft

- Move `transform` and `opacity`. `clip-path` is fine; measured height only for accordions; small blur can hide a crossfade.
- Never start from `scale(0)`. Use 0.95 with opacity 0.
- Popovers and menus grow from their trigger. Dialogs stay centred.
- Press: `scale(0.97)` on `:active`. Hover: change colour, border or underline. No lift-and-scale on every card.
- Anything triggered quickly must be interruptible: transitions or springs, not keyframes.
- Leave the way it entered, usually faster.
- Springs for drag and gestures, bounce 0.1 to 0.3. No bounce on ordinary controls. Numbers: `motion-graphics.md`.
- Groups entering together: 30 to 80ms stagger, once.
- First tooltip waits; its neighbours open at once. No delay on keyboard focus.
- Gate hover movement with `@media (hover: hover) and (pointer: fine)`.

## 6. Pages

One authored moment beats ten small ones. No fade-up on every section. Never hide content until JavaScript runs. Never
hijack scrolling. Moving or auto-playing content needs a pause control. Demo scenes and video: `motion-graphics.md`.

## 7. Reduced motion

`prefers-reduced-motion: reduce` means gentler, not broken: keep short fades and colour changes, drop travel, parallax,
zoom and autoplay, and show the finished state.

## Review

Report findings as a table: before, after, why. Prefer fixes in this order: delete, shorten, fix the easing, fix the
origin, make it interruptible, move it to the GPU. Watch it at 10% speed.

Depth: `library/emil/skills/` (`animate`, `choreograph`, `gestures`, `animation-performance`, `review-animations`,
`animate-expo` for React Native). GSAP presets: `uiux.py search "<effect>" --domain gsap`.
