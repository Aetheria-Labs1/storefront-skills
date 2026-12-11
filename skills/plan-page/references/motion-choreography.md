# Motion choreography

Timing, easing and composition rules for `/product-motion`. These make the
difference between a moment that feels made by the brand and one that feels
like a template.

## Time

| Element | Duration |
|---|---|
| Whole moment | 3 to 6 s, plus a hold |
| End-frame hold | 1.5 s minimum (video); permanent (page) |
| One item entrance | 0.4 to 0.7 s to settle |
| Stagger between items | 0.15 to 0.3 s |
| Supporting layer after its item | 0.1 to 0.5 s |
| Badge or sticker pop | 0.25 to 0.4 s |
| Hover or tap feedback (page) | 0.12 to 0.2 s |

Faster than 0.15 s between items reads as one blob; slower than 0.35 s feels
like a slideshow.

## Easing

- Entrances: a spring with light overshoot (Remotion `spring` damping 9 to
  13, stiffness 140 to 200; GSAP `back.out(1.4)` or `elastic.out(1, 0.6)`
  for playful brands, `power3.out` or `expo.out` for premium brands).
- Exits and swaps: ease-in, about 70% of the entrance duration.
- Never linear motion for objects; linear is for tickers and scroll
  scrubbing only.

## Weight and personality

- Products land, they do not appear: a small squash on landing (scaleY 1.06
  to 0.96) or a settle rotation of 2 to 6 degrees.
- A soft, consistent drop shadow that grows as the item rises sells depth.
- Hold-state life on video only: a 2 to 4 px bob or slow drift. On a page
  the end state is still.
- Match energy to the brand voice: playful brands get bounce, tilt and
  handwriting; premium brands get slow eases, straight lines and space.

## Composition

- Design the end frame first. Every motion is a path into it.
- One entrance direction for the main items (usually up from below).
- Reading order: headline, then items left to right and top to bottom,
  then the accent beat.
- Keep products 35 to 55% of the frame height on 9:16 so they read on a
  phone.
- No layer covers a product face, a headline or a CTA at any frame.
- Texture (paper, grid, grain) is a background layer that never moves with
  the items.

## Text

- On-screen words come from the brief and pass the claim gate.
- Text arrives complete (fade and 10 to 20 px rise) or writes on with a
  clip wipe. It never bounces once readable.
- Minimum sizes at 1080 px wide: headline 70 px, labels 28 px, notes
  34 px. Check at phone size.

## Accessibility and performance (pages)

- `data-reduced-motion="static"` shows the end frame.
- Content is visible without the animation; animate from offsets to the
  authored state.
- Entrance motion runs once, when the section first becomes visible.
- No animated price counters, countdowns or fake stock signals.
