# UX rules

In order of harm when missed. Search the full rule set with `uiux.py search "<outcome>" --domain ux`.

## 1. Accessibility (WCAG 2.2 AA)

- Text 4.5:1; large text, icons, focus rings and field edges 3:1. Measure with `uiux.py contrast`.
- Native elements first: `button`, `a`, `label`, `dialog`, `details`, `table`. ARIA only fills gaps.
- Everything reachable and usable by keyboard, in visual order. Dialogs hold focus, close on Escape and return focus.
- Focus visible and not hidden behind sticky bars.
- One `h1`, no skipped heading levels, landmarks, a skip link, `lang` set.
- Alt text says what matters. Decorative images get `alt=""`.
- Dragging has a click or key alternative. Zoom is never disabled. Text at 200% still works.
- Status changes are announced without stealing focus.
- Password managers and paste work at sign-in.

## 2. Touch

- 44pt on iOS, 48dp on Android, at least 8px apart. Extend the hit area if the icon is small.
- Nothing available only on hover. Nothing available only by gesture.
- Respond visibly within 100ms.
- Respect safe areas, the back gesture and the keyboard covering inputs.

## 3. Speed

- Reserve space for images, fonts and late content. CLS under 0.1.
- Prioritise the main image; never lazy-load it. Lazy-load what is below.
- AVIF or WebP with `srcset`. Split code by route. Virtualise long lists.
- Update at once and roll back on failure when the action is safe.

## 4. Navigation

- People always know where they are, how they got here and how to go back. Back restores scroll and filters.
- Up to five items in a bottom bar, with labels. Same place on every screen.
- Meaningful states have a URL.
- Search forgives typos, and filters show what is active and how to clear it.

## 5. Flows

- Get people to a first real result quickly. Teach at the moment of need, let them skip.
- At most about four choices at a decision point. Hide the rest until needed.
- Sensible defaults. Do not make people remember something from another screen.
- Ask to sign up after showing value when possible.
- Say the total cost early. Allow guest checkout.
- Every multi-step flow has back, cancel and saved progress.

## 6. Break it on purpose

Longest name, no name, zero, one, ten thousand, slow network, offline, expired session, no permission, two tabs, double
click, German text (about 30% longer), right-to-left, large text size.

## Native

- Follow the platform before the brand: iOS Human Interface Guidelines, Android Material 3.
- System navigation, system back, Dynamic Type or `sp`, haptics for confirmation only.
- Do not ship a web layout inside an app.
- Read: `library/no-slop-design/references/mobile-ios.md`, `mobile-android.md`, `library/emil/skills/mobile-native/GUIDE.md`,
  `write-swift/GUIDE.md`, `animate-expo/GUIDE.md`.

## Your stack

`uiux.py search "<topic>" --stack react` (also nextjs, vue, svelte, astro, nuxtjs, angular, laravel, html-tailwind, shadcn,
swiftui, react-native, flutter, jetpack-compose, threejs, winui, wpf and others).

Depth: `library/ui-ux-pro-max/references/quick-reference.md`, `library/no-slop-design/references/accessibility.md`,
`library/impeccable/reference/harden.md`, `library/emil/skills/fix-layout-shift/GUIDE.md`, `break-ui/GUIDE.md`.
