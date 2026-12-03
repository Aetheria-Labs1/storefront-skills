# Page Review Loop

Collect feedback on a hosted draft through a review link instead of asking
for chat descriptions or screenshots. The reviewer clicks a section (or a
block inside it) on the live preview and leaves a comment; you read every
open thread in one call and fix them in one versioned edit.

## When to offer it

- After hosted QA passes on a draft, offer a review link before asking
  "any changes?".
- The user can also create one in the app: page header, "View live"
  dropdown, Review link.
- Reuse an active link: `lexsis_pages.review_links_list {page_id}` first.
  Only call `lexsis_drafts.review_link_create {page_id}` when none is
  active. The token in `review_url` is shown once; send it to the user
  right away.

## The loop

1. Send `review_url`. Tell the user to comment, then say when they are done.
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
7. Send the same link back for the next round.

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
- When the review is finished, `lexsis_drafts.review_link_revoke {page_id,
  link_id}`.
- Links and comments are real merchant data. Do not create throwaway links
  or test comments.
