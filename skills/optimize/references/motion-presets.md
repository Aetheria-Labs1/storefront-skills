# Motion presets

Named, validated micro-animations for commerce moments: confirming an add to
cart, crossing a free-shipping goal, a real deadline, a game that reveals a
code. The agent writes a small JSON block and Lexsis runs the animation; there
is no animation code to write or review.

Full per-preset reference (every param, range and default, generated from the
live catalog): MCP resource `vibe://docs/motion-presets`. Read it before
writing a block.

## Presets first

- Small UI moments (feedback, rewards, urgency, games, a festive mood) use a
  preset. Write custom `application/lexsis-motion` only when no preset fits.
- The page's one orchestrated product animation (design rule N10,
  `/product-motion` types such as `collage-pop`) is separate and stays custom
  managed motion. Presets do not count toward N10, but they follow the budget
  below.

## Authoring

```html
<script type="application/lexsis-motion-preset" data-motion-id="atc-confetti">
{ "preset": "confetti", "trigger": "add_to_cart", "limit": "once_per_session" }
</script>
```

- Put the block inside the section it belongs to. `data-motion-id` is unique
  on the page and stable across edits: analytics and experiments key on it.
- `trigger` is a name, or `{ "on": "<name>", "value": <value> }` for
  `cart_threshold` (subtotal), `scroll_depth` (%), `time_on_page` (s),
  `idle` (s) and `click` (anchor name).
- List only the params you change. Unknown keys and out-of-range values fail
  compile with a `motion_preset*` finding; fix every one before writing.
- Optional text params (codes, footnotes, labels) are off unless set.
- Targets are marked with `data-lx-motion-anchor="<name>"`. A missing anchor
  makes the preset do nothing.
- `limit`: `always` | `once_per_page` | `once_per_session`.
  `reduced_motion`: `simplified` (default) | `static`.

## Interaction kinds

| Kind | Meaning | Presets |
|---|---|---|
| decorative | Plays by itself; never the only carrier of information | `counter_roll`, `price_drop`, `nudge`, `ambient`, `sparkle_trail`, `countdown`, `low_stock`, `highlight` |
| feedback | Answers what the shopper just did | `confetti`, `fly_to_cart`, `progress_unlock`, `coin_burst`, `badge_unlock`, `step_check`, `points_float` |
| interactive | The shopper acts inside it (spin, scratch, open, tap) and it reports a result | `spin_wheel`, `scratch_card`, `gift_box`, `wishlist_burst` |

## Moment to preset

| Moment | First choice | Alternatives |
|---|---|---|
| Add to cart confirmed | `fly_to_cart` (cart icon visible) | `confetti`, `coin_burst` (cashback), `points_float` (loyalty) |
| Cart crosses a goal | `progress_unlock` on the bar (`cart_threshold`) | `badge_unlock`, `confetti` |
| Quiz answer or bundle slot picked | `step_check` (`click` on the control) | - |
| Quiz finished | `confetti` (`quiz_complete`) | `badge_unlock` |
| Capture form submitted | `gift_box` or `spin_wheel` with the welcome code (`form_submitted`) | `scratch_card` |
| Exit intent or long idle | `nudge` on the main CTA (`idle`, `exit_intent`) | one game for first-time visitors |
| Sale with a real end time | `countdown` | `price_drop` |
| Inventory really low | `low_stock` | - |
| Social numbers come into view | `counter_roll` | - |
| One key word in a headline | `highlight` | - |
| Save for later | `wishlist_burst` (`click` on the heart) | - |
| Festive campaign | `ambient` (diyas, snow, petals, hearts) | `confetti` fireworks on launch |
| Premium desktop hero | `sparkle_trail` on the hero CTA | - |

Social proof ("X bought this") is the `SocialProofPopup` island, which shows
real orders. Never imitate it with a preset.

## Anchors to add while designing

| Anchor | Used by |
|---|---|
| `product_image`, `cart_icon` | `fly_to_cart`, `coin_burst` |
| `progress_bar` | `progress_unlock` |
| `cta` | `nudge`, `countdown` (`on_end: "disable_cta"`) |
| `counter` | `counter_roll` |
| `old_price`, `new_price` | `price_drop` |
| `badge_slot` | `badge_unlock` (`placement: "anchor"`) |
| `scratch_area` | `scratch_card` (`placement: "inline"`) |
| `countdown` | `countdown` |
| `stock` with `data-lx-stock="<real count>"` | `low_stock` |
| `points` | `points_float` bump target |
| `wishlist` (a button) | `wishlist_burst` |
| `highlight` (an inline span) | `highlight` |

## Results and chaining

Every play sends `lx:motion_play { motion_id, preset, trigger, section_id, reduced }`.
These presets also send `lx:motion_result`:

| Preset | Result |
|---|---|
| `spin_wheel` | `{ motion_id, preset, segment, label, code }` |
| `scratch_card` | `{ motion_id, preset, revealed, label, code }` |
| `gift_box` | `{ motion_id, preset, label, code }` |
| `wishlist_burst` | `{ motion_id, preset, saved }` |
| `countdown` | `{ motion_id, preset, expired: true }` |

- Chain moments by playing another preset by id:
  `dispatchEvent(new CustomEvent("lx:motion:play", { detail: { id: "wheel-points" } }))`
  from a managed motion module that listens for the first preset's result.
  Give the chained preset `"trigger": "manual"`.
- `wishlist_burst` only animates and reports; pair it with the store's real
  wishlist app, or leave it out.
- In an experiment, compare plays and results per `data-motion-id`.

## Budget per page

- One game dialog (`spin_wheel`, `scratch_card`, `gift_box`) at most, with
  `limit: "once_per_session"`.
- At most two decorative presets visible at the same time; one `nudge`
  target; one `countdown`.
- `ambient` never over product photos or checkout controls; give it a
  duration on long pages.

## Truth rules (claim gate)

- Codes shown by a preset exist in Shopify and appear in the Offer ledger.
- Stock counts, deadlines, points, cashback and counters come from the store
  or the brand, with a ledger row. `low_stock` reads the real count from
  `data-lx-stock`; never hard-code a scarce number.
- `countdown` in `visitor` mode is only for offers that really are per
  visitor.

## Accessibility

- Keep `reduced_motion: "simplified"` unless the brand asks otherwise.
- Games, `countdown`, `low_stock` and `wishlist_burst` still run under
  reduced motion, without movement, because they carry state.
- A price, code or deadline is always readable as text, never only through
  motion.

## Plan block (for `/plan-page` and `/optimize`)

```markdown
## Motion presets
| Section | Moment | Preset | Trigger | Key params | Anchors | Ledger rows |
|---|---|---|---|---|---|---|
| buy-box | add to cart | fly_to_cart | add_to_cart | - | product_image, cart_icon | - |
| cart-bar | free shipping | progress_unlock | cart_threshold 999 | stamp_text "Free shipping unlocked" | progress_bar | OFFER-2 |
```

## QA (for `/design-page` hosted review)

- Compile shows no `motion_preset*` findings.
- Every anchor a block uses exists in the hosted draft.
- Fire each trigger on the hosted draft (add to cart, cart goal, quiz,
  scroll) and confirm the preset plays once per its limit.
- With reduced motion on, nothing travels, and games still open.
- No preset covers a price, headline or CTA at 390 px.
