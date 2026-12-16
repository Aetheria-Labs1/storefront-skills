---
name: publish
description: Publish a Lexsis storefront draft version that carries DESIGN_APPROVED from /design-page, /quiz, or /optimize. Use only when the user explicitly asks to release a specific page version.
---

# Publish a Page

Publishing is a separate, explicit action. Do not rebuild the page here.

Read `references/workflow-intent.md`. Intent inference may distinguish a draft
request from a live-release request, but it never substitutes for explicit
approval naming the page and version. A request to preview, create, finish,
review, or approve a design is not publication approval.

Use `lexsis_pages.edit_context`, `lexsis_pages.integrity`,
`lexsis_pages.source`, `lexsis_workspace.get`, and
`lexsis_live_ops.publish`. Resolve unfamiliar argument schemas with exact
router/action discovery. Do not use a prose query for these known actions. An
empty discovery result is not a publishing outage; the actual context,
entitlement, or publish call determines availability. A local QA report cannot
authorize or substitute for a successful live publish.

## Gate

1. Read the page's operation record and hosted QA evidence under
   `references/source-artifact-workflow.md`.
2. Confirm the saved store/theme binding still exists.
3. Confirm reviewed source, bundle and section hashes match the persisted
   draft and recorded baseline.
4. Read `lexsis_pages` action `edit_context`.
5. Confirm the remote version equals `remote.lastKnownVersion`.
6. Confirm `DESIGN_APPROVED` was recorded by `/design-page`, `/quiz`, or `/optimize` for
   this same page version and reviewed bundle, with hosted QA at 390, 768 and
   1280 and commerce, copy, claims, assets and integrity checks passed.
7. Re-read integrity and source/bundle evidence through MCP. Missing or stale
   evidence blocks release; no local file or validator substitutes for it.
8. Confirm the store has the required entitlement.
9. Confirm explicit publication approval naming the page and version. Reuse an
   approval already given for this exact scope; ask only if it is missing or the
   reviewed version has changed.

Only then call:

```text
lexsis_live_ops({ action: "publish", args: { page_id } })
```

Do not treat draft creation or a preview request as publishing approval.

Do not publish while preview comment threads are open unless the user says so; see
`references/review-loop.md`.

## Page and cart together

When the page draft and its cart draft were reviewed together
(`references/review-loop.md`), publish both in one commit instead of two
calls. Run the gate above for the page, then obtain explicit approval naming
the exact page version and cart version, and call:

```text
lexsis_live_ops({ action: "publish_with_cart", args: { page_id, cart_profile_id, expected_page_version, expected_cart_version } })
```

If either side fails, neither goes live. Use plain `publish` when only the
page changed and `cart_publish` when only the cart changed.

- The cart must already have been published once; a never-published cart
  needs `lexsis_live_ops.cart_publish` first.
- `VERSION_CONFLICT`: re-read and re-review, then ask for approval of the
  current versions.
- `page_cart_mismatch`: the page does not use that cart.
- `SHARED_CART_CONFIRMATION_REQUIRED` with `pages`: other live pages use the
  same cart. Show those pages to the user and retry with
  `confirm_shared_cart: true` only after they agree.
- The result has `previous: {page_version, cart_version}`. To undo, call
  `lexsis_live_ops.cart_rollback` to `previous.cart_version` (this makes a
  cart draft) and `lexsis_live_ops.rollback` for the page to
  `previous.page_version`, then publish together again.

## Quiz capture

For a Quiz with saving enabled, follow `references/quiz-authoring.md`. Confirm
that the prepared/active policy matches the immutable page-version UUID and
instance hash. Capture activation has its own explicit approval; design or page
publication approval alone does not silently authorize a new collection policy.
A quiz without saving does not need capture activation.

When the page has segments, publishing it can leave their patches stale.
Right after the publish, read `page_audiences_get`. If `stale_overrides` is
not empty, re-anchor as `references/segments.md` describes ("Re-anchoring
patches after a publish"). Publishing the re-anchored segments needs the
user's approval like any segment publish; the user's request to publish
the page "and update segments" counts as that approval. Then open each
segment link live (`references/anti-patterns/page-build-lessons.md` PL13).

Draft QA proves interactions and design. After publishing, verify saving and
analytics consent combinations, save/edit/reload/retry, a retained Forms response,
and real cart outcomes on the returned published URL. Report any pending live
checks separately; preview intentionally cannot collect production responses.

## Other Lifecycle Actions

Use `lexsis_live_ops` for unpublish or rollback only when the user explicitly
requests that action and the target page/version is clear.

## Return

Report the published page, version, public URL, and whether the previous live
version remains available for rollback. Update the page's block in the store's
`pages.md` (`references/page-portfolio.md`): live version, date, status and
the reason for the change. Include the MCP capability and action
evidence.

## Shared Sections

Before publishing, read linked pages with `lexsis_pages.shared_section`. A
`stale` page holds an older revision: sync it, or tell the user it will publish
the older copy. After a shared section sync, each linked live page needs its
own explicit publish approval.
