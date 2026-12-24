# Plan Storyboard

`/plan-page` delivers the plan as one HTML file. It draws every planned
section as a component with its final copy, next to the reasoning for it. The
whole plan sits inside the same file as JSON, so there is no second plan
document to keep in step.

## Make the file

1. Copy `assets/storyboard-template.html` from the `/plan-page` skill to
   `work/storefront/plans/<store-id>/<page-slug>/storyboard.html`.
2. Replace only the `{}` inside `<script id="page-plan">` with the plan JSON.
   Never edit the styles or the drawing code, and never hand-write a frame.
   Write every `<` inside the JSON as `\u003c`.
3. Open it. A red bar at the top lists missing fields, unknown ids and
   placeholder text. Fix the JSON until the bar is gone.
4. Look at every frame in Phone and Desktop when a browser is available.
   When it is not, say that the frames were not checked by eye.
5. Show the file to the user the way the client allows: as an attached or
   opened file, or as a rendered HTML page. Some viewers block remote images;
   there, embed small previews as `data:` URIs. A client that cannot show HTML
   still gets the JSON, plus a short list of sections with their reasons.

The storyboard is a plan. It is not page source, a hosted draft or QA
evidence, and its markup is never copied into a page.

## Keys

| Key | Holds | Block in `plan-page.md` |
|---|---|---|
| `meta` | `title`, `summary`, `brand`, `traffic`, `goal` | shown at the top |
| `ads` | up to three `{image, text, alt}` from the user's own ads | optional |
| `look` | `background`, `text`, `muted`, `surface`, `line`, `button`, `button_text`, `radius`, `button_radius`, `heading_font`, `body_font`, `font_css`, copied from the selected theme | Design direction |
| `binding`, `page_type`, `strategy`, `consumer`, `design`, `template` | objects whose keys are the field names of the block | the block of the same name |
| `sections` | the frames, in page order | Section specification |
| `proof`, `offers`, `claims`, `message_match` | arrays of rows | the ledgers, Claim gate, Message match |
| `offer_stack`, `motion_presets`, `quiz`, `motion_brief` | only when the page has them | their own blocks |
| `assets` | image and video slots | Asset requirements |
| `open` | `{question, detail, owner, sections}` | Open decisions |
| `status` | `{state, blocking, approval}` | Plan status |

Ids stay stable through every revision: sections `S1`, proof `P1`, offers
`O1`, claims `C1`, assets `A1`.

Ledger rows use the plain column names: proof `id, type, fact, source,
product, rights, status, sections`; offers `id, offer, terms, eligibility,
dates, mechanic, source, status`; claims `id, claim, sections, status,
evidence, treatment`; assets `id, section, job, product, source, phone,
desktop, derivation, composition, palette, rights, preview, gap`.

`preview` is a URL of real media already found in the catalog. Leave it out
when nothing was found: the frame then draws a labelled empty slot. Never put
a generated or unrelated picture there. `gap` says what is still missing.

## Sections

Every section needs `id`, `name`, `job`, `component`, `question`, `why`,
`why_component`, `passed_on`, `phone`, `desktop` and `blocks`. Add
`interaction`, `proof`, `offers`, `claims` and `assets` where they apply.

- `component` is a plain name: Hero, Trust strip, Review quote, Review
  carousel, Steps, Comparison, Buy box, Bundle picker, FAQ. It names what the
  visitor sees. `/design-page` picks the island and its exact settings.
- `question` is what the visitor is asking at that point, in their words.
- `why` ties the section to evidence: the ad, a review, the current page or a
  policy. One to three short sentences.
- `why_component` says why this form suits the job. `passed_on` names the real
  alternative and why it lost. "Looks better" is not a reason.

Write the reasoning for the merchant, not for a developer: plain words, no
ids, no framework names. Do not repeat the copy that the frame already shows.

`layout` is `stack` (default), `split`, `strip`, `center` or `cover`. In
`split` and `cover`, images form one side and everything else the other; set
`side: true` on another block to move it across. On desktop the image side is
left unless `media_side` is `right`. On phone the image side comes second
unless `media_first` is true. Any block can take `only: "phone"` or
`only: "desktop"`.

