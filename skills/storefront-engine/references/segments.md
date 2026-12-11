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

Read the ad account's URL parameters and its campaign and ad names: through
an ads connector when one is connected (for Meta, the `url_tags` on the
creatives), otherwise ask the user. Then pick per segment. Use a UTM rule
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

## Write a segment version

Segments need a published page. Overrides target `section_ids`, and those
exist only for the sections of the published version. Publish first (with
approval), then write segments.

1. Read `lexsis_pages.page_audiences_get`: current `audiences.rules`,
   `holdout_pct`, `holdout_effective` and `holdout_reason`, `section_ids`
   (the published sections an override can target), `segment_links` and
   `default_preview_url`. An unpublished page has no `section_ids`.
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
3. Write the version as overrides on published sections: `replace`
   (`section_id` and `section`), `hide` (`section_id`), `insert_after`
   (`section_id` and a `section` with a new unique `id`), or `move`
   (`section_id` and `after_section_id`). Give every override section its
   own `css`; the page's compiled CSS may not cover new markup. Follow
   "Override rules" below.
4. Keep brand identity and true product facts. Every claim, review, offer and
   asset in an override meets the same proof, offer and asset rules as the
   base page.
5. Show the user the audience, the changed sections and the copy, and wait
   for approval. A save goes live on the next visit with no publish step.
6. Save with `lexsis_drafts.page_audiences_set`. It replaces the whole setup:
   send every rule to keep and the current `holdout_pct`. On a published
   page an override that names a section the page does not have fails the
   save with `error_code: INVALID_OVERRIDE`: fix each `errors[].path` using
   `valid_section_ids` and save again. Relay every entry of the response's
   `warnings` to the user (a `replace` that drops islands, a page that is an
   arm of an active test).
7. Give the user the links as a list of segment name and link:
   `segment_links[].ad_url` for a segment that is per ad (paste it as that
   ad's website URL and change nothing else) and `segment_links[].url` for Klaviyo, WhatsApp and
   SMS sends and for QA. Either link puts everyone who opens it in the
   segment, whatever UTMs sit next to it; the holdout still applies.

8. QA each segment in a fresh incognito window. A browser remembers the
   segment it landed in for 30 days (for the tab only where storage consent
   is missing) and reloads the plain URL into it. To see the default page in
   such a browser, open `default_preview_url` (the page with
   `?lx_aud=default`).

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
with the page's own sections. `section.js` is optional.

### Override rules

- A `replace` must keep every island of the original section (BuyBox,
  ProductGallery, QuantityBreaks, ReviewList and so on). Write each one as
  on the page source: `<lx-island name="...">` with its JSON `<script>`
  child. The save compiles them, and the stored `html` comes back in
  compiled form. An island left out is removed for that segment; the save's
  `warnings` names it.
- `<lx-island>` markup that does not compile fails the save with
  `error_code: INVALID_OVERRIDE`. An override is one section and takes no
  motion modules.
- To reorder, use `move`: the section goes right after `after_section_id`
  (a published section, or one an earlier `insert_after` of the same rule
  adds) and keeps its compiled CSS. It cannot place a section first; move
  the other sections after it instead. Never move a section with JS.
- Do not use `move` until the user confirms the platform release that
  contains it is live: an older server drops the whole rule.

`lexsis_drafts.page_audiences_clear` removes every segment. A 409 means a
draft, running or paused test depends on a rule the save would drop or change.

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

- 20 segments per page, 10 conditions and 20 overrides per segment.
- Segments apply where Lexsis renders the page live: a connected custom
  domain and `/a/lp/<handle>` on the store. The Shopify `/pages/<handle>` copy
  is a static snapshot.
- Segments are not access control: anyone can open a segment link.
