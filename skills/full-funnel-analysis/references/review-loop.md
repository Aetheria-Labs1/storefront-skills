# Page Review Loop

Collect feedback on a hosted draft through its preview instead of asking for
chat descriptions or screenshots. Every `preview_url` Lexsis returns (page
create, edits, `lexsis_pages.get`, the app's Preview link) already lets
reviewers comment: they click a section (or a block inside it) and leave a
comment. You read every open thread in one call and fix them in one
versioned edit. There is no separate review link to create.

## When to offer it

- After hosted QA passes on a draft, send the `preview_url` and say the user
  can comment on it directly, before asking "any changes?".
- Send the `preview_url` exactly as returned. It carries the page's comment
  token (`lx_review`); a URL built by hand from the handle cannot comment.

## The loop

1. Send the `preview_url`. Tell the user to comment, then say when they are done.
2. `lexsis_pages.review_feedback {page_id}`: every OPEN thread grouped by
   section, with the section's current source, replies, `stale` (left on an
   older version) and `block_found` (false when the commented block no
   longer exists).
3. Plan ALL changes across all threads before editing.
4. One `lexsis_build.get` / `lexsis_build.patch` / `lexsis_build.commit`
   for the whole round. No per-thread edits.
5. Hosted QA on the new version (`qa-recipe.md`).
6. `lexsis_drafts.review_apply_done {page_id, items:[{comment_id, note,
   resolve}]}`: one item per handled thread. `note` says what changed and
   the new version number. Set `resolve:false` for threads you asked about
   instead of fixing.
7. Send the preview URL again for the next round.

## Rules

- Preserve section ids and `data-lx-block-id` values; comments anchor to
  them.
- Ask the user instead of guessing when threads conflict, when a thread is
  `stale` and its target has changed since, or when `block_found` is false.
- Humans and agents can both reply and resolve, and humans may reopen a
  thread. Always re-read with `review_feedback` (or
  `lexsis_pages.comments_list`) before acting; never trust an earlier read.
- Single-thread work uses `lexsis_drafts.comment_create`,
  `lexsis_drafts.comment_reply` and `lexsis_drafts.comment_resolve`.
- Do not publish while threads are open unless the user says so.
- If a preview URL leaked to someone who should not comment,
  `lexsis_drafts.review_token_rotate {page_id}` invalidates every URL shared
  so far; fetch the page again for a fresh `preview_url`.
- Comments are real merchant data. Do not leave test comments.
