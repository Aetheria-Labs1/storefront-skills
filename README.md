# Lexsis AI — Storefront Skills

> Native AI workflows for building high-converting Shopify storefront pages, carts, and experiments. One canonical skill set ([Agent Skills standard](https://agentskills.io)), consumable from Claude Code, OpenAI Codex, Cursor, and custom GPTs.

## The one-line install

```bash
npx skills add Aetheria-Labs1/storefront-skills
```

[skills.sh](https://skills.sh) symlinks the canonical `skills/` into whichever agents you use. Or install per-platform:

## Install the Lexsis MCP

This installer adds the full Lexsis storefront skill pack for the selected
clients, configures the credential-free remote MCP, and opens OAuth on first
use:

```bash
curl -fsSL https://mcp.trylexsis.com/install.sh -o /tmp/lexsis-mcp-install.sh
sh /tmp/lexsis-mcp-install.sh
```

Choose one or more supported clients interactively, or pass a target directly:

```bash
sh /tmp/lexsis-mcp-install.sh codex
sh /tmp/lexsis-mcp-install.sh claude-project
sh /tmp/lexsis-mcp-install.sh cursor-global
sh /tmp/lexsis-mcp-install.sh --dry-run auto
```

The installer never stores a user credential. Restart the client and complete
the Lexsis OAuth prompt when it first connects. Select the workspaces and
minimum Read, Build, or Publish access needed for the task. Use `--skip-skills`
for an MCP-only setup.

## Install (Claude Code)

```bash
# 1. Register marketplace (one-time)
/plugin marketplace add lexsis https://github.com/Aetheria-Labs1/storefront-skills

# 2. Install
/plugin install lexsis-storefront-skills@lexsis
```

Skills auto-load, the MCP auto-configures, and every skill is invocable as `/skill-name`.

## Install (OpenAI Codex)

```bash
codex plugin marketplace add Aetheria-Labs1/storefront-skills --ref main
codex plugin add lexsis-storefront-skills@lexsis-storefront
```

Or zero-install: clone the repo anywhere inside your project — Codex discovers `.agents/skills/` automatically. Invoke with `$skill-name` (`$design-page`, `$cart`) or let Codex select from your request. Complete the `lexsis-ai` OAuth prompt when Codex requests MCP access.

## Install (Cursor)

Nothing to copy. Cursor reads the Agent Skills standard from `.agents/skills/` natively — clone the repo (or use `npx skills add`) and the skills appear. The old `cursor/rules/*.mdc` file is gone as of v5.0.0.

## Install (ChatGPT plugin)

`chatgpt/` is a ChatGPT plugin: the same skills plus the Lexsis MCP, which
connects with OAuth on first use.

- **Business / Enterprise / Edu workspace:** run `./scripts/package-chatgpt.sh`
  (or download the zip from the release), then a workspace admin opens
  **Admin console → Plugins → Add → Upload plugin** and uploads
  `lexsis-storefront-chatgpt-<version>.zip`. Members install it from the
  Plugins directory and select **Connect**.
- **Just the tools, any eligible account:** chatgpt.com/plugins → **+** →
  **Add custom MCP server** → `https://mcp.trylexsis.com/mcp` → OAuth →
  **Create as a plugin**. This gives the Lexsis tools without the skills.
- **Plus / personal accounts:** use the Custom GPT below.

`chatgpt/plugin.json` and `chatgpt/mcp.json` are generated; `chatgpt/skills`
links to `skills/`.

## Install (Custom GPT)

1. Copy `gpt/instructions.md` → paste into GPT Instructions
2. Upload `gpt/knowledge.md` as a Knowledge file

Both files are **generated** from the canonical skills by `scripts/build-distributions.py` — never edit them by hand.

## What's Included

- **10 focused storefront commands** — six reviewed-workflow commands and four independent operations
- **2 agents** (cro-analyzer, page-builder) for Claude Code
- Shared CRO, vertical, traffic-source, workflow, and island references under `skills/storefront-engine/references/`, including the house `design-rules.md` and `island-presets.md`
- **Page-type contracts** (`references/page-types/`): 30 ecommerce page types
  (ad landing, PDP, advertorial, listicle, quiz funnel, bundle, offer, sale,
  gifting, launch, subscription, UGC, homepage, collection and more), each with
  mandatory and forbidden sections, an above-the-fold recipe, proof density,
  CTA and price rules, imagery jobs, a step-by-step `## Workflow` (context reads, then per section:
  media, island, copy) and a machine-readable default checklist shared by
  hosted review and repository regression tests
- **Proof, offer, asset, anti-pattern and copy rule corpora**
  (`references/proof/`, `offers/`, `assets/`, `anti-patterns/`, `copy/`):
  review sourcing with a zero-review playbook, press and badge verification,
  UGC rights, compare-at legality by jurisdiction, urgency rules, campaign
  calendar, funnel stages, an ALLOW / ASK / NEVER image-generation policy,
  slot specs, a dark-pattern catalogue with regulator text, a lintable AI-slop
  copy blacklist, copy frameworks and a message-match scorecard
- **Workflows** (`references/workflows/`): the `/plan-assets` per-section loop
  (catalog media, library search, merchant sources, then permitted production)
  and how to pick and configure
  islands live through `lexsis_design.islands` and `island_schema`
- **MCP playbooks** (`references/mcp-playbooks/`): the exact `router.action`
  sequence per stage and per page type
- A consumer-behavior CRO framework that turns shopper uncertainty, gallery
  gaps, compatibility, solution completion, trust, and mobile context into
  page-specific hypotheses instead of generic conversion modules
- **51 active islands** plus 7 deprecated compatibility contracts under
  `skills/storefront-engine/references/islands/`
- Vertical expertise: beauty, supplements, fashion, food, luxury, home
- Traffic-source patterns: Meta, Google, TikTok

## Skills

Invoke as `/name` (Claude Code) or `$name` (Codex); most also trigger automatically from a matching request.

| Skill | What it does |
|-------|--------------|
| `setup` | Save structured brand, design, product, persona, rules, and theme context |
| `plan-page` | Finalize strategy, sections, responsive layout, copy, proof, offers, claims, template direction, and asset requirements |
| `visualize-page` | Create mobile-first concept frames, then infer or generate larger-screen treatments |
| `plan-assets` | Resolve mobile assets first, then produce and verify their larger-screen variants |
| `design-page` | Implement `PLAN_APPROVED` with `ASSETS_READY`, create one unpublished hosted draft, run hosted QA at 390/768/1280, apply edits, return `DESIGN_APPROVED` |
| `quiz` | Build product finders and branching journeys with real catalog results, optional response saving, and hosted QA |
| `publish` | Release a `DESIGN_APPROVED` draft version only after explicit approval |
| `optimize` | Score an existing page, propose a strict optimization plan, apply approved changes |
| `plan-campaign` | Route a batch of ads to existing pages, segments or tests using the store's page memory (`pages.md`); stops at an approved `campaign-plan.md` |
| `ab-test` | Carry out an approved campaign plan's segments and tests, or analyze a Lexsis page URL, build verified challengers, and create or evaluate a draft A/B test; keeps `pages.md` current |
| `cart` | Inspect, assign, and edit cart profiles |
| `full-funnel-analysis` | Analyze every live page that gets traffic, find what works and what leaks, and apply approved fixes without changing ad URLs |

## Workflow Sequence

Run setup once for the stores and themes you use:

```text
/setup
```

The normal page workflow is:

```text
/setup
  → /plan-page
  → /visualize-page (optional)
  → /plan-assets
  → /design-page
  → /publish (separate approval)
```

| Step | Output |
|------|--------|
| `/setup` | Structured store context indexed by workspace, store, and theme |
| `/plan-page` | Complete page specification; `PLAN_APPROVED` after explicit approval |
| `/visualize-page` | Optional mobile-first concept frames and responsive implications; `VISUAL_DIRECTION_APPROVED` or skipped |
| `/plan-assets` | Mobile-first permanent bindings plus larger-screen outputs; `ASSETS_READY`, pending, or blocked |
| `/design-page` | Canonical source and islands from approved inputs; `DRAFT_CREATED`, then `DESIGN_APPROVED` after hosted QA at 390/768/1280 |
| `/publish` | Explicit release of the `DESIGN_APPROVED` page version |

For a batch of ads, plan the campaign first and build pages only where the
plan says so:

```text
/plan-campaign  (CAMPAIGN_PLAN_APPROVED)
  → /ab-test     segments and tests on existing pages, then the ad links
  → /plan-page   only for new pages the plan approved
```

When several saved stores or themes are available, every page records the
selected `storeId` and `themeId`; it never silently switches themes. Commands
remain independently invokable, and explicitly skipped steps are recorded in
the task handoff.

`plan-page` finalizes the page narrative, customer-facing copy, proof and
offer decisions, responsive layout, template direction, and production asset
requirements. `visualize-page` is an optional concept-review loop.
`plan-assets` searches real product and library media first, manages choices
and uploads, discovers available production capabilities dynamically, imports
external output, and returns permanent verified bindings. `design-page`
places the approved copy and assets, authors readable `<lx-island>` source,
compiles it, creates one unpublished hosted draft, and runs hosted QA.

The workflow infers only question depth and publish-versus-draft intent from
the request; plan approval before design and publishing approval are never
inferred. Publishing, paid generation, deletion, and destructive changes retain
explicit authorization boundaries.

For quizzes, `/quiz` authors the live Quiz island, validates all paths and real
product/variant results, and can return `DESIGN_APPROVED` for `/publish`. Optional
saving uses a version-bound capture policy: inspect and prepare, activate with
explicit approval, publish the matching page version, then verify the saved
response. Saving consent and analytics consent remain independent. Draft preview
does not prove production capture; contact collection does not send result email.

## MCP Server

- **Codex and Claude Code:** connect the hosted `lexsis-ai` HTTP server and
  complete browser OAuth when prompted. User API keys and manually configured
  `Authorization` headers are not supported.

## Lexsis CLI

When the agent can run shell commands (Claude Code, Codex, Cursor, Cowork with
network access), skills write pages through [`@lexsis/cli`](https://www.npmjs.com/package/@lexsis/cli):
the page is a local folder of files, and `new`, `pull`, `diff` and `push` turn
it into draft versions. The skills fetch a 15-minute token from the MCP
(`lexsis_build` action `push_token`); nothing to configure. Without a shell
(claude.ai chat, Custom GPT) they make the same `lexsis_build` calls inline.
The CLI never publishes.

## Optional Capabilities

Visual concepts and asset production dynamically inspect the tools installed
in the current client. No external provider is required or assumed; Lexsis
capabilities remain available as the fallback.

## Repo Structure

```
storefront-skills/
├── skills/                          ← CANONICAL public Agent Skills
│   ├── design-page/                 ← source composition + hosted draft workflow
│   ├── plan-assets/                 ← production asset resolution
│   ├── visualize-page/              ← optional concept workflow
│   └── storefront-engine/           ← shared resources, not a public command
│       └── references/              ← workflow guidance + island schemas
├── .claude-plugin/                  ← marketplace + Claude plugin manifests
├── agents/                          ← Claude page-builder and CRO agents
├── .mcp.json                        ← Claude plugin MCP configuration
├── .agents/skills → skills/         ← Codex + Cursor native discovery (symlink)
├── codex/                           ← Codex plugin manifest + MCP config
├── chatgpt/                         ← GENERATED — ChatGPT plugin (manifest + OAuth MCP)
├── gpt/                             ← GENERATED — custom GPT instructions + knowledge
├── cursor/                          ← pointer README (Cursor needs no copies)
└── scripts/build-distributions.py   ← regenerates Claude/GPT outputs and validates everything
```

One source of truth: edit `skills/`, run `python3 scripts/build-distributions.py`,
commit. The repository root is also the Claude plugin package, preventing
duplicate skill paths during `npx skills update`. CI fails on drift.

The Claude and Codex plugins plus the GPT distribution package the shared
`storefront-engine/references/` corpus. Public skill entrypoints remain
self-contained: the build copies each consumed shared reference into that
skill's own `references/` directory. Clients that install individual skills
therefore do not depend on a missing sibling `storefront-engine` directory.

> **Windows note:** `.agents/skills` is a convenience symlink for local agent
> discovery. The published Claude plugin uses real copied files and does not
> depend on symlink support.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). Short version: edit canonical `skills/` only; the build script and CI keep every distribution in sync. Skill frontmatter must pass the [Agent Skills spec](https://agentskills.io/specification) (name = directory name, ≤64 chars; description ≤500 chars).

## License

MIT — [LICENSE](./LICENSE)

---

Built with [Lexsis AI](https://trylexsis.com)
