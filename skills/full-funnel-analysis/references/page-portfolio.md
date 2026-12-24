# Page portfolio: memory of every landing page, and ad batches

A brand's paid traffic should land on a few pages that are known to work.
Each new ad gets its own message as a segment on one of those pages. Do not
build a new page per ad. This reference does two jobs:

1. **Memory.** `pages.md` records every Lexsis page for the store: why it
   exists, what it sells, what may change on it, its segments and tests, and
   what it has proven. Every storefront skill reads it before deciding to
   build, edit, test or segment, and writes to it after a change.
2. **Ad batches.** It sets the procedure for routing many ads to the existing
   pages. `/plan-campaign` runs steps 1 to 3 and specifies step 4 in an
   approved `campaign-plan.md`. `/ab-test` carries out steps 4 and 5.

## The memory file

Path: `work/storefront/stores/<workspace-id>/<store-id>/pages.md`, next to
`persona.md` and `rules.md`. Create it the first time any skill touches a
page for the store. Never mix stores in one file.

Each page gets one block, keyed by its page id:

```markdown
## <handle> (<page id>)
- Status: Proven | Testing | Unproven | Draft | Retired
- Why it exists: <the one buyer worry or desire it answers, and the ads or
  campaign it was built for>
- Product and offer: <SKU or bundle, price, cart profile>
- Live version: v<n> (<date>), URL: <Lexsis URL>
- Sections: <section_ids from page_audiences_get>
- Protected: <what must not change: offer, proof blocks the brand approved,
  the buy box>
- Open to change: <what segments or optimize may touch: hero copy, section
  order, objection block, review strip>
- Segments: <id> | <trigger: ad_url / UTM rule / visitor rule> | <ads or
  campaign> | <what it changes> | <date>
- Tests: <experiment id> | <arms> | <metric> | <start, end> | <result>
- Proof: <orders, CVR or RPV with dates and source; the test verdict>
- Decisions: <dated user decisions and brand rules for this page>
```

Then add one store-level section, `## Ad routing`, with one row per ad:
ad id or file, human ad name, angle, page, segment id or test link, final
link, date, and status (live, paused, waiting for the brand).

Also keep a `## Brand rules` list. It holds standing rules the user gave, for
example: "claims made in the brand's own ad videos count as proof",
"approvals come from <name>", "ad links use ad_url; never ask the brand to
rewrite UTMs ad by ad".

### Status

| Status | Meaning |
|---|---|
| Proven | Won a test, or has paid orders at a stated CVR or RPV over a stated period |
| Testing | An arm of a running test. Read results only from the date the arms were last refreshed |
| Unproven | Published, with no paid traffic or too little to judge |
| Draft | Not published |
| Retired | Unpublished, or no longer receiving traffic. Keep its block for history |

Prefer Proven pages when routing new ads. Before building a new page for an
angle that already has an Unproven page, first get traffic to the Unproven
page.

### Keep it true

- Live state wins over the file. Before you act on a page, re-read its
  current version, `page_audiences_get` and running tests, and correct the
  block if it has drifted.
- Write the block in the same turn as the change: publish, segment draft
  save, segment publish or restore,
  test start or stop, refresh, rollback, or user decision.
- Record the reason, not only the action: "moved checked-by above the fold
  for the doctor ads", not "edited v5".
- Keep the file short. Fold old segment and test rows into one dated summary
  line once they are retired.

## Ad batches: the procedure

Use this when the user supplies several ads at once or asks for "landing
pages for these ads". Planning (steps 1 to 3, and the change spec of step 4)
belongs to `/plan-campaign`; saving and QA (steps 4 and 5) belong to
`/ab-test` once the plan is approved.

### 1. Watch every ad

For each creative, read frames (about 1 per second) and a transcript of the
audio. Follow `references/ad-to-page.md` for the congruency check. Record:

- hook (first two seconds), angle, product shown (kit or single SKU);
- exact claims, spoken and on screen;
- CTA, speaker type (founder, parent, creator, expert), and offer;
- near-duplicates: same script, different talent or setting.

If the audio cannot be transcribed, say so and ask whether there is a
voiceover. Do not treat on-screen text as the full message. Flag anything a
page must not echo. For example, an expert in the ad who is not a real
expert of the brand: the page uses the brand's own named experts instead.

### 2. Route each ad

Decide in this order and write the reason down:

1. **A live page already answers this angle.** Use a segment on it. This is
   the default.
