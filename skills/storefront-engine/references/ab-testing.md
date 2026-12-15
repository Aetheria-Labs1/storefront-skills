# A/B Testing

Lexsis supports several kinds of test. Do not build anything until the intake
below is written down and one method is chosen and confirmed with the user.

## Intake: What Every Test Needs First

Write these down and show them to the user. If one is missing, ask; do not
guess.

1. Hypothesis, in one sentence: "Because <evidence>, changing <one thing> for
   <who> will move <metric>." Evidence is analytics, a browser observation or
   customer feedback, not a generic best practice.
2. What is compared. Name the control and each challenger as one of: the
   brand's own Shopify page, a Lexsis landing page, a Lexsis product template,
   a Lexsis collection template, or one audience's version of a page.
3. Who is in the test: all visitors, one campaign audience (UTM), or one
   visitor audience such as returning visitors.
4. Where the traffic comes from: a link the brand shares in ads, email or SMS,
   or links for specific products or collections.
5. Primary metric (`cvr` or `rpv`), protected elements, traffic weights and
   stopping rule.
6. Traffic check. Read `lexsis_analytics.page` (or `lexsis_analytics.resource`
   for a product or collection) with `period` or `from`/`to` for recent
   visitors and orders. To choose what to test, read
   `lexsis_analytics.signals` for pages with a CVR drop or slow vitals and
   `lexsis_analytics.overview` for the pages that carry the revenue; to size
   a campaign or device audience, read `lexsis_analytics.breakdown`. A
   `low_sample` audience is not a test audience. Fallback for servers without
   these actions: `references/lexsis-mcp-contract.md`. If the audience
   is too small to reach a clear result in a reasonable time, say so and
   recommend personalizing with a segment instead of testing.

## Choose the Method

Match the question to one row, tell the user which method it is and why, and
continue only after they agree.

| The question | Method | How it is set up |
|---|---|---|
| Is a Lexsis page better than the page the store has today? | Lexsis vs Shopify page | `lexsis_drafts.page_split_create`; the control arm is `theme_path` (a path on the store such as `/products/serum`), the challengers are Lexsis pages. Optional `holdout: true` keeps a standing baseline. |
| Which of two or more Lexsis pages is better for traffic the brand sends? | Shareable link | `lexsis_drafts.page_split_create`; every arm is a `page_id`; no `resource_type`. |
| Which product page design is better across products? | Product template test | `lexsis_drafts.page_split_create` with `resource_type: "product"` and `scope`. |
| Which collection page design is better? | Collection template test | `lexsis_drafts.page_split_create` with `resource_type: "collection"` and `scope`. |
| Which page is better for one audience only? | Audience-scoped test | One of the tests above plus `audience`, an id from `lexsis_pages.page_audiences_get` on the control page. |
| Does this audience's own version beat the normal page? | Segment with holdout (not a split test) | `references/segments.md`: on a published page, save the segment as a draft with `holdout_pct`, share its preview links, publish it with `lexsis_live_ops.page_audiences_publish` after approval, then read `lexsis_analytics.page_segments`. |
| The audience is too small, or the message is simply right for them | Personalize, do not test | `references/segments.md`; the page must be published. The segment is saved as a draft, previewed, and published after approval. |

`lexsis_drafts.experiment_create` is the legacy blueprint-variant path. Use it
only when the user asks for it by name.

### Rules per method

Lexsis vs Shopify page:

- At most one theme arm and it is always the control. Lexsis does not edit
  that page; inspect it in the browser only.
- It runs on one experiment link for all traffic: no `resource_type` and no
  `audience`.
- Visitors on the theme arm are redirected to the store page and their orders
  still count for that arm. It reports visitors, orders and revenue, not
  section reach, scroll or clicks.
- With `holdout: true` the theme arm keeps its share (10 to 20 percent is
  typical), is never the winner, and the test does not end by itself.

Shareable link:

- One experiment link (`/e/<id>`) that the brand uses as the ad or email
  destination. Only visitors who arrive through it are in the test.

Product and collection template tests:

- They run on their own per-product or per-collection experiment links
  (`/e/products/<handle>/<id>`, `/e/collections/<handle>/<id>`), returned as
  `live_urls`. The store's real product and collection URLs are never split,
  so the brand must send traffic to these links.
