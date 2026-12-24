# Segments: one page, a version per audience

A segment is a group of visitors who see their own version of one page. It is
personalization, not a test: the first matching rule wins, and a visitor no
rule matches sees the page as published. A segment changes only the sections
it overrides; it is never a copy of the page.

## Segment or test

The full list of test methods and when to use each is the Choose the Method
table in `references/ab-testing.md`.

- Use a segment when a known audience (a Klaviyo list, a retargeting
  campaign, returning visitors) needs a different message, offer or proof.
- Personalize a small audience; do not test it. It will not reach a verdict.
- Never use UTMs as A/B arms. To test inside one audience, create a
  `lexsis_drafts.page_split_create` test with `audience`; see
  `references/ab-testing.md`.
- Test arms served on `/e/` links render without segment overrides. The
  page's own URL still applies them.
- Ad traffic that needs both a page test and a message per ad: follow "Page
  test and per-ad message" in `references/ab-testing.md`. In short: while ads
  point at an `/e/` link, build no segments for them; give each ad its
  message through an audience-scoped test or its own arm page; after a
  winner, stop the test, add segments with a holdout, then point each ad at
  its segment's `ad_url` or let a campaign-level UTM rule route it.

## Which link or rule

Ads have two routes, and both are normal. Pick per segment; one page can use
both.

| Traffic | Use | The brand changes |
|---|---|---|
| Ads: a whole campaign or ad set (retargeting, TOF/BOF, a source) | A UTM rule with `starts_with` or `contains` | Nothing if it already sends those UTMs; otherwise it sets them once, at campaign or ad-set level |
| Ads: per creative or per ad message | `segment_links[].ad_url` | That ad's website URL. UTMs and the ad account's URL parameters stay |
| Klaviyo, WhatsApp, SMS, QA | `segment_links[].url` | Nothing else |
| Not ad traffic (returning, saved cart, first-touch source) | A visitor rule | Nothing |

Before proposing any rule, read what the traffic really carries:
`lexsis_analytics.breakdown` over the last 30 days with `dimension`
`campaign`, then `utm_content`, then `utm_term` (and `device` or `country`
when the audience depends on them), with `page_id` for this page.

- Build each rule from values that appear in those rows, not from guessed
  names.
- Prefer `starts_with` or `contains` on a naming pattern the rows share over
  listing campaigns one by one.
- A row with `value_truncated: true` shows only the first 120 characters
  of the value: match it with `starts_with`, never `equals`.
- Never build a segment on a `low_sample` value.
- With each proposed segment, state the sessions its rule would have matched
  in that window.

If `breakdown` is unavailable (see "Analytics: Read Before Asking" in
`references/lexsis-mcp-contract.md`), read the ad account's URL parameters
and its campaign and ad names: through an ads connector when one is connected
(for Meta, the `url_tags` on the creatives), otherwise ask the user. Use the
same sources for ads that have not run yet. Then pick per segment. Use a UTM rule
when the segment is campaign-level: one rule covers every ad in the campaign,
including ads added later. Use `ad_url` when the segment belongs to one ad.

Never ask a brand to rewrite UTMs ad by ad. A brand may tag a campaign or ad
set (for example `utm_campaign=rt_...` for retargeting) when it wants a
campaign-level segment.

When `lx_aud` and UTMs are both on a URL, `lx_aud` wins on that click. A
later visit that lands with UTMs and no `lx_aud` is a new landing, decided by
the UTM rules. A UTM that appears twice on a URL is matched on its first
value.

State these to the user with the links:

- The link is the Lexsis page URL (a connected custom domain or
  `/a/lp/<handle>`). The Shopify `/pages/<handle>` copy has no segments.
- One ad carries a test (`/e/` link) or a segment, not both.
- The browser keeps the segment for 30 days. On a page that also has a
  visitor rule the link works on the click and is not remembered. QA the
  default page with `default_preview_url` or a private window.
- These links exist only for published segments. A draft has preview links
  instead, and those are for review only.

## Write a segment version

Segments need a published page. Overrides target `section_ids`, and those
exist only for the sections of the published version. Publish the page first
(with approval), then write segments.

A segment is built as a draft, reviewed on preview links, and published only
after the user approves it. `lexsis_drafts.page_audiences_set` never changes
what a visitor sees. Only `lexsis_live_ops.page_audiences_publish` and
`lexsis_live_ops.page_audiences_restore` do.

