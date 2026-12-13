---
name: product-motion
description: Plan and build on-brand motion. Picks motion presets (confetti, fly to cart, free-shipping unlock, spin wheel, scratch card, countdown, low stock and more) for commerce moments, and builds one product animation (collage pop, lineup, bundle build and more) live on a page or as video for heroes, ads and reels. Use alone, or when /plan-page names a motion moment.
---

# Product motion

Requires `/setup` context for the workspace, store and theme. A page uses
the result through `/design-page` and stays an unpublished draft; publishing
stays with `/publish`.

A product animation is one short, choreographed moment that makes the
products feel desirable and makes one point. It is never decoration spread
across a page. `references/design-rules.md` N10 allows one orchestrated
moment per page; this skill designs and builds that moment, and it also
builds the same moment as a video for ads, reels and hero loops.

Two kinds of motion, chosen first:

- **Motion presets** for commerce moments: add-to-cart feedback, a cart goal,
  a quiz step, a real deadline or low stock, a game that reveals a code, a
  festive mood. They are JSON blocks the runtime animates. Follow
  `references/motion-presets.md` and skip the storyboard; go straight to
  "Presets" below.
- **A product animation**: the page's one orchestrated moment, or a video.
  Work in four phases: **understand → choose and storyboard → build → check
  and hand off**. Show the storyboard before you build, unless the person
  has told you to just go.

A page can have both: presets for the moments, one product animation for the
point.

## Presets

1. Map each moment to a preset with the table in
   `references/motion-presets.md`. Read `vibe://docs/motion-presets` for the
   exact params; note each preset's interaction kind (decorative, feedback,
   interactive) and what the shopper does.
2. Check the page budget (one game dialog, two decorative presets at once)
   and the truth rules: codes in the Offer ledger and in Shopify; stock,
   deadlines, points and counters from real data.
3. Write one `application/lexsis-motion-preset` block per moment, in its
   section, with a stable `data-motion-id`, and add the anchors it needs.
4. For interactive presets, decide what happens with the `lx:motion_result`
   (show a code, chain `points_float`, save to a wishlist app, end an
   offer) and write it into the plan or the section.
5. Compile; fix every `motion_preset*` finding. Hosted QA fires each trigger
   with reduced motion on and off (`/design-page`).

From `/plan-page` return the `## Motion presets` table; from `/design-page`
build the blocks; standalone, edit the draft through `/design-page` or
`/optimize`.

Invocation modes:

- **Standalone** (`/product-motion`): the person wants an animation for a
  page, a hero video, an ad or a reel. You own the brief, storyboard, build
  and render.
- **From `/plan-page`**: the plan's `Motion intent` names a type from this
  skill. Return the motion brief (Phase 2) for the plan. Do not build.
- **From `/design-page`**: the approved plan carries a motion brief. Build
  the page variant (Phase 3, route A) inside the draft, then return to
  `/design-page` for hosted review.

---

## Phase 1: Understand

Collect these before choosing a type. Look in `brand.md`, `design.md`,
`products.md`, the plan, the live page and any ad the traffic comes from.
Ask only for what you cannot find.

1. **The one point.** What should the viewer believe after 4 seconds: the
   range is wide, the bundle is good value, it is made of real ingredients,
   it is easy to use, it is new. One point per animation.
2. **Where it plays.** A page section (live), a hero loop (video on the
   page), a paid ad or a reel (video only). This picks the build route.
3. **The products.** Exact products and variants from
   `lexsis_catalog.list` and `lexsis_catalog.get`. Use 3 to 8 items; more
   reads as clutter at phone size.
4. **Real cut-outs.** Transparent packshots. Many Shopify stores already
   serve transparent PNGs: check the alpha channel of each catalog image
   before anything else. Then search `lexsis_asset_library.search` and view
   candidates with `lexsis_assets.view`. Follow `references/asset-prep.md`
   (Transparent Product Cutout) when a background must go. Never generate a product's appearance.
5. **Brand look.** Theme fonts, palette tokens, texture and voice from the
   selected theme and `brand.md`. The animation must look like the brand
   made it, not like Lexsis made it.
6. **Words on screen.** Every badge, stat, note and offer passes the claim
   gate in the plan (Proof ledger, Offer ledger) or, standalone, has a
   source you can name. No invented review counts, ratings, "bestseller" or
   prices that are not live.

---

## Phase 2: Choose a type and storyboard it

Pick one type from `references/motion-types.md`, which lists each type's
job, best fit, beats, timing and build notes. Quick picker:

