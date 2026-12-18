# Game islands

Playful reward islands: a shopper plays, wins a real offer and applies it to
the cart in one tap. Each island's props, parts and CSS variables are in its
live schema (`references/islands/<kebab-name>/schema.json`). Read the schema
before writing props; this page is for choosing and wiring them.

## When to use one

- Use a game for a reward the brand already funds: a shared discount code, a
  free gift, free shipping. Every code, gift and expiry goes through the
  Offer ledger like any other offer.
- At most one game per page, and only where the plan names a moment for it
  (a cart moment, a gift or launch page, a quiz-like finder). Never on a page
  whose job is a fast single-product purchase above the fold.
- No fake odds, fake timers or "you won" for a reward everyone gets. If every
  play wins the same thing, say so or use a plain offer. This is the
  dark-patterns rule, not a style preference.
- The pick runs in the browser, so codes in props are public. Use codes that
  are safe to share. One-time unique codes are not supported yet.

## Picking a game

| Goal | Island |
| --- | --- |
| Reveal a reward with a classic spin | `SpinWheel`, `SlotMachine` |
| Pick-one surprise | `MysteryBox`, `PeelSticker`, `PopBubbles` |
| Skill game, reward by score | `TapToCatch`, `MemoryFlip`, `GuessThePrice`, `ClawMachine`, `ShakeToWin` (mobile motion, hold fallback) |
| Daily return visits | `AdventCalendar` (one door per day) |
| Steps across pages (view, add, sign up) | `QuestChecklist` |
| Product finder that ends in a reward | `ThisOrThat` (swipe rounds), `PersonalityReveal` (questions to a persona and product) |
| Raise AOV in the cart | `UnlockLadder` (spend tiers), `PickGift` (choose a free gift at a spend), `BuildABox` (fill N slots, step discount) |

Prefer the cart-profile rewards (`/cart`) for always-on spend tiers;
`UnlockLadder` with `source: "auto"` mirrors them visually. Use a quiz
(`/quiz`) instead of `PersonalityReveal` when the recommendation itself is the
goal and no reward is involved.

## Offer block

A game never changes the cart itself. Every result card (and
`QuestChecklist`'s `reward`) takes an `offer` block:

```json
"offer": {
  "apply": "button",
  "offerId": "spring-spin-10",
  "expiresInMinutes": 30,
  "minSubtotal": 999
}
```

- `apply`: `button` (default) shows "Apply to cart"; `auto` applies when the
  card shows; `none` shows the code only.
- `giftVariantId`: a ProductVariant GID added as a gift line before the code.
- `minSubtotal`: below it the offer waits as `pending` and retries when the
  cart changes. Match the code's real minimum in Shopify.
- `messages` overrides the status texts (`applied`, `pending`, `saved`,
  `rejected`, `expired`, `expiresIn` with `{time}`).

The result is reported as `lx:offer_applied` with `status` `applied`,
`pending`, `saved` (no managed cart: stored for checkout or copied),
`rejected` (Shopify's message is shown) or `expired`. Other sections may
listen for `lx:offer_claimed` and `lx:offer_applied`; do not write custom
click handlers that apply codes.

## Look

- `iconStyle`: `line` (default for new islands, built-in line icons), `auto`
  (as configured, emoji allowed) or `none` (decorative faces hidden). Prefer
  `line` or brand images; emoji-heavy games read as generic.
- Faces (slices, symbols, prizes) take `emoji`, `image` (product shot or
  logo, with `alt`), `icon` or short `text`.
- Colours come from the brand: set `theme` and the game's own block
  (`wheel`, `machine`, `sheet`, `sticker`) from brand tokens, not defaults.
- The dialog is portalled to `<body>`: style it with
  `[data-lx-game-dialog="<Island>"] [data-part="..."]`, the launcher with
  the section id.
- Sound is synthesised and can be turned off with `sound.enabled: false`.
  Reduced motion skips animations and lands the result directly.

## Shopify plan limits

Cart-profile rewards run as a Shopify Discount Function. The public Lexsis AI
app runs it on every plan; a store on its own custom app needs Shopify Plus
or a development store. Check the store's capabilities warnings before
relying on milestone rewards. Discount codes work on every plan, so a game
that applies a code is the fallback.

## Events

`lx:game_open`, `lx:game_play`, `lx:game_result` (shell games),
`lx:offer_claimed`, `lx:offer_apply`, `lx:offer_applied`, `lx:offer_expired`,
plus per-island events such as `lx:ladder_unlock`, `lx:gift_picked`,
`lx:box_complete` and `lx:quest_complete`. They feed
analytics, so experiments can compare a game arm against a plain offer.
