# Product motion types

Catalogue for `/product-motion`. Each type is one moment of 3 to 6 seconds
built from real product cut-outs. Pick one per page; an `offer-stamp` may
close any type as its last beat.

Timings are at 30 fps. "Route" says which build fits: A is live managed
motion on a page (the managed motion runtime), B is rendered video (the
motion video recipe).

## collage-pop

- **Job.** Show a wide, likeable range at once; playful, scrapbook energy.
- **Best fit.** Multi-variant ranges (flavours, shades, kits), bundle and
  collection heroes, launch reels. Brands with a casual voice.
- **Beats.** Headline settles (0 to 0.5 s). Items pop one by one, each a
  paper card or tinted tile, then the product springs up from below and
  lands with a slight tilt, then a tape label, then a handwritten note
  writes on (0.5 to 2.8 s, 0.2 to 0.25 s apart). Two or three badges slap
  on (2.2 to 3 s). Offer banner slides in with a CTA pill (3 to 3.6 s).
  Hold.
- **Layers per item.** Card, product, label, note, optional badge.
- **Build notes.** Grid of 2x3 or 2x2 on 4:5 and 9:16; 3x2 on 16:9. Card
  tint from the variant's own colour. Notes in a handwriting face only if
  the brand voice allows it; otherwise the theme's body face in italic.
- **Avoid.** More than 8 items; notes longer than 4 words; a ticker on a
  page (design rule N10 forbids marquees outside the announcement bar island; a ticker
  is fine in video).

## shelf-lineup

- **Job.** The range as a calm, premium row; choice at a glance.
- **Best fit.** Premium and minimal brands, fragrance, spirits, skincare
  ranges.
- **Beats.** Items slide in from one side along a shelf line, 0.12 s apart,
  each easing to rest with a tiny overshoot. Names fade in under each. The
  default or best-value item lifts 12 px with a soft glow. Hold.
- **Build notes.** One baseline, shared shadow plane. Works well live
  (route A) because it is light.

## bundle-build

- **Job.** Make bundle value obvious: these items go together and cost less
  together.
- **Best fit.** Kits, routines, build-a-box, starter sets.
- **Beats.** An open box or tray sits empty. Items drop in one by one with
  a small bounce, each with its name. The lid closes or a band wraps it.
  The real bundle saving appears last, from the Offer ledger.
- **Avoid.** Animated price counters (N10). Show the final price only, and
  only the live one.

## ingredient-orbit

- **Job.** Show what is inside: ingredients, botanicals, materials.
- **Best fit.** Food, beverage, supplements, skincare with a named hero
  ingredient.
- **Beats.** Product lands centre. Ingredient cut-outs (real photos or the
  brand's own illustrations) fly out from behind it to fixed positions in a
  loose ring, each with a short label line. Slow drift for the hold.
- **Claim gate.** Only ingredients on the label or spec sheet; no efficacy
  words beyond the approved label.

## exploded-layers

- **Job.** Show construction or what is in the box.
- **Best fit.** Devices, apparel layers, mattresses, multi-part kits.
- **Beats.** The assembled product separates along one axis into its
  layers or parts, labels draw on beside each, then it reassembles.
- **Build notes.** Needs layered real assets (or a 3D model through
  managed Three.js for route A).

## callout-draw

- **Job.** Prove quality with specific details.
- **Best fit.** Jewellery, bags, shoes, devices, anything bought on detail.
- **Beats.** Product holds still or slowly zooms toward a macro. Thin lines
  draw from a dot on each feature to a label pill, one at a time, 0.4 s
  apart. Three callouts maximum.
- **Build notes.** Same callout style as `conversion-carousel` so the page
  reads as one family. Check every dot lands on its feature after render.

## variant-swap

- **Job.** Let the viewer feel the choice of flavour, shade or scent.
- **Best fit.** 3 to 6 variants with distinct colours.
- **Beats.** One variant centre stage; the background colour and a short
  descriptor change with each swap (0.6 to 0.8 s each) as the next product
  slides in and the last one slides out. End on the hero or best-seller
  variant with all variants small in a row beneath.
- **Build notes.** Background colours from each variant's packaging,
  checked for text contrast.

## gift-reveal

- **Job.** Gift-ready, low effort for the giver.
- **Best fit.** Gift sets, festive boxes, hampers.
- **Beats.** Wrapped box; ribbon pulls or lid lifts; products rise out and
  fan into place; the gift message or delivery promise appears, only if it
  is in the ledger.
- **Assets.** Real packaging only. Never fake the box.

## scroll-turn

- **Job.** Show shape and finish under the viewer's control.
- **Best fit.** Hero products with a strong silhouette.
- **Beats.** The product rotates or tilts as the section scrolls (scrubbed,
  not timed), with two or three claims revealed at set scroll points.
- **Build notes.** Route A only: `data-mode="scroll"` with an image
  sequence or a managed Three.js model. Keep the section height modest on
  mobile; never trap scroll.

## turntable

- **Job.** The timed version of `scroll-turn` for video.
- **Beats.** One slow 360 degree turn or a 30 degree sway, with light
  sweeping across the surface.
- **Assets.** Needs real multi-angle photos or a merchant-approved 3D model.

## before-after-wipe

- **Job.** Show a visible result.
- **Best fit.** Cleaning, home, haircare, skincare.
- **Beats.** A vertical wipe reveals "after" over "before", pauses, and
  the product slides in beside the result.
- **Claim gate.** Real, unedited, consented before and after only. No
  generated results.

## offer-stamp

- **Job.** Land the offer or launch as the final beat.
- **Beats.** A banner or sticker slaps on with a quick overshoot and a
  1 to 3 degree tilt, then a CTA pill pops. 0.5 to 0.8 s in total.
- **Rule.** Exact live terms from the Offer ledger. On a page the real
  CTA is the page's own button; the stamp never replaces it.

## Combining

A brief may chain two types only when the second is `offer-stamp`. Any
other combination is two moments: pick the one that serves the point.