| The point | Type |
|---|---|
| A wide, fun range | `collage-pop` or `shelf-lineup` |
| Bundle value | `bundle-build` |
| What is inside it | `ingredient-orbit` or `exploded-layers` |
| Quality and detail | `callout-draw` |
| Pick your flavour, shade or scent | `variant-swap` |
| Gift-ready | `gift-reveal` |
| Shape and finish | `scroll-turn` or `turntable` |
| Visible result | `before-after-wipe` |
| An offer or launch | `offer-stamp` (pairs with any type as the last beat) |

Then write the **motion brief**:

```markdown
## Motion brief
**Type.** <type id>
**Point.** <one sentence>
**Where.** page section <id> | hero loop | ad | reel
**Products.** <ordered list: product id, variant, cut-out asset>
**Beats.** <numbered beats with start time and duration, total 3 to 6 s>
**On-screen words.** <each with its ledger row or source>
**Look.** <fonts, palette roles, ground, texture, from the brand>
**End frame.** <what the last frame shows; it must work as a still>
**Reduced motion.** <the static frame shown instead>
**Formats.** <page | 16:9 | 4:5 | 9:16>
```

Choreography rules live in `references/motion-choreography.md`. The
essentials:

- 3 to 6 seconds for the whole moment; the end frame holds at least 1.5 s.
- One entrance direction for the hero items, staggered 0.15 to 0.3 s apart,
  each landing with a spring and a small squash or settle.
- Supporting layers (cards, labels, notes, badges) follow their product by
  0.1 to 0.5 s, so the eye reads product first, then the word.
- One accent beat at the end (offer, CTA, badge), never two.
- Text appears complete or writes on; it never jitters, bounces or scales
  from zero after the viewer starts reading.
- The end frame is the poster, the reduced-motion state and the thumbnail.
  Design it first.

Render the end frame and two mid frames as a storyboard (a contact sheet of
stills is enough) and get a yes before the full build. When called from
`/plan-page`, the brief goes into the plan and the storyboard is optional.

---

## Phase 3: Build

### Route A: live on a page (preferred for page sections)

Build with managed motion: `references/animation-system.md` is the runtime
contract and `references/motion-page-recipe.md` is a working template for
the staggered pop.

- Author the static end frame as normal section HTML and CSS first. It must
  be complete and readable without JavaScript.
- Add one `application/lexsis-motion` block with `data-mode="entrance"` (or
  `scroll` for `scroll-turn`), `data-capabilities="gsap visibility"` or
  `waapi visibility`, and `data-reduced-motion="static"`.
- Animate from offset states to the authored end state, so a failed module
  leaves the finished frame on screen.
- Prices, variant pickers, CTAs and cart controls never wait for the
  animation.
- Compile with `lexsis_pages.compile` (or the CLI `--dry-run`) and fix every
  `motion_*` finding before writing the draft.

### Route B: rendered video (hero loops, ads, reels)

Render with Remotion, or another code-driven renderer when Remotion is not
available. `references/motion-video-recipe.md` holds the project layout and
a component template for the staggered pop that adapts to every type.

- Render every requested format from one composition: 1080x1350 (4:5 feed
  and PDP), 1080x1920 (9:16 reels and stories), 1920x1080 (16:9 desktop
  hero).
- Keep a 70 px safe margin; on 9:16 keep words out of the top 250 px and
  bottom 300 px, where the platform UI sits.
- For a page hero loop follow `references/assets/video-rules.md`: silent,
  6 to 15 s seamless loop, up to 1.5 MB, MP4 and WebM, a poster image from
  the end frame, a visible pause button, and no autoplay under reduced
  motion or save-data.
- Upload with `lexsis_asset_upload.upload`, alt text naming the products
  and the point. New filenames for every revision.

Both routes may ship together: the live version on the page and the video
for the ads that point to it, so the ad and the page match.

---

## Phase 4: Check and hand off

Extract stills at 4 points (first item landed, mid, last item landed, end
frame) and make a contact sheet at phone size (360 to 430 px wide). Check:

- each product is the real product, sharp, with a consistent shadow;
- no layer covers a product face, a headline or a CTA at any moment;
- every word is readable at phone size and appears only when the
  animation has settled around it;
- every on-screen word matches its ledger row or source;
- the end frame works alone as a poster;
- the motion reads as the brand (fonts, colours, texture), not as a
  template.

For a page, also check the hosted draft at 390 and 1280 with reduced motion
on and off, through `/design-page` hosted review.

Return:

```text
Type: [type id]   Point: [one sentence]
Route: [page section id | video formats]
Assets: [cut-outs used, uploaded video and poster URLs]
Claims: [each on-screen claim and its source]
Checks: [contact sheet result, hosted review result or pending]
Next: [/design-page hosted review | /publish | ad upload by the person]
```

Never publish a page and never launch an ad from this skill.
