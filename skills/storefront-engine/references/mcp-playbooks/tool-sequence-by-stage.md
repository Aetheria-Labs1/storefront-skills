# Lexsis MCP Tool Sequence by Stage

Resolve unfamiliar schemas with exact router/action discovery. **R** is read,
**W** is reversible write, **$** spends credits, and **!** requires explicit
live-operation approval.

## Stage 0: Setup

| Order | Calls | Purpose |
|---|---|---|
| 1 | `lexsis_workspace.list`, `.get`, `.stores` | binding |
| 2 | `lexsis_brand.context`, `.brand_kit`, `.navigation` | brand context |
| 3 | `lexsis_brand.list_themes`, `.get_theme`; `lexsis_design.guide` | theme and design |
| 4 | paginated `lexsis_catalog.list`, batched `.get` | product map |
| 5 | `lexsis_catalog.reviews_status`, `.review_collections` | rules/proof availability |

Output: `work/storefront/setup.md` and the selected store's structured context
files.

## Stage 1: Plan Page

Identify the page type before template search.

| Order | Calls | Purpose |
|---|---|---|
| 1 | read setup context | brand, product map, personas, rules, theme |
| 2 | `lexsis_catalog.list`, `.get` | refresh selected products and media jobs |
| 3 | `lexsis_catalog.reviews_status`, `.review_collections`, `.reviews`, `.reviews_search` | proof and claims |
| 4 | `lexsis_template_library.search_page_kits` | after sections are planned |
| 5 | `.search_sections`, `.get_kit` | section fallback or selected kit |

Output: complete plan with final copy and asset requirements;
`PLAN_READY_FOR_APPROVAL`, then `PLAN_APPROVED`.

## Stage 1a: Visualize Page (Optional)

1. Read the approved plan, store design context, theme, and real product media.
2. Discover currently available image-generation/editing capabilities.
3. When Lexsis is used, call `lexsis_assets.capabilities`, then
   `lexsis_workspace.credits`, obtain batch approval, call
   `lexsis_drafts.asset_generate`, and inspect with `lexsis_assets.view`.
4. Import a retained external concept with `lexsis_asset_import.import` and
   mark it `concept-only`.

Output: ordered frames and `VISUAL_DIRECTION_APPROVED`, or
`VISUAL_DIRECTION_SKIPPED`.

## Stage 1b: Plan Assets

Run for every requirement:

| Order | Calls | Purpose | Gate |
|---|---|---|---|
| 1 | `lexsis_catalog.get` | exact real product/variant media | always |
| 2 | `lexsis_asset_library.search` | read-only existing-library candidates and search evidence | always; do not wait |
| 3 | `lexsis_assets.view` | crop, identity, fit, rights review | every candidate |
| 4 | `lexsis_asset_select.select` | user choice among fit-reviewed library candidates | only when user choice is needed; wait |
| 5 | `lexsis_asset_upload.upload` or `lexsis_asset_import.import` | merchant/external source | wait for completion |
| 6 | discover client capabilities; `lexsis_assets.capabilities` as fallback | choose production operation | missing eligible slot |
| 7 | `lexsis_workspace.credits` | known Lexsis cost | before paid generation |
| 8 | `lexsis_drafts.asset_generate` | approved fallback production | W $ |
| 9 | `lexsis_asset_import.import` | persist external output | before binding |
| 10 | `lexsis_assets.view` | final verification | every produced asset |

Output: permanent slot bindings and `ASSETS_READY`,
`ASSETS_PENDING_USER`, or `ASSETS_BLOCKED`.

## Stage 2: Design Page

1. Read `PLAN_APPROVED`, `ASSETS_READY`, and optional visual decisions.
2. Refresh theme and commerce facts.
3. Fetch selected kit/section source.
4. Resolve current islands and schemas.
5. Author and compile the complete page.
6. Create one `publish:false` hosted draft.
7. Review at 390, 768, and 1280 and repair with version-safe edits.

Output: `DRAFT_CREATED`, then `DESIGN_APPROVED`.

## Quiz capture alongside design and release

For `/quiz`, follow `references/quiz-authoring.md`. After saving a draft,
`lexsis_capture.quiz_inspect` (R) reads the immutable version and instance hash;
`lexsis_drafts.quiz_prepare` (W) prepares an inactive policy. Design QA includes
paths, real products/variants, responsive motion, focus, and reduced motion.

