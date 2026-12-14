# Page Review Loop

Collect feedback on a hosted draft through its review link instead of asking
for chat descriptions or screenshots. Page results (`lexsis_build` create,
commit and patch results, `lexsis_pages.get`, source authoring results)
return `review_url` next to `preview_url` whenever the preview link can
comment. `review_url` is the same link plus the page's cart: reviewers see
the page and its cart draft together, click a section, a block inside it or
a cart module and leave a comment, and can change visitor state. You read
every open thread in one call and fix them in one versioned edit per target.
There is no separate review link to create.

## When to offer it

- After hosted QA passes on a draft, send the review link and say the user
  can comment on the page and the cart directly, before asking "any
  changes?".
- Send `review_url` when it is present; otherwise send `preview_url`.
- Send the link exactly as returned. It carries the page's comment token
  (`lx_review`); a URL built by hand from the handle cannot comment.
- Say what the cart on the link is: the reviewer's own real cart, kept
  separate from their normal store cart, with the cart draft's design.
  Prices and discounts are live. Checkout places a real order, which Lexsis
  tags `lexsis_review` and treats as a test order.
- Rewards that are not live in Shopify yet stay hidden until the cart is
  published. If the cart has no unpublished draft, the link shows the live
  cart, so cart review still works.

## The loop

1. Send the review link. Tell the user to comment, then say when they are done.
2. `lexsis_pages.review_feedback {page_id}`: every OPEN thread grouped by
   section, with the section's current source, replies, `stale` (left on an
   older version) and `block_found` (false when the commented block no
   longer exists). Cart threads come back as sections with `target: "cart"`
   and `cart_module_id`; each thread carries `cart_profile_id`,
   `cart_version` and `cart_mode`.
3. Plan ALL changes across all threads before editing. Split them by target:
   page threads change the page, cart threads change the cart profile, never
   the page.
4. One `lexsis_build.get` / `lexsis_build.patch` / `lexsis_build.commit`
   for the whole round of page threads. No per-thread edits. For cart
   threads, `lexsis_cart.get` the thread's `cart_profile_id`, then
   `lexsis_drafts.cart_edit` (or `lexsis_drafts.cart_promotions_edit` for
   promotions) with the latest `expected_version`.
5. Hosted QA on the new page version (`qa-recipe.md`). After a cart edit,
   check the cart on the review link as well.
6. `lexsis_drafts.review_apply_done {page_id, items:[{comment_id, note,
   resolve}]}`: one item per handled thread, page and cart alike. `note`
   says what changed and the new version number; for a cart thread it names
   the new cart version. Set `resolve:false` for threads you asked about
   instead of fixing.
7. Send the review link again for the next round.

## Rules

- Preserve section ids, `data-lx-block-id` values and cart module ids;
  comments anchor to them.
- Ask the user instead of guessing when threads conflict, when a thread is
  `stale` and its target has changed since, or when `block_found` is false.
- Humans and agents can both reply and resolve, and humans may reopen a
  thread. Always re-read with `review_feedback` (or
  `lexsis_pages.comments_list`) before acting; never trust an earlier read.
- Single-thread work uses `lexsis_drafts.comment_create`,
  `lexsis_drafts.comment_reply` and `lexsis_drafts.comment_resolve`.
  `comment_reply` and `comment_resolve` work on cart threads too.
- Do not publish while threads are open unless the user says so. When page
  and cart drafts were reviewed together, publish them together with
  `lexsis_live_ops.publish_with_cart` (`lexsis-mcp-contract.md`).
- Do not tell reviewers the cart is a sample: an order placed from the
  review link is real and is tagged `lexsis_review`.
- If a review or preview URL leaked to someone who should not comment,
  `lexsis_drafts.review_token_rotate {page_id}` invalidates every URL shared
  so far; fetch the page again for a fresh `review_url`.
- Comments are real merchant data. Do not leave test comments.