1. Read `lexsis_pages.page_audiences_get`. `audiences`, `segment_links` and
   the top-level `default_preview_url` describe what visitors get today.
   `draft` is the unpublished config (`revision_id`, `audiences`,
   `updated_at`, `created_by`, `warnings`, `preview_links`,
   `default_preview_url`, `preview_expires_at`), and
   `has_unpublished_changes` says whether it differs from what is served.
   Also read `holdout_pct`, `holdout_effective`, `holdout_reason` and
   `section_ids` (the published sections an override can target). An
   unpublished page has no `section_ids`. When a draft already exists, tell
   the user, and start from `draft.audiences` instead of `audiences` so its
   changes are not lost.
2. Define the audience with conditions. Campaign: `utm_source`, `utm_medium`,
   `utm_campaign`, `utm_content`, `utm_term` with `equals`, `starts_with` or
   `contains`. Visitor: `visitor_type` (`new` or `returning`), `visit_number`,
   `days_since_last_visit`, `days_since_first_visit`, `first_touch_source`,
   `has_saved_cart`, `is_known`. Every segment needs at least one condition. A segment
   reached only by its link gets one that no real traffic matches:
   `utm_campaign` `equals` `lexsis-<segment id>`. A UTM rule under "Which
   link or rule" above matches a campaign naming convention with
   `starts_with` rather than listing campaigns one by one. Put the most specific rule
   first.
