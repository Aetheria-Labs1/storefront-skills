# Storefront Analytics & Experiments

Access page performance data and manage A/B experiments.

## Analytics Tools

### Page-Level Deep Dive
```
lexsis_analytics.page(page_id)
```
Returns: CVR, bounce rate, time on page, traffic sources, device split, top-performing sections.

### Time Series Trends
```
lexsis_analytics.timeseries({ period: "30d", granularity: "day", page_id? })
```
Returns: an hourly or daily series of hits, conversions, revenue, AOV and CTA clicks.

### Decision Actions
`overview` (totals against the previous period), `breakdown` (sessions and
orders by UTM field, device or country), `signals` (anomalies, page speed,
visitor intent), `cart`, `checkouts` and `customers` (aggregates only). Their
arguments, response shape, the `low_sample` rule and the fallback for servers
that do not list them are in "Analytics: Read Before Asking" in
`references/lexsis-mcp-contract.md`.

### Revenue Attribution
```
lexsis_analytics.attribution({ group_by: "channel", date_from?, date_to? })
```
Returns: revenue and ROAS per `group_by` row (default `page`; `channel` for channels). Dates are `date_from`/`date_to`, not `period`. It does not group by UTM: use `breakdown` for the workspace and `page_attribution` for one page.

### Product & Collection Performance
A product or collection can be shown by its own page or by a template. These actions combine every page that showed it.
```
lexsis_pages.resolve_resource({ resource_type: "product", handle })   // which page/template serves it
lexsis_analytics.resource({ resource_type: "product", handle, period: "30d" })
```
Returns: sessions, CVR, bounce, sources, devices, section engagement, abandoned checkouts, ROAS by channel.
Drill in with `resource_funnel`, `resource_attribution`, `resource_orders`, `resource_vitals`.
To rank the products a template serves, collect handles with `lexsis_pages.resource_routes`, then call `resource_views({ resource_type, handles: [...] })`.
For one page, `page_funnel` and `page_attribution` give the same funnel and attribution.
For custom sections (games, finders, calculators, popups), `lexsis_analytics.page_interactions({ page_id, period })` gives, per section, the visitors who saw it, a funnel over the actions it reported through `lifecycle.track`, the split of outcomes, and orders and revenue from visitors who claimed. The revenue is visitor-level, not causal. A section that never calls `lifecycle.track` is absent.
For the orders themselves, `page_orders({ page_id })` lists one page's orders and `experiment_orders({ experiment_id, variant_id? })` lists every order matched to a test (no 200 cap). Both page with `limit` (max 200) and `offset`; repeat with `next_offset` until it is null.

### Product & Collection Performance
A product or collection can be shown by its own page or by a template. These actions combine every page that showed it.
```
lexsis_pages.resolve_resource({ resource_type: "product", handle })   // which page/template serves it
lexsis_analytics.resource({ resource_type: "product", handle, period: "30d" })
```
Returns: sessions, CVR, bounce, sources, devices, section engagement, abandoned checkouts, ROAS by channel.
Drill in with `resource_funnel`, `resource_attribution`, `resource_orders`, `resource_vitals`.
To rank the products a template serves, collect handles with `lexsis_pages.resource_routes`, then call `resource_views({ resource_type, handles: [...] })`.
For one page, `page_funnel` and `page_attribution` give the same funnel and attribution.
For the orders themselves, `page_orders({ page_id })` lists one page's orders and `experiment_orders({ experiment_id, variant_id? })` lists every order matched to a test (no 200 cap). Both page with `limit` (max 200) and `offset`; repeat with `next_offset` until it is null.

## A/B Testing Flow

### 1. Create Experiment
```
lexsis_drafts(action: "experiment_create", args: {
  page_id: "...",
  variants: [{ blueprint_id: "...", weight: 50 }, { blueprint_id: "...", weight: 50 }]
})
```

### 2. Monitor Results
```
lexsis_analytics.experiment(experiment_id)
```
Returns: CVR per variant, statistical significance (mSPRT), sample sizes, winner recommendation.

### 3. Scale Winner
```
lexsis_live_ops.scale_winner(experiment_id, { variant_id: "..." })
```
Scales winning variant to 100% traffic, marks experiment complete.

### Reading Section Engagement

Section rows follow page order. Views are sessions where the section was at
least half on screen; engaged is the share of viewers who stayed 3s or longer;
drop-off compares each section with the previous in-flow section; CTR is
viewers who clicked a CTA divided by views. Sticky bars, floating buttons,
sticky headers, and cart drawers are reported as persistent elements or
overlays outside page order, so they never create a drop-off. Treat pages with
fewer than 20 sessions as directional.

## Best Practices

- Wait for statistical significance before scaling winner
- Minimum ~1000 visitors per variant for reliable results
- Check device split  -  a variant may win on mobile but lose on desktop
- Use `lexsis_analytics.breakdown` to see which sources, campaigns and creatives convert best
- Compare `lexsis_analytics.overview`, or `lexsis_analytics.page` with `from`/`to`, before and after a change to measure impact


## Quiz journey and response evidence

`Quiz` emits consented, identifier-only `lx_quiz_*` events across exposure,
start/resume/restart, questions, committed/changed answers, branches, review,
completion, results, product interactions, cart outcomes, and explicit dismissal.
Raw answers, contact details, and question labels are excluded;
`analytics.answerAllowlist` does not permit raw values.

Response saving is a separate shopper choice. A saved response can exist without
analytics consent and without quiz events. `lx_quiz_completed` means a result was
reached; server-side `lx_quiz_submission_saved` requires persisted completion and
analytics linkage. Retries reuse event identity. Neither proves checkout or payment.

Read retained response summaries/details through `lexsis_capture.quiz_responses`
and `lexsis_capture.quiz_response`, scoped to the selected store and definition.
MCP values are redacted; use the merchant response viewer for authorized reveals.
Check pagination, status, test-mode filters, and retention before concluding that
responses are missing. Normal tests on published pages are not automatically
classified as test mode.

There is no dedicated quiz drop-off, entry/exit cohort, or paid-order attribution
report in the current tools. Missing completion is not an observed exit reason.
Follow `references/quiz-authoring.md` for policy setup and post-publication proof;
preview does not collect production responses.
