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
  winner, stop the test, point the ads at the page URL, then add segments
  with a holdout.

## Write a segment version

Segments need a published page. Overrides target `section_ids`, and those
exist only for the sections of the published version. Publish first (with
approval), then write segments.

1. Read `lexsis_pages.page_audiences_get`: current `audiences.rules`,
   `holdout_pct`, `section_ids` (the published sections an override can
   target) and `segment_links`. An unpublished page has no `section_ids`.
2. Define the audience with conditions. Campaign: `utm_source`, `utm_medium`,
   `utm_campaign`, `utm_content`, `utm_term` with `equals`, `starts_with` or
   `contains`. Visitor: `visitor_type` (`new` or `returning`), `visit_number`,
   `days_since_last_visit`, `days_since_first_visit`, `first_touch_source`,
   `has_saved_cart`, `is_known`. Prefer a naming convention matched with
   `starts_with` over listing campaigns one by one. Put the most specific
   rule first.
3. Write the version as overrides on published sections: `replace`
   (`section_id` and `section`), `hide` (`section_id`), or `insert_after`
   (`section_id` and a `section` with a new unique `id`). Give every override
   section its own `css`; the page's compiled CSS may not cover new markup.
   Override `html` is saved as written, not compiled. Follow "Override
   rules" below.
4. Keep brand identity and true product facts. Every claim, review, offer and
   asset in an override meets the same proof, offer and asset rules as the
   base page.
5. Show the user the audience, the changed sections and the copy, and wait
   for approval. A save goes live on the next visit with no publish step.
6. Save with `lexsis_drafts.page_audiences_set`. It replaces the whole setup:
   send every rule to keep and the current `holdout_pct`. Check the response's
   `unknown_section_ids`; those overrides are skipped at render.
7. Give the user `segment_links[].url` for each segment. That link always
   shows the segment, even when the sending tool adds its own UTMs.

8. QA each segment in a fresh incognito window. A browser remembers the
   segment it landed in (30 days, or the tab where storage consent is
   missing) and reloads into it on every later visit without UTMs, so a
   reused window shows the earlier segment.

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
            "section_id": "benefits",
            "section": {
              "html": "<section class=\"rt-benefits\"><h2>Welcome back</h2><p>Your pick is still in stock.</p></section>",
              "css": ".rt-benefits{padding:48px 16px}"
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
          }
        ]
      }
    ]
  }
}
```

`value` is always a string (`"2"`, `"true"`). `match` is `all` (default) or
`any`. `replace` keeps the target's id; `hide` takes no `section`;
`insert_after` needs a new `section.id`, and a 422 names an id that collides
with the page's own sections. `section.js` is optional.

### Override rules

- Never `replace` a section that holds an island (BuyBox, ProductGallery,
  QuantityBreaks, ReviewList and so on). Override `html` is not compiled, so
  `<lx-island>` markup in it never hydrates and the island vanishes.
- To change copy in an island section, leave the section alone and
  `insert_after` it a hidden section (`<div hidden></div>`) whose `js` sets
  the new text on the h1, badge or subhead with `textContent`, for example
  `document.querySelector('[data-section-id="hero"] h1').textContent = "..."`.
  The script runs after the page hydrates, so the original text can flash
  first. Tell the user.
- There is no move op. To reorder, `hide` the original and `insert_after` a
  copy under a new `section.id` that carries its own `css`. Do not move a
  section with JS: the moved markup loses its CSS.

`lexsis_drafts.page_audiences_clear` removes every segment. A 409 means a
draft, running or paused test depends on a rule the save would drop or change.

## Holdout and results

`holdout_pct` (0 to 50) shows the published page to that share of matched
visitors so the segment's lift can be measured. It applies only on custom
domains and only where the store has holdout enabled; do not promise it
elsewhere.

Read `lexsis_analytics.page_segments` for each segment against its holdout:
visitors, orders, conversion, revenue per visitor, average order and a
verdict of `better`, `worse`, `no_difference` or `not_enough_data`. With
`not_enough_data`, report `needs_orders` and `needs_holdout_visitors` rather
than a winner. `default` is the visitors no segment matched. Pass `segment` to
`lexsis_analytics.page` or `lexsis_analytics.page_funnel` to read the rest of
the page's analytics for one segment; holdout visitors are left out of that
filter.

## Limits

- 20 segments per page, 10 conditions and 20 overrides per segment.
- Segments apply where Lexsis renders the page live: a connected custom
  domain and `/a/lp/<handle>` on the store. The Shopify `/pages/<handle>` copy
  is a static snapshot.
- Segments are not access control: anyone can open a segment link.