- `scope` chooses which products or collections run the test: `default`
  (all), `handle`, `collection`, `tag`, `product_type` or `vendor`.
- Every arm must be able to render every product or collection in scope. A
  landing-page arm, or a template of the other type, needs `resource` (the
  product or collection it shows).

Audience-scoped tests:

- Only visitors in that audience of the control page are split. Everyone else
  sees the control and is not counted.
- A campaign (UTM) audience works on any test without a theme arm. A visitor
  audience (new or returning, visit number and so on) works only on a template
  test; a shareable link refuses it.
- While the test is a draft, running or paused, publishing or restoring the
  control page's audiences can return a 409 (`AUDIENCE_IN_USE`) because the
  test depends on that rule. Saving a draft does not check this.

Segments and tests together:

- A page's segment versions are not applied on experiment links. A page that
  has segments shows its published version inside a test. Tell the user
  before starting a test on such a page.
- A segment holdout answers "segment version or normal page" for one
  audience. A split test answers "page A or page B". Do not use UTMs as test
  arms.

### Page test and per-ad message

When ad traffic needs both a page test and a headline per ad, decide in this
order:

1. Is a page test running or planned for these ads? Then the ads point at
   its `/e/` link and segments do not render there. Do not build segments
   for those ads.
2. Does each ad still need its own message during the test? Create one
   audience-scoped test per ad audience (`audience` on
   `lexsis_drafts.page_split_create`) and write the message into its arm
   pages, or run one test per ad with its own arm pages and `/e/` link.
3. Is there a winner? End the test, publish the winning page, save the
   segments as a draft with `holdout_pct`, share the preview links, and
   publish them after approval. Then point each ad at its segment's live
   `ad_url`, or let a campaign-level UTM rule route it
   (`references/segments.md`, "Which link or rule").

| Setup | Per-ad message | Page comparison | Cost |
|---|---|---|---|
| Ads on one `/e/` link | No: segment overrides do not render | Yes | Every ad gets the same arms |
| Audience-scoped test or own arm pages per ad | Yes, written into the arm pages | Yes, inside each audience | One test, and one paid duplicate per arm, for each ad audience; each needs enough traffic |
| Ads routed to segments by `ad_url` or a UTM rule, with a holdout | Yes, as section overrides | No: segment or normal page only | Needs a published page and no test on that traffic |

## Inspect and Resolve the Control

The control is a URL on the Lexsis storefront domain, a connected custom
domain, or the brand's own Shopify store. Open the supplied URL with the browser capability available in the host:
Codex's browser, Claude Code with Playwright, or an equivalent browser tool.
Inspect desktop and mobile before proposing a test. Capture:

- headline, offer, CTA, media, proof, section order, and visual hierarchy;
- responsive behavior and obvious usability problems;
- interactive commerce behavior relevant to the proposed change;
- the current page title and URL path.

If no browser is available, accept current screenshots from the user and state
which behavior could not be verified. Do not claim a visual review from source
alone.

Extract likely handles or short ids from the path and resolve the owned page
with `lexsis_pages` action `find`. Confirm the match with `get`,
`edit_context`, and `source`. For a custom domain or root route that does not
map cleanly to one page, compare the observed title and content with the
candidate pages and ask the user only when more than one remains plausible.
If the URL is the brand's own Shopify page, it is the theme arm of a Lexsis vs
Shopify page test: record its path and do not try to edit it. Stop if the URL
is neither an editable Lexsis page nor a page on the brand's store; for
external inspiration, inspect the URL in the host browser.

## Define One Hypothesis

For a method that needs a new Lexsis challenger, present the strongest
testable opportunities after inspection and ask what the user wants to test.
Supported scope includes:

- headline, supporting copy, offer, or CTA;
- CSS, typography, spacing, color, or layout;
- hero or other media;
- adding, removing, reordering, or replacing sections;
- mobile presentation;
- an island or commerce interaction supported by the current schema.

Default to the control plus one challenger with equal traffic. Add more
challengers only when the user explicitly asks and approves the additional
credit cost.

