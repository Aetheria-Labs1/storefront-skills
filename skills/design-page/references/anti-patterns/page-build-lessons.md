# Page build lessons

Rules from a live ad landing page (a combo-pack PDP for a pet food brand,
December 2026) where the merchant's review caught issues that our audit,
plan and design passes had missed. Each rule says which skill checks it.
`/audit` and `/optimize` score every row. `/plan-page`, `/plan-assets` and
`/design-page` apply the rows that name them.

Severity follows the other anti-pattern files: BLOCK stops approval, FAIL
needs a fix before publishing, and WARN is a review note.

## 1. First screen and buy path

| Id | Lesson | Rule | Check (390 x 844) | Sev | Owner |
| --- | --- | --- | --- | --- | --- |
| PL1 | The gallery filled the first screen and the Add to cart sat below it. The sticky bar only appeared after the hero, so a visitor saw no way to buy without scrolling. | When the primary CTA's top is below 844 px on first load, a sticky buy bar shows from load. `StickyBar` only shows after its target scrolls past and refuses negative offsets, so point `showAfter` at a 1 px `position: fixed; top: -20px` element. | Screenshot before any scroll: a CTA or a sticky buy bar is visible. | FAIL | plan-page, design-page, audit |
| PL2 | Once the bar showed from load, it doubled the main Add to cart button while that button was on screen. | Hide the sticky bar while any inline Add to cart is in the viewport, and show it again once that button leaves. If the brand has a WhatsApp, chat or phone line, show that contact button in the free spot (`https://wa.me/` or `api.whatsapp.com/send?phone=`), with a small "Talk to us" label. Never show the sticky bar and the contact button at the same time (MA5). | Scroll the inline CTA into view: the sticky bar is hidden. Scroll past it: the bar is back. | FAIL | design-page, audit |
| PL3 | The rating pill ("4.8 from 421 reviews") near the title was not a link. | A rating or review count in the hero links to the reviews section (`href="#<reviews-section-id>"`). Give the target a `scroll-margin-top` at least as tall as any fixed header. | Tap the pill: the reviews heading lands below the fixed header. | FAIL | design-page, audit |
| PL4 | Picking a pack size changed nothing a shopper could see above the cards. | Picking a variant or pack (a) shows a clear selected state on the option (ring, tick, fill), (b) switches the gallery to that pack's image, and (c) on mobile, when the gallery is off screen, scrolls back to the gallery. A headless `BuyBox` with a `syncKey` does not emit the scoped variant event that `ProductGallery` listens for, so drive the gallery from the section script. | Tap a pack below the gallery: the gallery scrolls into view showing that pack. | FAIL | design-page, audit |
| PL5 | The pack cards stacked a price, a compare-at price, a per-unit price, a discounted price, a discounted per-unit price and a description. | At most four price facts per option card: price, struck compare-at, one per-unit line, and one offer tag. Move descriptions out of small cards. | Count the numbers on each card. | WARN | plan-page, audit |

## 2. Section order and assets

| Id | Lesson | Rule | Check | Sev | Owner |
| --- | --- | --- | --- | --- | --- |
| PL6 | The proof that shows what is in the product (ingredients, a raw-to-bowl before/after) sat below the offer banner and the education sections. | On a selling page, the section that shows the product's inside or its transformation comes right after the trust strip, before offers, comparisons and education. Offer detail can follow, because the buy box already carries the offer. | List section order from the source. | WARN | plan-page, audit |
| PL7 | The brand had ready-made banners (an offer banner, a "what's NOT inside" banner, a comparison, a before/after) that the page never used. The hero gallery had about 34 images and the body sections had about 6. | Before planning sections, list the brand's existing creative from the asset library, the theme and its own PDP (banners, comparisons, ingredient cards, certificates, press marks). Each strong asset either gets a section or a recorded reason to leave it out. A gallery that holds more than three times as many images as the body is a finding. | Count images by section; list unused brand banners. | WARN | plan-page, plan-assets, audit |
| PL8 | A brand banner said the free gift came at ₹2,999, but the live cart gave it at ₹2,699. A free-toy gift the brand had dropped still showed in our copy. | Check every threshold, gift and discount in copy or in a brand image against the live cart on the day you build: add lines just under and just over the threshold. If a brand image shows an old number, recreate it with live text or leave it out. Gifts the brand has withdrawn come off the page, even when they still appear in older brand creative. | Offer ledger row cites a live cart check with a date. | BLOCK | plan-page, plan-assets, audit |
| PL9 | A press badge ("As seen on <TV show>") was redrawn as a custom badge, and the result did not look like the real mark. | Press, award and certification marks use the official artwork only (supplied, from the brand's site, or a public-domain original). Never redraw, retype or restyle a mark. Size it small, inside a plain container (a white circle or a chip). | `lexsis_assets.view` on each mark. | FAIL | plan-assets, design-page, audit |
| PL10 | The shared header and footer used a warm palette that wasn't the brand's, and the header had lost its links back to the store. | Shared header and footer use the store theme's own colours and logo treatment, and keep the store's main navigation and cart. A landing page that hides the navigation needs a recorded reason (for example, a single-offer page). | Compare the header and footer with the live storefront at 390 and 1280. | FAIL | design-page, audit |

## 3. Interaction quality

| Id | Lesson | Rule | Check | Sev | Owner |
| --- | --- | --- | --- | --- | --- |
| PL11 | The gallery lightbox opened as a small 16:9 box on a dim backdrop, had no zoom, and its dots were hard to see. | A product-image lightbox is full screen (100vw x 100dvh, opaque background), keeps each image's own aspect ratio, and supports pinch and double-tap zoom with pan (MA10). Its dots are visible on dark and the active one stands out. Arrows are hidden on mobile. | Open the lightbox at 390 and double-tap. | FAIL | design-page, audit |
| PL12 | Motion presets added to the page did nothing: the renderer's section lifecycle turned them off as "dom-growth" after the hero's islands added more than 1,000 nodes. | Hosted QA reads the console for section lifecycle warnings ("Disabled", "dom-growth"). A preset mounted on a section that trips the guard never runs. Move it to a section that doesn't, or build the moment with CSS keyframes and a plain scroll check. Re-query nodes that islands replace on hydration rather than keeping references to them. | Console has no lifecycle warnings for sections that carry motion. | FAIL | design-page |

## 4. After publishing

| Id | Lesson | Rule | Check | Sev | Owner |
| --- | --- | --- | --- | --- | --- |
| PL13 | Every per-ad segment patch went stale after the parent page was published (`structure_changed`), so ad visitors saw the default hero. | After each publish of a page with segments, read `stale_overrides` and re-anchor the stale patches before you report the publish as done. Follow "Re-anchoring patches after a publish" in the segments reference. Then open each segment link live. | Every `?lx_aud=<id>` link shows its own headline. | BLOCK | publish, ab-test, optimize |
