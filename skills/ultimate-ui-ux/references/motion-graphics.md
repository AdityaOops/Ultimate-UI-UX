# Springs, tactile controls and timed scenes

Read `motion.md` first: it decides **whether** something moves. This file covers two special jobs once the answer is yes.

| Job | Use |
|---|---|
| A control people grab, drag or throw, or a surface that changes shape | Part 1, springs |
| A demo, promo or loop that plays by itself or becomes a video | Part 2, timed scenes |
| Anything else in a UI (fade, menu, dialog, hover) | Go back to `motion.md`. A CSS transition is enough |

## Part 1. Springs

A spring keeps its speed when interrupted, so it suits anything a finger or pointer can redirect.

| Preset | Stiffness, damping | For | Overshoot |
|---|---|---|---|
| `follow` | 900, 50 | tracking the pointer | almost none |
| `fade` | 420, 32 | small slides of 4 to 8px | almost none |
| `soft` | 260, 24 | sheets, panels, shape changes | slight |
| `settle` | 280, 22 | letting go of a drag, snapping | slight |
| `lead` + `trail` | 620, 36 + 190, 19 | the two edges of a sliding highlight that stretches | slight |
| `pop` | 520, 16 | a rare celebration such as a like | large. Playful products only |

- Already have a motion library? Use its springs with these numbers. Otherwise copy what you need from
  `library/d3motion/scripts/d3motion-core.js` (`createSpring`, no dependencies).
- Step with the real time between frames, capped at 1/30 second, and stop the loop once the spring settles.
- Drive `transform` from the spring. Animate `width` and `height` only on one small, isolated element.
- Numbers that change use tabular figures and a fixed width. Expose the final value once to screen readers; hide the rolling
  digits with `aria-hidden`.
- With reduced motion, set the end value straight away or crossfade.
- Every drag needs a click or key alternative. Hold-to-confirm needs a keyboard hold and a plain way to cancel.

**Recipes.** `library/d3motion/references/interactions.md` describes 27: magnetic button, hold to confirm, morphing island,
stretchy tab bar, slider, number stepper, one-time code, file drop, plan switch and more. Choose one because the control
needs it. In Operate, prefer the quiet ones (stepper, code input, file drop, copy). At most one showpiece per screen.

## Part 2. Timed scenes and video

A scene that will be recorded must give the same picture for the same time, in any order.

1. Write one function, `renderAt(t)`, that sets **everything** from `t` in seconds.
2. Inside it use no `Date.now()`, `Math.random()`, frame counting, CSS transitions or CSS keyframes. Need variety? Use a
   fixed seed.
3. Preload fonts and images before the first frame.
4. Easing by role: `spring` for travel, `soft` for fades and colour, `io` for camera moves. All are in `d3motion-core.js`.
5. Crossfade a changed label or icon. Do not swap it at the halfway point.
6. A loop ends exactly where it starts. A demo holds its last picture for 1.5 to 2.5 seconds.

```js
window.d3Motion = { duration: 6, fps: 60, width: 1920, height: 1080, renderAt(t, canvas) { draw(t); return false; } };
```

Return `true` only when you painted into `canvas`. Scenes with this hook can be exported to MP4 on d3motion.pro, an outside
website: tell the user, and let them decide to upload. The same function also works locally: step `t` by `1 / fps`, take a
screenshot of each frame, and join them with `ffmpeg`.

- For a single `.html` file opened from disk, paste the helpers into a normal `<script>`. Browsers block module imports there.
- On a web page, a scene that plays by itself for more than five seconds needs a pause button. With reduced motion, show the
  finished picture.
- Tell one story: the state before, one action, the result. Everything else on stage holds still.
- Product demo with a cursor: move, arrive, wait 0.1 to 0.2 seconds, then change. The effect must follow the click. Cursor
  shapes, click ripple and camera zoom are in `library/d3motion/references/ui-patterns.md`, section 3.

**Check** `t = 0`, an early frame, the middle and the end. Then call `renderAt(3)`, `renderAt(0.5)`, `renderAt(3)`: the first
and last must match.

## What not to take from that library

It carries its own brand. Its blue accent, near-black surfaces, fixed fonts, numbered capital tags, per-topic accent colours
and "every card must feel alive" rule do not apply here. Take the motion maths; take the look from the brief.