One experiment should isolate one decision. A design challenger may contain
coordinated CSS changes that express one visual hypothesis, but do not bundle
an unrelated headline, offer, section order, and design rewrite into the same
challenger.

For offer, positioning, or pricing tests, use
`references/offers/offer-strategy.md` and carry the relevant Page strategy
rationale into the hypothesis. Default price/offer economics tests to `rpv`;
review `cvr` and `aov` alongside it. Record merchant-supplied contribution
margin, refund, or retention guardrails when available, with their sources
and measurement windows. Do not invent native profit metrics or call higher
AOV a profit improvement when costs are unknown.

For an actual price change, record the confirmed commerce configuration that
honors each arm's price, eligibility, and recurring terms from page through
cart and checkout. If that support is unavailable, leave the test as a proposal;
do not duplicate, build, or activate price challengers that only change the
displayed price. A presentation-only test keeps payable terms unchanged.
Preserve existing rules against preselecting multipacks, paid add-ons, or
subscriptions, and retain the existing promotional tier-badge rules.

Write `ab-test-plan.md` with:

- observed control evidence;
- the intake answers and the chosen method;
- hypothesis and rationale;
- control and challenger definitions;
- exact intended differences and protected elements;
- metric, audience, weights, and stopping rule;
- required browser and commerce checks.

Return `AB_TEST_PLAN_READY` and obtain approval before paid page duplication.

## Create Source-First Challengers

Check credits and state the number of paid duplicates before creating them.
For each approved challenger:

1. Prepare an isolated source value from the current persisted control.
2. Apply only its planned change.
3. Compile the complete source and fix blocking compiler errors.
4. Call `lexsis_drafts` action `page_duplicate` with a stable idempotency key.
5. Apply the challenger change to the duplicate in the session's write mode,
   following `references/page-editing.md` (Edit an existing page). CLI mode
   (default): `lexsis_build` `push_token` with the duplicate's `page_id`,
   `npx @lexsis/cli pull`, edit, `diff`, `push --dry-run`, `push`. Inline mode
   (no shell): `lexsis_build.patch` or `lexsis_build.commit` (only the changed
   files, `base_version` from `lexsis_build.get` on the duplicate).
6. Record the duplicate page id, blueprint id, version and
   compile evidence.
7. Run page integrity, affected commerce checks, and browser checks at mobile
   and desktop widths.

Do not use `page_variation` for this workflow: it creates a 50/50 experiment
before the challenger has been authored and verified.

When sub-agents are available, give one isolated source challenger to each
sub-agent. The parent owns the control, shared plan, compilation review,
credit confirmation, duplicate calls, remote writes, and experiment creation.
Sub-agents never spend credits or mutate remote pages. Without sub-agents,
build challengers sequentially using the same isolation.

Before experiment creation, compare control and challenger source and confirm
that every visible difference is covered by the approved plan. Return
`AB_VARIANTS_READY` with all preview URLs.

## Create the Draft Experiment

Ask which goal the test is judged on before creating it; it cannot be changed
later:

- `cvr` (conversion rate, the default): use when prices are the same across
  arms.
- `rpv` (revenue per visitor): use when the arms change price, offer, bundle
  or anything else that moves order value.

Lexsis nominates a winner candidate on the chosen goal when one is
statistically clear. A person always confirms it.

After variant approval, call `lexsis_drafts.page_split_create` using the live
schema and the arguments of the chosen method (theme arm, `resource_type` and
`scope`, `audience`, `holdout`). Change a draft with
`lexsis_drafts.page_split_update`. Supply:

- the store id and a name;
- one arm per page: the control (`is_control`) is the original page id, or
  `theme_path` for a Lexsis vs Shopify page test; each challenger is a page
  id;
- a `label` on every arm (required; creation fails without it) and
  `weight_bps` summing to 10000;
- `primary_metric` and the hypothesis.

Experiment creation is a reversible draft operation. Return
`AB_TEST_DRAFT_CREATED` with the experiment id, goal metric and arm mapping.

## Prepare the Test

Call `lexsis_drafts.page_split_prepare` with step `start`. Preparing freezes
every arm at its page's current version and renders it. It does not affect
visitors and needs no extra approval beyond the approved plan.