`lexsis_live_ops.quiz_activate` (W !) needs approval for that exact policy.
Publish the reviewed matching page version separately. After publication, verify
consent combinations, save/edit/reload/retry, and the Forms response using
`lexsis_capture.quiz_responses` and `.quiz_response` (R). Preview is not production
capture. `lexsis_live_ops.quiz_deactivate` (W !) stops collection without deleting
retained responses. Reuse explicit approval already given for the same scope.

## Review loop (after hosted QA)

See `review-loop.md`.

| Call | Type | Purpose |
|---|---|---|
| `lexsis_pages.review_feedback` | R | all open threads by section; cart threads have `target: "cart"` |
| `lexsis_build.get`, `.patch`, `.commit` | W | one edit for all page threads |
| `lexsis_cart.get`; `lexsis_drafts.cart_edit`, `.cart_promotions_edit` | W | fix cart threads in the cart profile, never in the page |
| `lexsis_drafts.review_apply_done` | W | reply and resolve per thread; a cart note names the new cart version |
| `lexsis_drafts.review_token_rotate` | W | only if a review or preview URL leaked |

## Stage 3: Publish and Experiment

| Call | Type | Purpose |
|---|---|---|
| `lexsis_live_ops.publish` | W ! | publish the named approved version; only the page changed |
| `lexsis_live_ops.cart_publish` | W ! | only the cart changed, or the cart was never published |
| `lexsis_live_ops.publish_with_cart` | W ! | page draft and cart draft in one commit; neither goes live if either fails |
| `lexsis_live_ops.cart_rollback`, `.rollback` | W ! | undo a joint publish to `previous.cart_version` and `previous.page_version`, then publish together again |
| `lexsis_analytics.signals`, `.overview`, `.breakdown` | R | what needs attention, totals against the previous period, traffic by UTM field, device or country |
| `lexsis_analytics.page`, `.timeseries` | R | performance read; `period` or `from`/`to` |
| `lexsis_analytics.attribution` | R | revenue by `group_by`; dates are `date_from`/`date_to` only |
| `lexsis_drafts.page_duplicate`, `.page_split_create` | W | draft challengers and the test |
| `lexsis_drafts.page_split_prepare` | W | freeze and render the arms; poll until ready |
| `lexsis_live_ops.page_split_control` | W ! | start, pause, resume, stop or pick the winner |
| `lexsis_analytics.experiment` | R | evaluate |
| `lexsis_live_ops.scale_winner` | W ! | legacy experiments only |

## Segments (on a published page)

See `segments.md`. A save is a draft; only the two `lexsis_live_ops` calls
change what visitors get.

| Order | Call | Type | Purpose |
|---|---|---|---|
| 1 | `lexsis_pages.page_audiences_get` | R | served rules, live `segment_links`, `section_ids`, and `draft` |
| 2 | `lexsis_pages.section_source` | R | source of each section a `replace` will change |
| 3 | `lexsis_drafts.page_audiences_set` (first save) or `lexsis_drafts.page_audiences_patch` (edits) | W | save the draft; read `draft.warnings` and fix `CLIENT_SIDE_SWAP:` |
| 4 | share each `draft.preview_links[].latest_url` and `draft.default_latest_url` | - | user reviews and comments on phone and desktop; wait for approval |
| 5 | `lexsis_live_ops.page_audiences_publish` | W ! | publish the reviewed `draft.revision_id` as `expected_revision`; `STALE_REVISION` if the draft was saved after the review |
| 6 | hand out `segment_links[].url` and `.ad_url` | - | live links, only after the publish |
| 7 | `lexsis_analytics.page_segments` | R | results against the holdout |

Every save in step 3 makes a new `draft.revision_id` and ends the earlier
preview links. After any re-save, repeat step 4 with the new links before
step 5.

`lexsis_drafts.page_audiences_clear` (W) saves an empty draft and
`lexsis_drafts.page_audiences_discard` (W) drops the draft. To undo a publish:
`lexsis_pages.page_audiences_history` (R), then
`lexsis_live_ops.page_audiences_restore` (W !) with the chosen `revision_id`.

## Invariants

- Asset search and view precede generation.
- External outputs are imported before binding.
- Concepts never fill production slots.
- `ASSETS_READY` requires permanent verified bindings.
- Page creation is not publication.
- A segment save is a draft. Preview links are for review; live segment
  links exist only after `lexsis_live_ops.page_audiences_publish`.
- No `lexsis_live_ops` call runs without explicit approval for the named
  resource and version.