| Block `type` | Fields |
|---|---|
| `eyebrow`, `text`, `note`, `rating` | `text` |
| `heading` | `text`, `size: "large"` for the main headline |
| `button` | `label`, `to` (the one destination or action) |
| `image`, `video` | `asset` |
| `list` | `items`: strings |
| `rows` | `items`: `{label, text}` |
| `steps` | `items`: `{title, text}` |
| `quote` | `text`, `by`, `stars`, `boxed` |
| `cards` | `items`: `{title, text, by, stars, price, was, asset}` for reviews, products or benefits |
| `options` | `items`: `{title, text, price, was, asset, button}`; the first is preselected and `button` relabels the section's button |
| `faq` | `items`: `{q, a}` |
| `table` | `head`, `items`: rows of cells |
| `chips` | `items`, `selected`: index, for variants or quiz answers |
| `form` | `items`: field labels |

Block text is the final customer-facing copy, verbatim. `stars: 5` only for a
review that has five stars.

## Example

```json
{
  "meta": {"title": "A page for the slow mornings ads", "summary": "Repeat the ad's promise, show how it brews, then ask for the order.", "brand": "Example Coffee", "traffic": "Meta ads, new visitors", "goal": "Add the starter bag to cart"},
  "look": {"background": "#ffffff", "text": "#1c1a17", "button": "#1c1a17", "button_text": "#ffffff"},
  "binding": {"Workspace": "Example", "Store": "example.com", "Theme": "Default", "Plan date": "2026-01-10", "Setup refresh": "2026-01-10"},
  "page_type": {"Type": "ad-landing-page", "Funnel stage": "tof"},
  "strategy": {"Goal": "Add the starter bag to cart"},
  "consumer": {"Primary visitor mode": "confirm"},
  "design": {"Visual thesis": "A quiet kitchen counter in morning light"},
  "sections": [
    {
      "id": "S1", "name": "Hero", "job": "Carry the ad's promise onto the first screen", "component": "Hero",
      "question": "Is this the coffee from the ad?",
      "why": "The ad promises a slower morning. The first line repeats it, so people know they are in the right place.",
      "why_component": "One still photo keeps the button on the first phone screen.",
      "passed_on": "A video hero. It loads slower and pushes the button down.",
      "layout": "split", "media_first": true, "media_side": "right",
      "phone": "Photo first, button inside the first screen.", "desktop": "Copy left, photo right.",
      "blocks": [
        {"type": "image", "asset": "A1"},
        {"type": "heading", "text": "Coffee for slow mornings", "size": "large"},
        {"type": "text", "text": "Whole beans, roasted to order in small batches."},
        {"type": "button", "label": "Add the starter bag, $18", "to": "Add the default variant to cart"},
        {"type": "note", "text": "Free returns on unopened bags within 30 days."}
      ],
      "proof": ["P1"], "offers": ["O1"], "claims": ["C1"], "assets": ["A1"]
    }
  ],
  "proof": [{"id": "P1", "type": "Policy", "fact": "Free returns, unopened, 30 days", "source": "Returns page, 2026-01-10", "status": "Verified", "sections": ["S1"]}],
  "offers": [{"id": "O1", "offer": "Starter bag", "terms": "$18, full price", "source": "Live catalog, 2026-01-10", "status": "Verified"}],
  "claims": [{"id": "C1", "claim": "Roasted to order", "sections": ["S1"], "status": "approved", "evidence": "Merchant, 2026-01-10", "treatment": "Ships as written"}],
  "assets": [{"id": "A1", "section": "S1", "job": "Show the bag in use", "source": "real-only", "phone": "5:4, 1350x1080", "desktop": "1:1, 1600x1600", "gap": "No in-use photo in the catalog yet"}],
  "template": {"Mode": "custom"},
  "open": [{"question": "Is there a photo of the bag in a kitchen?", "detail": "The first frame needs one. The catalog only has the bag on white.", "owner": "Merchant", "sections": ["S1"]}],
  "status": {"state": "PLAN_READY_FOR_APPROVAL", "blocking": "none", "approval": "pending"}
}
```

The example shortens the strategy blocks. A real plan fills in every field
that `plan-page.md` lists.

## Review and approval

Ask the user to answer by frame ("S3: use the other review"). Change the JSON,
save the same file, and name the frames that changed.

On explicit approval set `status.state` to `PLAN_APPROVED` and
`status.approval` to `<who> <ISO date>`, and save. Any later change to a
section, its copy, a claim, an offer or an asset job sets the state back to
`PLAN_READY_FOR_APPROVAL`. Hand the file path to the next skill.