3. Write the version as overrides on published sections: `patch`
   (`section_id` and `blocks`), `replace` (`section_id` and `section`),
   `hide` (`section_id`), `insert_after` (`section_id` and a `section` with
   a new unique `id`), or `move` (`section_id` and `after_section_id`). Use
   `patch` for copy, image and link changes (see "Patch: change single
   elements"). Give every override section its
   own `css`; the page's compiled CSS may not cover new markup. Follow
   "Segment copy is server-rendered" and "Override rules" below.
4. Keep brand identity and true product facts. Every claim, review, offer and
   asset in an override meets the same proof, offer and asset rules as the
   base page.
5. Save the draft. To change one rule, add or remove one, or fix the same
   text in several versions, use `lexsis_drafts.page_audiences_patch` (see
   "Editing one version" below): it sends only the change. Use
   `lexsis_drafts.page_audiences_set` only for a first save or a full
   rewrite: it replaces the draft's whole setup, so send every rule to keep
   and the current `holdout_pct`. Pass `expected_updated_at` (`draft.updated_at` from step 1)
   when a draft existed; a 409 with `error_code: STALE_DRAFT` means someone
   changed the draft since: read it again, merge, and save again. The
   response has `status: "draft"`, `live: false`, `next_step` and `draft`.
   Every save makes a new revision: `draft.revision_id` changes and each
   pinned `url` of the earlier save stops working, but each `latest_url`
   keeps working and shows the new draft. Publish only the
   `draft.revision_id` of the latest save. A save replies with `rule_ids`
   in place of the rules; read rules with `lexsis_pages.page_audiences_get`
   and `rule_ids` (pass `full: true` on a save only when you need them all).
   Its `segment_links` still describe what is published, not this draft. An
   override that names a section the published page does not have fails the
   save with `error_code: INVALID_OVERRIDE`: fix each `errors[].path` using
   `valid_section_ids` and save again. A `patch` that names an element the
   section does not have fails with `error_code: UNKNOWN_BLOCKS`: read the
   section's elements again and use the ids in `section_blocks`.
6. Read `draft.warnings`. Fix every warning that starts with
   `CLIENT_SIDE_SWAP:` (see "Segment copy is server-rendered") and save
   again; publish refuses a draft that has one. A warning that starts with
   `Publishing will be refused:` means a test depends on a rule the draft
   drops or changes: keep that rule or tell the user the test must end
   first. Relay every other warning to the user (a `replace` that drops
   islands, a page that is an arm of an active test).
7. QA the draft on its preview links, at phone and desktop widths:
   `draft.preview_links[]` (`segment_id`, `name`, `url`, `latest_url`), one
   per segment, and `draft.default_preview_url` / `draft.default_latest_url`,
   the same page with no segment. Check the
   hero text, the section order and that the buy box works. The copy must be
   right in the first paint, with no text change and no layout shift after
   load.
8. Give the user each `latest_url` as a list of segment name and link, plus
   `draft.default_latest_url`, and ask them to review on a phone and on
   desktop. Say these facts with the links: they always show the page's
   current draft, so later fixes appear on the same link (a few seconds
   after a save); they open the comment box, so the user can comment on the
   page; they last 90 days, and show the live page once the draft is
   published or discarded. The pinned `url` (7 days, this revision only)
   is for when the user approves one exact revision;
   opening one does not put the browser in the segment, is not counted in
   analytics and is never held out. Preview links are for review only.
   Never put one in an ad or a send.
9. Wait for the user's explicit approval to publish the segments on that
   page. Approval of a plan or of the copy is not approval to publish. If
   the draft is saved again after the review, the approval no longer
   holds: read the new `draft.revision_id`, ask the user to look again at
   the same `latest_url` links, and ask again.
10. Publish with `lexsis_live_ops.page_audiences_publish`:
    `expected_revision` is the `draft.revision_id` the user reviewed, and
    `change_note` (optional, up to 200 characters) says what changed. The
    segments are live from the next render. Errors: `NO_DRAFT` (nothing to
    publish; save a draft first), `STALE_REVISION` (the draft was saved again or
    replaced after the review, so it is not the revision the user
    reviewed: read it, share its new preview links, ask again), `AUDIENCE_IN_USE` (a draft, running or paused test depends on a
    rule the publish would drop or change; keep the rule or end the test),
    `CLIENT_SIDE_SWAP` (rewrite the override as a `replace`, save, review
    and publish again). Send `allow_client_swap: true` only when the script
    is genuinely interactive and the user, told that it shifts the layout,
    asks for exactly that.
11. Only now give the user the live links, from the publish response, as a
    list of segment name and link: `segment_links[].ad_url` for a segment
    that is per ad (paste it as that ad's website URL and change nothing
    else) and `segment_links[].url` for Klaviyo, WhatsApp and SMS sends.
    Either link puts everyone who opens it in the segment, whatever UTMs sit
    next to it; the holdout still applies. Live links exist only for
    published segments and are the only links to use in sends and ads.
12. Check each live link once in a fresh incognito window. A browser
    remembers the segment it landed in for 30 days (for the tab only where
    storage consent is missing) and reloads the plain URL into it. When a
    visitor is reloaded into a remembered or visitor-rule segment, the page
    is hidden for that moment (at most 2.5 seconds) so the default version
    does not flash first. To see the default page in such a browser, open
    the top-level `default_preview_url` (the page with `?lx_aud=default`).

`lexsis_drafts.page_audiences_discard` drops the draft and its preview links
stop working; what visitors get does not change.
`lexsis_drafts.page_audiences_clear` saves a draft with no rules: the
segments are removed only when that draft is published, with the same
approval as any publish.

### Undo a publish

1. Read `lexsis_pages.page_audiences_history`: the draft and every config the
   page has served, newest first. Each entry has `revision_id`, `status`,
   `created_by`, `change_note`, dates, the segment ids and names, and
   `holdout_pct`. The entry with status `published` is served now. An
   earlier config that a later publish replaced is the one to restore.
2. Show the user the revision to go back to and wait for explicit approval.
3. Call `lexsis_live_ops.page_audiences_restore` with that `revision_id`. It
   serves that config again from the next render, as a new revision. The
   current draft is kept. `AUDIENCE_IN_USE` means a test depends on rules the
   restore would drop or change.

### Editing one version

`lexsis_drafts.page_audiences_patch` takes `ops`, applied in order, all or
nothing, then checked like a full save. Rules you do not name are stored
unchanged. Pass `expected_updated_at` (`draft.updated_at`) when a draft
exists.

- `upsert_rule`: a whole rule; replaces the rule with that id, or adds it at
  the end.
- `remove_rule`: `rule_id`.
- `edit_override`: `rule_ids`, `section_id`, `field` (`css`, `html` or
  `js`), `find`, `replace`, optional `all`. One call fixes the same text in
  every listed version. `find` must occur exactly once in each, unless
  `all: true`.

Errors (nothing is saved): `UNKNOWN_RULE`, `UNKNOWN_OVERRIDE`,
`FIND_NOT_FOUND`, `FIND_NOT_UNIQUE` name the op and rule;
`EXPECTED_UPDATED_AT_REQUIRED`; `STALE_DRAFT` as for a full save. `html`
edits act on the stored, compiled markup: to add or change an
`<lx-island>`, upsert the whole rule.

```json
{
  "action": "page_audiences_patch",
  "args": {
    "page_id": "<page_id>",
    "expected_updated_at": "<draft.updated_at>",
    "ops": [
      {
        "op": "edit_override",
        "rule_ids": ["pc-winter-combo", "pc-kit-gift"],
        "section_id": "reviews",
        "field": "css",
        "find": "gap:12px",
        "replace": "gap:16px"
      }
    ]
  }
}
```

### Example: `lexsis_drafts.page_audiences_set`

```json
{
  "action": "page_audiences_set",
  "args": {
    "page_id": "00000000-0000-0000-0000-000000000000",
    "holdout_pct": 10,
    "rules": [
      {
        "id": "rt",
        "name": "Retargeting",
        "match": "all",
        "conditions": [
          { "field": "utm_campaign", "op": "starts_with", "value": "rt_" }
        ],
        "overrides": [
          {
            "op": "replace",
            "section_id": "hero",
            "section": {
              "html": "<section class=\"rt-hero\"><h1>Welcome back</h1><p>Your pick is still in stock.</p><a href=\"#buy\">Finish your order</a></section>",
              "css": ".rt-hero{padding:48px 16px}"
            }
          },
          { "op": "hide", "section_id": "press" },
          {
            "op": "insert_after",
            "section_id": "hero",
            "section": {
              "id": "rt-offer",
              "html": "<section class=\"rt-offer\"><p>Free shipping on this order.</p></section>",
              "css": ".rt-offer{padding:16px;text-align:center}"
            }
          },
          { "op": "move", "section_id": "faq", "after_section_id": "hero" }
        ]
      }
    ]
  }
}
```

`value` is always a string (`"2"`, `"true"`). `match` is `all` (default) or
`any`. `replace` keeps the target's id; `hide` and `move` take no `section`;
`insert_after` needs a new `section.id`, and a 422 names an id that collides
with the page's own sections. `section.js` is optional and is only for
interaction, never for changing text. The response is a draft: nothing above
is live until `lexsis_live_ops.page_audiences_publish`.

### Segment copy is server-rendered

A segment's copy must be in the first HTML response. Section scripts run
after the page has painted, so text changed by a script shows the default
copy first and then shifts the layout.

- A copy, image or link change is a `patch` of the published section's
  elements (see "Patch: change single elements"). The rest of the section
  stays the parent page's, so later edits to the parent still reach the
  segment.
- When the segment needs different structure (more or fewer elements, a
  different layout), use a `replace` of the published section. Read the
  section with `lexsis_pages.section_source`, edit the copy, keep its
  `<lx-island>` markup, and send the result as `section.html`. The `replace`
  of `hero` in the example above is this pattern (that hero has no islands).
- A theme-only change (colours, spacing, a background) is an `insert_after`
  whose `section` has `css` and no `js`.
- Never change text with a section script after load. The wrong pattern is
  an `insert_after` of a hidden section whose `js` sets `textContent` or
  `innerHTML` on another section:

```json
{
  "op": "insert_after",
  "section_id": "hero",
  "section": {
    "id": "rt-swap",
    "html": "<div hidden></div>",
    "js": "document.querySelector('#hero h1').textContent = 'Welcome back'"
  }
}
```

A draft with that pattern comes back with a warning that starts with
`CLIENT_SIDE_SWAP:`, and publish refuses it with
`error_code: CLIENT_SIDE_SWAP`. Rewrite it as a `patch`, or as a `replace`
when the structure differs, and save again.

### Patch: change single elements

A `patch` changes named elements of one published section and leaves
everything else as the parent page has it.

1. Read the section's elements: `lexsis_pages.page_audiences_get` with
   `page_id` and `section_id`. `section_blocks.blocks[]` lists each element
   with `id` (10 hex characters), `tag`, `text`, `has_children`, and for
   images and links `src`, `alt` and `href`.
2. Send the changes keyed by element id:

```json
{
  "op": "patch",
  "section_id": "hero",
  "blocks": {
    "967a8eb90c": { "text": "Welcome back" },
    "88c07fd5fa": { "text": "See the offer", "attrs": { "href": "#offers" } },
    "509762d877": { "attrs": { "src": "https://cdn.example.com/a.jpg", "alt": "Bundle" } }
  }
}
```

- Each element takes `text`, `attrs` (for example `href`, `src`, `alt`) or
  `style` (CSS property and value), at least one of them. Event handler
  attributes are refused.
- Set `text` on an element with `has_children: false`. Setting it on an
  element with children replaces those children.
- A patch takes 1 to 40 elements. One section takes one `patch` per segment.
- Element ids come from the published section's structure. Never invent
  one, and never reuse ids from another section or page.
- The save records the section's structure with the override. Send the
  override back unchanged on later saves; do not edit `base_hash`.

### Stale overrides

When the parent page is published again, an override can stop fitting it.
`page_audiences_get` returns `stale_overrides[]` for the published segments
and `draft.stale_overrides[]` for the draft, each with `audience_id`,
`section_id`, `op` and `reason`:

- `structure_changed` (a `patch`): the section's elements changed, so the
  patch is not applied and the segment shows the parent's section. Read the
  elements again and save the patch with the new ids.
- `section_changed` (a `replace`): the parent section was edited after the
  segment's copy of it was written. The segment still shows its own copy.
  Compare the two and rebuild the `replace` from the new parent section
  when the parent's change should reach the segment.
- `section_missing`: the section was removed from the page. Drop the
  override or point it at another section.

Check `stale_overrides` whenever you read a page's segments and after every
publish of the parent page, and tell the user which segments need a rebuild.

### Override rules

- A `replace` must keep every island of the original section (BuyBox,
  ProductGallery, QuantityBreaks, ReviewList and so on). Write each one as
  on the page source: `<lx-island name="...">` with its JSON `<script>`
  child. The save compiles them, and the stored `html` comes back in
  compiled form. An island left out is removed for that segment;
  `draft.warnings` names it.
- `<lx-island>` markup that does not compile fails the save with
  `error_code: INVALID_OVERRIDE`. An override is one section and takes no
  motion modules.
- To reorder, use `move`: the section goes right after `after_section_id`
  (a published section, or one an earlier `insert_after` of the same rule
  adds) and keeps its compiled CSS. It cannot place a section first; move
  the other sections after it instead. Never move a section with JS.
- Do not use `move` until the user confirms the platform release that
  contains it is live: an older server drops the whole rule.

## Reviewing segments

The page's `review_url` (`review-loop.md`) and each draft preview link
(`draft.preview_links`) have a toolbar with a Controls panel.

- The Visitor tab has the same fields as segment conditions: UTM source,
  medium, campaign, content and term; visitor type, visit number, days since
  last visit, days since first visit, first touch source, has a saved cart
  and is identified. It shows which segment that visitor gets, and Apply
  reloads the page as that visitor.
- "View as segment" picks a segment by name and fills the fields.
- Limit, state it to the user: this checks the rules and the rendered page.
  It does not exercise how a live browser works out visit counts or days,
  which only runs for real visitors.

## Holdout and results

`holdout_pct` (0 to 50) shows the published page to that share of matched
visitors so the segment's lift can be measured. It needs a connected custom
domain and the store's segment holdout switched on. Read `holdout_effective`
on `page_audiences_get` or the save response: when it is `false`, no one is
held out; tell the user `holdout_reason` and do not report a holdout as
running.

Read `lexsis_analytics.page_segments` for each segment against its holdout:
visitors, orders, conversion, revenue per visitor, average order and a
verdict of `better`, `worse`, `no_difference` or `not_enough_data`. With
`not_enough_data`, report `needs_orders` and `needs_holdout_visitors` rather
than a winner. `default` is the visitors no segment matched. Pass `segment` to
`lexsis_analytics.page` or `lexsis_analytics.page_funnel` to read the rest of
the page's analytics for one segment; holdout visitors are left out of that
filter.

## Limits

- 20 segments per page, 10 conditions and 20 overrides per segment. A
  `patch` changes up to 40 elements.
- Segments apply where Lexsis renders the page live: a connected custom
  domain and `/a/lp/<handle>` on the store. The Shopify `/pages/<handle>` copy
  is a static snapshot.
- Segments are not access control: anyone can open a segment link.
- One draft per page. A save (set or patch) stores the whole draft as a new
  revision.
- Preview links work for 7 days and only for the revision they were made
  for. Saving again, publishing or discarding the draft ends them.