2. **A live page has the angle but not the product or offer.** Use a segment
   only if its buy box can sell what the ad shows. Otherwise send the ad to
   the store's product or collection page and note it.
3. **No page has the angle, and the planned spend justifies one.** Propose a
   new page through `plan-page`, and say why a segment cannot do the job.
4. **Two pages could serve it, and nobody knows which converts.** Propose a
   test (`references/ab-testing.md`), not a segment. Ads on a `/e/` link see
   no segment overrides, so one ad carries a test or a segment, never both.

Near-duplicate ads get separate segment ids with the same overrides, so each
ad can be read on its own.

### 3. Pick the trigger

Both routes are normal. Pick per segment, and one page can use both. The
full table is in `references/segments.md`, "Which link or rule".

- **One ad or creative:** `segment_links[].ad_url` (the page plus `lx_aud`
  only). The brand pastes it as that ad's website URL.
- **A whole campaign or ad set** (retargeting, TOF/BOF, a source): a UTM
  rule matching UTMs the brand already sends, or sets once at campaign
  level.
- **Not ad-driven** (returning visitor, saved cart): a visitor rule.

Read the ad account's URL parameters and ad names first, through an ads
connector or by asking. Never ask the brand to rewrite UTMs ad by ad.

### 4. Write the smallest change that matches the ad

In order of preference:

1. **Hero copy** (eyebrow, H1, subhead) in the ad's own words, from the
   transcript. Write it as a `replace` of the hero section: start from
   `lexsis_pages.section_source`, edit the copy and keep the section's
   `<lx-island>` markup.
2. **`move`** the proof that answers this ad up to just under the hero.
   Expert ad: the experts or "checked by" block. Parent testimonial ad: the
   reviews. Price objection: the objections or FAQ block.
3. **`hide`** a section that argues against the ad's angle.
4. **`insert_after`** a small island-free section, such as an objection Q&A
   or a review strip.
5. **`replace`** a whole section only if it has no islands, or if the
   replacement includes them exactly as in the page source.

Respect the page's `Protected` list. Do not change price, offer or product
in a segment unless the page already sells it. Use only claims that the
brand's rules allow.

Known behaviour:

- Segment copy is server-rendered. Never change text with a section script
  after load (an `insert_after` of a hidden section whose `js` rewrites the
  hero): the visitor sees the default copy first and the layout shifts. A
  draft with that pattern gets a `CLIENT_SIDE_SWAP:` warning and publish
  refuses it. A theme-only change is a CSS-only `insert_after` with no `js`.
  See "Segment copy is server-rendered" in `references/segments.md`.
- Change existing versions with `page_audiences_patch` (one rule, or the
  same find and replace across several). `page_audiences_set` replaces the
  draft's whole rule list: use it for a first save, read the current rules
  first, keep every existing rule and `holdout_pct`, and put new specific
  rules before broader ones, because the first match wins.
- A save is a draft and no visitor sees it. Read `draft.warnings`, then
  give the user each `draft.preview_links[].latest_url` and
  `draft.default_latest_url` to review on a phone and on desktop; they show
  every later save and take comments.
- Segments go live only with `lexsis_live_ops.page_audiences_publish`, sent
  with the reviewed `draft.revision_id` as `expected_revision` after the
  user explicitly approves. A later save makes a new revision and new
  preview links: share those and ask again before publishing. Steps and errors: "Write a segment version" in
  `references/segments.md`.
- The first load right after a publish can show the old version. Reload
  before judging.

### 5. QA and hand-off

- QA the draft on its preview links before asking for approval, at phone
  and desktop widths. After the publish, open every live link in a fresh
  private window, because a segment sticks for 30 days. Check the hero
  text, the section order, that the buy box works, and that the brand's
  UTMs and click ids survive. Only `lx_aud` should leave the address bar.
- Relay every `draft.warnings` entry from the save, such as "this page is
  an arm of a running test".
- After the publish, give the user a paste-ready table: ad file or id, human
  ad name, and final live link from `segment_links` (or the UTM rule to set
  at campaign level). Add one line on what the brand must do. Never hand
  out a preview link as an ad or send link.
- Update `pages.md`: segments, the ad routing rows, and status changes.

## When not to segment

- The ad sells something no live page can sell.
- The question is which page converts better. That is a test.
- The audience is too small to matter. Route it to the closest page without
  a segment, and note that in `pages.md`.
