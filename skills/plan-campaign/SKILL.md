---
name: plan-campaign
description: "Plan where a batch of ads lands before anything is built. Reads the store's landing-page memory (pages.md), watches every ad with its audio, and routes each one to a segment on an existing page, a test, the store PDP, or a new page only with a reason. Picks the trigger (ad_url or UTM rule) and stops at an approved campaign-plan.md that /ab-test, /plan-page and /optimize carry out."
---

# Plan an Ad Campaign

Decide, for every ad in a batch, where it lands and what that visitor sees.
Use the fewest pages that convert: a new ad gets its own message as a segment
on a page that already works. This skill plans only. It writes no segments,
creates no tests, drafts no pages and publishes nothing.

Use it when the user brings ads: "landing pages for these ads", a folder of
creatives, a Meta campaign, a list of ad links, or a campaign brief. One page
for one brief with no ads is `/plan-page`. An existing test or segment to
build is `/ab-test`.

## Read Only What Applies

Always read:

- `work/storefront/setup.md` and the selected store's `brand.md`,
  `products.md`, `persona.md` and `rules.md`;
- the store's `pages.md` and `references/page-portfolio.md` (the memory file
  format, status meanings and routing rules);
- `references/segments.md`, "Which link or rule";
- `references/ab-testing.md`, "Choose the Method" and "Page test and per-ad
  message";
- `references/ad-to-page.md` for the congruency check.

If `work/storefront/setup.md` is missing, stop with `Run /setup for this
store first.` If `pages.md` is missing, build it in step 2.

Lexsis actions (read only): `lexsis_pages.list`, `lexsis_pages.find`,
`lexsis_pages.get`, `lexsis_pages.page_audiences_get`,
`lexsis_analytics.page_split_list`, `lexsis_analytics.page_split_get`,
`lexsis_analytics.page`, `lexsis_analytics.page_segments`,
`lexsis_catalog.get`. Read the ad account through an ads connector when one
is connected (creatives, link URLs, `url_tags`, ad names, spend), otherwise
ask the user.

## 1. Collect the ads

List every ad with a stable id (file name, ad id or creative id), its
current destination URL, campaign and ad set, and planned spend if known.
Ask for anything that changes routing: the product being pushed, the offer,
the launch date, and whether a campaign is retargeting or prospecting.

## 2. Load and verify the page memory

Read `pages.md`. Check each page against live state: current version,
`page_audiences_get` (rules, `section_ids`, holdout) and running tests.
Correct drift in the file before planning. If the file does not exist, build
it from `lexsis_pages.list` plus those reads, and ask the user why each page
exists when the source does not say.

## 3. Watch every ad

Read frames (about 1 per second) and a transcript of the audio for each ad.
Record the hook, angle, product shown, exact claims (spoken and on screen),
CTA, speaker type and offer. Group near-duplicates (same script, different
talent). If audio cannot be transcribed, say so and ask whether there is a
voiceover. Flag anything a page must not echo, for example an expert in the
ad who is not one of the brand's real experts.

## 4. Route each ad

Follow "Route each ad" in `references/page-portfolio.md`. In order:

1. A live page answers the angle: a segment on it (default). Prefer Proven
   pages, then Unproven ones that still need traffic.
2. A page has the angle but cannot sell the product or offer: the store's
   product or collection page, noted.
3. No page has the angle and the spend justifies one: a new page, with the
   reason a segment cannot do it. `/plan-page` plans it after approval.
4. Two pages could serve it and nobody knows which converts: a test,
   following "Choose the Method". An ad on a `/e/` link gets no segment.

Near-duplicate ads get separate segment ids with the same changes, so each
ad can be read on its own.

## 5. Pick the trigger per segment

Both routes are normal; one page can use both
(`references/segments.md`, "Which link or rule"):

- one ad: `segment_links[].ad_url`, pasted as that ad's website URL;
- a whole campaign or ad set (retargeting, TOF/BOF, a source): a UTM rule on
  UTMs the brand already sends or sets once at campaign level;
- not ad-driven: a visitor rule.

Read the ad account's URL parameters and ad names first. Never ask the brand
to rewrite UTMs ad by ad.

## 6. Specify each segment's change

For each segment, write the smallest change that matches the ad, in the
order given in `references/page-portfolio.md` ("Write the smallest change"):
hero copy in the ad's own words, then `move` the matching proof under the
hero, then `hide`, `insert_after`, `replace`. Respect each page's Protected
list and the brand's claim rules. Plan every copy change as a `replace` of
the published section with the copy in its HTML. Do not plan a script that
swaps text after load: the default copy shows first and the layout shifts.

## 7. Write and approve the plan

Write `work/storefront/campaigns/<store-id>/<campaign-slug>/campaign-plan.md`:

```markdown
# <campaign name> (<date>)
Store: <store id> · Pages memory checked: <date>

| Ad id | Ad name | Angle | Route | Page | Segment id or test | Trigger | Final link or rule | Changes |
|---|---|---|---|---|---|---|---|---|

## New pages (with reason)
## Tests (method, arms, metric, traffic check)
## Brand actions (links to paste, UTMs to set at campaign level)
## Open questions
## Status: CAMPAIGN_PLAN_READY
```

Show the table to the user. On explicit approval, change the status line
to `CAMPAIGN_PLAN_APPROVED <who> <date>`. Approval of the plan is not
approval to publish segments, start tests or publish pages; those steps keep
their own approvals in `/ab-test` and `/publish`. `/ab-test` saves each
segment as a draft, shares its preview links, and publishes it only after
the user approves the reviewed draft.

Add the planned rows to the `## Ad routing` table in `pages.md` with status
`planned`.

## Return

Return the plan path and status, the routing table, and the next route for
each row:

- segments and tests: `/ab-test` with the approved plan;
- new pages: `/plan-page`, one per approved new page;
- changes to a page itself: `/optimize`;
- ads routed to the store PDP or collection: the link to paste, with no
  further Lexsis work.
