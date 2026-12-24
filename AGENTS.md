# Storefront Skills — Agent Guide

AI workflows for building high-converting Shopify storefronts with the Lexsis AI
MCP (https://mcp.trylexsis.com/mcp).

## Skills

Canonical skills live in `skills/<name>/SKILL.md` (Agent Skills standard,
https://agentskills.io) and are also exposed at `.agents/skills/` for agents
that discover that path natively. Invoke by name, or let your agent select from
each skill's description.

The normal reviewed workflow is Setup → Plan → Design → Publish. For a batch
of ads, Plan Campaign routes each ad to an existing page, segment or test
before any new page is planned. Optimize
scores and improves an existing page with the same plan blocks. Experiments,
carts, and quizzes are independent operations. Audit is a read-only report
that Optimize can act on. Product Motion plans and builds the page's one
motion moment (called from Plan and Design, or on its own for hero loops,
ads and reels). The fourteen
public commands remain independently invokable; explicit skips are recorded in
the task handoff.
Pages are written CLI first: a local folder of files sent with
`npx @lexsis/cli` (`new`, `pull`, `diff`, `push`) and a short-lived
`lexsis_build` token. Inline `lexsis_build` calls are the fallback when there
is no shell. Do not reintroduce local preview builds or local QA gates.
`/plan-page` delivers its plan as an HTML storyboard drawn by
`skills/plan-page/assets/storyboard-template.html`. That is the plan itself, not
a page preview: it never becomes page source. Keep the block types in the
template and in `references/storyboard.md` the same.

## Rules for agents working IN this repo

- `skills/` is the single source of truth. Never edit the generated
  `chatgpt/plugin.json` and `chatgpt/mcp.json`; `scripts/build-distributions.py`
  writes them. The repository root is the
  Claude plugin package and uses this same physical `skills/` tree; do not
  recreate a second plugin copy under `plugins/`.
- After editing any skill or reference, run
  `python3 scripts/build-distributions.py` and commit the regenerated output.
- Skill frontmatter must satisfy the Agent Skills spec: `name` equals the
  directory name (≤64 chars, kebab-case); `description` ≤500 chars.
- Shared reference docs live in `skills/storefront-engine/references/`; the
  `storefront-engine` directory is not a public skill. The rule corpora under
  `references/page-types/` (one contract per page type with a JSON checklist),
  `proof/`, `offers/`, `assets/`, `anti-patterns/`, `copy/` and
  `mcp-playbooks/` are loaded by `plan-page`, `design-page` and `optimize` as workflows (each type file's
  `## Workflow` plus the universal `workflows/` sub-procedures). Validation
  uses MCP compiler output and hosted review. Repository-only fixture checks
  live under `tests/support/` and are not shipped page-authoring steps. Island schemas live in
  `references/islands/<name>/schema.json`. Do not invent island names or props.
- Public skills installed individually must remain self-contained.
  `scripts/build-distributions.py` materializes the shared references declared
  in `SKILL_SHARED_REFERENCES` into each consuming skill's `references/`
  directory. Edit the shared source, never the generated local copy.
