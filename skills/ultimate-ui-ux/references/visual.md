# Type, colour, surface, imagery

## Type

- One or two families with clear roles. A third only for code.
- **Persuade and Experience**: choose the display face for an attribute from the brief. Inter, Roboto, Poppins, Montserrat
  and system fonts read as no decision. Space Grotesk, Geist, Sora, Outfit and Instrument Serif are the second wave of the
  same habit. Any of them is fine with a real reason or when it is the brand's font.
- **Operate**: a neutral, highly legible sans is correct, including Inter or the system font. Spend attention on
  hierarchy and tabular numbers instead.
- A serif needs a reason: publishing, heritage, long reading, or the brand.
- Body 16 to 18px (14px is fine in dense tools), line height 1.5 to 1.65, 45 to 75 characters per line.
- Steps between sizes should be obvious: ratio about 1.2 for tools, 1.25 to 1.5 for pages. Use at least two distinct weights.
- Tighten large headings slightly, `-0.01em` to `-0.03em`. Never track out lower-case body text.
- `text-wrap: balance` on headings, `font-variant-numeric: tabular-nums` where numbers line up or change.
- Real quotes, apostrophes and ellipses.
- Mono is for code, data and measurements, not for atmosphere.
- Check that the font covers the language. Load only the weights you use, with `font-display: swap`.

`uiux.py scale` prints a fluid type scale. `uiux.py search "<mood>" --domain typography` lists pairings.

## Colour

- Take the palette from the subject: its material, light, packaging or place. Not from the category's stereotype.
- About 60/30/10: one dominant surface family, one support, one accent with a job.
- The accent belongs to the brand's hue. Do not import a blue or indigo button into a palette that has none.
- Tint neutrals slightly toward the brand hue, all in the same direction. No grey text on coloured backgrounds.
- Reserve red, amber and green for meaning, and never rely on colour alone.
- Build in OKLCH when you can; it keeps lightness steps even.
- Name tokens by role: `surface`, `surface-raised`, `ink`, `ink-muted`, `line`, `accent`, `on-accent`, `danger`.

**Dark mode** follows the setting: where, when and how long people use this. It is a second palette, not an inversion.
Avoid pure black with neon. Raise surfaces by lightness, soften accents, and check contrast again.

## Surface

- Reach for the cheapest separation that works: space, then a small surface shift, then a hairline, then a shadow.
- Radius has a hierarchy: controls smaller than cards, cards smaller than sheets. Nested inner radius is outer minus padding.
- Shadows have an offset and a soft blur, tinted toward the background. A coloured halo with no offset is a glow; remove it.
- Glass only over real imagery, for layers that float above content.
- Theme the parts browsers draw: selection, caret, focus ring, scrollbars, form controls.

## Imagery

Decide the anchor first: photograph, product, type as image, colour field, diagram, illustration or video. No photograph
is a valid answer when you can say why. No picture at all is usually the wrong answer for a place, food, people or a product.

- Real product screenshots beat built mock-ups. Build a mock only when the product cannot be reached, and at full fidelity.
- Every picture earns its place. Do not put one in every section.
- Use licensed or original images and credit where the licence asks. `uiux.py photos "<subject>"` lists Wikimedia Commons
  candidates with credits.
- One treatment across all images: light, crop, colour.
- No stock avatars beside invented quotes, no abstract 3D blobs, no illustrations assembled from SVG circles.
- A missing picture is a designed slot with its size and subject noted for the user, not a grey box.

## Icons

One family, one stroke weight, matched to the typeface. Use them for recognition (16 to 20px beside text), not to decorate
headings. No sparkles for AI, rockets for launch or lightning for speed. Icon-only buttons need an accessible name.