Step `start` can return `warnings` (an arm whose product is sold out or not
active in Shopify; an arm page whose segment overrides the experiment link
will not show). Stop, show each one to the user, and start the test only
after they decide.

Poll step `status` every few seconds until the run is `ready` or `failed`:

- `ready`: continue to starting the test.
- `failed`: report `error_code`, `error_message` and the failing arm. Fix the
  page if the error names one, then call step `retry`.
- To change arms, weights or pages after preparing, call step `reopen`, make
  the edit with `lexsis_drafts.page_split_update` or the page tools, and
  prepare again. Page edits made after preparing are not in the test until
  then.

## Start the Test

Starting sends real visitors to the arms. Require explicit approval that names
the experiment, its arms and traffic split. Never treat plan approval,
experiment creation or preparation as permission to route live traffic.

After approval, call `lexsis_live_ops.page_split_control` with step `start`.
Report every URL in the response with its checked state, not only the first.
The response can carry the same `warnings` as prepare: relay each one.
An experiment link is not live until the test is started: before that it
shows "This test has not started yet". Do not hand it out as live.
Starting does not publish the arm pages. A draft page can be an arm and stays
a draft: the experiment link serves the versions frozen at prepare, and the
page's own URL serves it only after `lexsis_live_ops.publish`.
If the call fails:

- `experiment_not_prepared`: prepare first.
- an entitlement error such as `active_experiment_limit_reached`: tell the
  user which limit was hit; do not stop another test to make room unless
  asked.
- the test did not go live: repeat step `start` once, then report the error.

The same action runs the test afterwards, each step after approval: `pause`
serves the control to everyone, `resume` splits again, `stop` ends the test
with no winner and cannot be undone.

## Edit a Page in a Running Test

The experiment link serves the arms frozen at prepare. After every edit to a
page in a running or paused test, run `lexsis_live_ops.experiment_refresh`,
or the link keeps serving the old version. A `lexsis_build` commit or patch
on a page that is an arm of a running test returns `hints` naming the test
and the refresh call: act on that hint.

1. step `status`: per-arm `content_stale` and refresh progress.
2. step `start`: re-renders every arm at its page's latest version beside the
   live arms, which keep serving.
3. step `apply` once `refresh.status` is `ready`: swaps all arms at once;
   visitors keep their arm. Step `rollback` returns to the previous arms.

`start`, `apply` and `rollback` each need the user's approval. Open the
experiment link afterwards and confirm the edit is live.

## Check Where a Test Is

Every page-split test carries `lifecycle`; report it instead of `status` or
`preparation_status`:

- `draft`, `preparing`, `ready`: not started; `ready` means prepared.
- `live`: running and the link is splitting traffic.
- `paused`: everyone sees the control.
- `ended`: stopped or a winner was picked; read `stop_reason`.
- `needs_attention`: the test and its link disagree, or preparation failed.
  Call `lexsis_analytics.page_split_get` with `include: ["routing"]` and
  report the error.

To list live or ended tests, pass `lifecycle` to
`lexsis_analytics.page_split_list`. For who started, paused or stopped a test
and why, use `include: ["audit"]`. To show one arm before or during the test,
call `lexsis_analytics.page_split_preview` with its variant id.

## Evaluate

For later evaluation, read `lexsis_analytics` action `experiment` and report.
It covers the whole test unless `period` or `from`/`to` is set; use a range
to leave out a launch day or a broken window, and state it. Read
`lexsis_analytics.overview` for the same window to tell a store-wide swing
from the test's effect.

- exposure and sample size per arm;
- primary and guardrail movement;
- statistical decision returned by Lexsis;
- device, targeting, or data-quality concerns;
- recommended next action: continue, pause, stop, or promote.

Do not call a winner from directional movement alone. To end a page-split
test on a winner, call `lexsis_live_ops.page_split_control` with step `winner`
and the arm id; it is a live operation and requires explicit approval for the
named arm.

- Pick the winner candidate Lexsis reports for the test's goal. On an `rpv`
  test also report the conversion-rate movement, so the user sees both.
- Any other arm needs `manual: true` and the user's explicit choice.
- A holdout's theme arm cannot be the winner.

`scale_winner` applies only to legacy blueprint experiments.
