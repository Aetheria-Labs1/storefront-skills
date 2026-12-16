#!/usr/bin/env python3
"""Build generated distributions from the canonical skills/ tree.

Canonical source of truth: skills/<name>/SKILL.md (Agent Skills spec,
agentskills.io) with shared resources at
skills/storefront-engine/references/.

Everything else is DERIVED:
  chatgpt/plugin.json   — ChatGPT plugin manifest (portable agent-plugins schema)
  chatgpt/mcp.json      — Lexsis MCP over streamable HTTP with OAuth (DCR)

The repository root is the Claude plugin package, so Claude, Codex, Cursor,
and skills.sh all consume the same canonical `skills/` tree. Codex and Cursor
also discover it through `.agents/skills`.

Also validates:
  - spec frontmatter on every skill (name == dirname, <=64 chars, description
    non-empty <=500 chars — the Codex cap, stricter than the spec's 1024)
  - all symlinks resolve
  - no retired tool names anywhere
  - phase numbering is the contiguous Phase 1-5 scheme

Usage:
  python3 scripts/build-distributions.py           # regenerate
  python3 scripts/build-distributions.py --check   # CI: fail if anything would change
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REFERENCES = SKILLS / "storefront-engine" / "references"
LEGACY_CLAUDE_PLUGIN_ROOT = ROOT / "plugins" / "lexsis-storefront-skills"
SHARED_RESOURCE_DIRS = {"storefront-engine"}
SKILL_SHARED_REFERENCES = {
    "cart": {
        "cart-composition.md",
        "cart-profile-management.md",
        "module-authoring.md",
        "styling-hooks.md",
    },
    "plan-page": {
        "anti-patterns/page-build-lessons.md",
        "plan-page.md",
        "page-type-guide.md",
        "planning-rules.md",
        "offers/offer-strategy.md",
        "offers/offer-stacking.md",
        "motion-types.md",
        "motion-choreography.md",
        "motion-presets.md",
    },
    "visualize-page": set(),
    "conversion-carousel": set(),
    "product-motion": {
        "motion-presets.md",
        "motion-types.md",
        "motion-choreography.md",
        "motion-page-recipe.md",
        "motion-video-recipe.md",
        "animation-system.md",
        "asset-prep.md",
        "design-rules.md",
        "assets/video-rules.md",
    },
    "plan-assets": {
        "anti-patterns/page-build-lessons.md",
        "asset-prep.md",
    },
    "design-page": {
        "anti-patterns/page-build-lessons.md",
        "page-portfolio.md",
        "design-authoring.md",
        "hosted-design-review.md",
        "motion-types.md",
        "motion-choreography.md",
        "motion-page-recipe.md",
        "motion-presets.md",
        "animation-system.md",
    },
    "plan-campaign": {
        "page-portfolio.md",
        "segments.md",
        "ab-testing.md",
        "ad-to-page.md",
    },
    "ab-test": {
        "anti-patterns/page-build-lessons.md",
        "page-portfolio.md",
        "animation-system.md",
        "ab-testing.md",
        "segments.md",
        "consumer-behavior-cro.md",
        "offers/offer-strategy.md",
    },
    "audit": {
        "industry-cro.md",
        "evidence-led-cro.md",
        "consumer-behavior-cro.md",
        "design-rules.md",
        "page-types/",
        "workflows/",
        "anti-patterns/",
        "offers/offer-ledger.md",
        "offers/offer-strategy.md",
        "offers/offer-stacking.md",
        "copy/",
        "proof/",
    },
    "optimize": {
        "page-portfolio.md",
        "industry-cro.md",
        "evidence-led-cro.md",
        "animation-system.md",
        "consumer-behavior-cro.md",
        "design-rules.md",
        "lexsis-design-capabilities.md",
        "page-types/",
        "workflows/",
        "authoring/",
        "anti-patterns/",
        "plan-page.md",
        "page-editing.md",
        "qa-recipe.md",
        "quiz-authoring.md",
        "segments.md",
        "offers/offer-ledger.md",
        "offers/offer-strategy.md",
        "offers/offer-stacking.md",
        "assets/generation-policy.md",
        "copy/",
        "proof/",
    },
    "publish": {
        "anti-patterns/page-build-lessons.md",
        "segments.md",
        "page-portfolio.md",
        "workflow-intent.md",
    },
    "full-funnel-analysis": {
        "page-portfolio.md",
        "analytics.md",
        "evidence-led-cro.md",
        "consumer-behavior-cro.md",
        "page-editing.md",
        "ab-testing.md",
    },
    "quiz": {
        "quiz-authoring.md",
    },
}

RETIRED_TOOLS = [
    "write_vibe_page",
    "preview_vibe_page",
    "get_cart_config",
    "update_cart_config",
    "validate_cart_rules",
    "validate_vibe_page",
    "publish_vibe_page",
    "update_page_section",
    "preview_section_update",
    "edit_asset",
]

STALE_GUIDANCE = {
    "CDN included in renderer": "Tailwind is compiled page-wide; there is no runtime Tailwind CDN",
    "score > 0.7": "template search does not expose a stable score threshold",
}

REFERENCE_PATH_RE = re.compile(
    r"((?:storefront-engine/)?references/[A-Za-z0-9_./-]+\.md)"
)
SHARED_REFERENCE_DEP_RE = re.compile(
    r"(?:`|\()(?:(?:skills/)?storefront-engine/references/|references/)?"
    r"((?:[a-z0-9_-]+/)*[A-Za-z0-9_-]+\.md)(?:`|\))"
)

CORPUS_REFERENCE_BRIDGES = {
    "ab-testing.md", "ad-to-page.md", "animation-system.md", "asset-prep.md",
    "blob-shapes.md", "cart-composition.md", "cart-profile-management.md",
    "consumer-behavior-cro.md", "conversion-psychology.md", "cro-research.md",
    "design-assets.md", "design-enrichment.md", "design-rules.md",
    "generate-bundle-page.md", "generate-collection.md", "generate-editorial.md",
    "generate-homepage.md", "generate-landing-page.md", "generate-listicle.md",
    "generate-pdp.md", "generation-protocol.md", "island-patterns.md",
    "island-presets.md", "lexsis-mcp-contract.md", "page-files.md", "plan-page.md",
    "product-grid.md", "qa-recipe.md", "resource-templates.md",
    "source-artifact-workflow.md",
    "source-format.md", "traffic-source-google.md", "traffic-source-meta.md",
    "traffic-source-tiktok.md", "vertical-beauty.md", "vertical-fashion.md",
    "vertical-food.md", "vertical-home.md", "vertical-luxury.md",
    "vertical-supplements.md", "visual-craft.md", "workflow-intent.md",
}

PLAIN_SCALAR_HAZARD = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*): (\S.*)$")


def unsafe_frontmatter_scalars(path: Path) -> list[str]:
    """Frontmatter values a strict YAML parser rejects.

    The skills CLI parses SKILL.md frontmatter with a real YAML parser. An
    unquoted plain scalar may not contain ": " or " #": the parser raises
    "Nested mappings are not allowed in compact mappings" and the skill is
    dropped from discovery, so the published skill silently disappears.
    Quote the value or rephrase it.
    """
    match = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.S)
    if not match:
        return []
    problems = []
    for line in match.group(1).split("\n"):
        found = PLAIN_SCALAR_HAZARD.match(line)
        if not found:
            continue
        key, value = found.groups()
        if value[0] in "\"'|>[{&*!":  # quoted, block or flow scalar: parser-safe
            continue
        for hazard in (": ", " #"):
            if hazard in value:
                problems.append(
                    f"{path.parent.name}: frontmatter {key!r} is an unquoted scalar "
                    f"containing {hazard!r}; strict YAML parsers reject it and the "
                    "skills CLI drops the skill. Quote the value or rephrase."
                )
    return problems


def parse_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError(f"{path}: missing frontmatter")
    fm: dict[str, str] = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, m.group(2)


def plugin_version() -> str:
    pj = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    return pj["version"]


def remove_legacy_claude_plugin(*, check: bool) -> list[str]:
    """Remove the old duplicate Claude package that confused skills update."""
    if not LEGACY_CLAUDE_PLUGIN_ROOT.exists():
        return []
    changed = [str(LEGACY_CLAUDE_PLUGIN_ROOT.relative_to(ROOT))]
    if not check:
        if LEGACY_CLAUDE_PLUGIN_ROOT.is_dir():
            shutil.rmtree(LEGACY_CLAUDE_PLUGIN_ROOT)
        else:
            LEGACY_CLAUDE_PLUGIN_ROOT.unlink()
        plugins_dir = LEGACY_CLAUDE_PLUGIN_ROOT.parent
        if plugins_dir.is_dir() and not any(plugins_dir.iterdir()):
            plugins_dir.rmdir()
    return changed


def expand_reference_dirs(names: set[str]) -> set[str]:
    """`page-types/` in SKILL_SHARED_REFERENCES means every .md in that directory."""
    expanded: set[str] = set()
    for name in names:
        if name.endswith("/") and (REFERENCES / name).is_dir():
            expanded.update(
                str(path.relative_to(REFERENCES))
                for path in sorted((REFERENCES / name).glob("*.md"))
            )
        else:
            expanded.add(name)
    return expanded


def shared_reference_closure(names: set[str]) -> set[str]:
    names = expand_reference_dirs(names)
    pending = list(names)
    resolved = set(names)
    while pending:
        name = pending.pop()
        source = REFERENCES / name
        if not source.is_file():
            continue
        for dependency in SHARED_REFERENCE_DEP_RE.findall(source.read_text()):
            if dependency == name or not (REFERENCES / dependency).is_file():
                continue
            if "/" in name and "/" not in dependency and dependency not in CORPUS_REFERENCE_BRIDGES:
                continue
            if dependency not in resolved:
                resolved.add(dependency)
                pending.append(dependency)
    return resolved


def packaged_reference_content(source: Path) -> str:
    return (
        source.read_text()
        .replace("skills/storefront-engine/references/", "references/")
        .replace("storefront-engine/references/", "references/")
    )


def skill_reference_roots(skill_name: str) -> set[str]:
    roots = set(SKILL_SHARED_REFERENCES.get(skill_name, set()))
    skill = SKILLS / skill_name / "SKILL.md"
    for reference in REFERENCE_PATH_RE.findall(skill.read_text()):
        roots.add(reference.split("references/", 1)[1])
    return roots


def sync_skill_shared_references(*, check: bool) -> list[str]:
    """Materialize shared docs inside public skills for per-skill installers."""
    changed: list[str] = []
    for skill in sorted(SKILLS.iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue
        skill_name = skill.name
        names = skill_reference_roots(skill_name)
        target_dir = SKILLS / skill_name / "references"
        resolved = shared_reference_closure(names)
        for target in sorted(target_dir.rglob("*.md")):
            name = str(target.relative_to(target_dir))
            if name not in resolved:
                changed.append(f"{target.relative_to(ROOT)} (obsolete generated reference)")
                if not check:
                    target.unlink()
        for name in sorted(resolved):
            source = REFERENCES / name
            target = target_dir / name
            if not source.is_file():
                changed.append(
                    f"{target.relative_to(ROOT)} (missing source {source.relative_to(ROOT)})"
                )
                continue
            expected = packaged_reference_content(source)
            if not target.is_file() or target.read_text() != expected:
                changed.append(str(target.relative_to(ROOT)))
                if not check:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text(expected)
    return changed


def validate() -> list[str]:
    errors: list[str] = []

    codex_version = json.loads(
        (ROOT / "codex/.codex-plugin/plugin.json").read_text()
    ).get("version")
    if codex_version != plugin_version():
        errors.append(
            f"plugin version drift: Claude={plugin_version()!r}, "
            f"Codex={codex_version!r}"
        )

    for skill_dir in sorted(SKILLS.iterdir()):
        if not skill_dir.is_dir():
            continue
        sk = skill_dir / "SKILL.md"
        if not sk.exists():
            if skill_dir.name in SHARED_RESOURCE_DIRS:
                continue
            errors.append(f"{skill_dir.name}: no SKILL.md")
            continue
        try:
            fm, body = parse_frontmatter(sk)
        except ValueError as e:
            errors.append(str(e))
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != skill_dir.name:
            errors.append(f"{skill_dir.name}: frontmatter name {name!r} != directory name (spec requires match)")
        if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name or "x"):
            errors.append(f"{skill_dir.name}: name violates spec (<=64 chars, lowercase/digits/hyphens)")
        if not desc:
            errors.append(f"{skill_dir.name}: empty description")
        elif len(desc) > 500:
            errors.append(f"{skill_dir.name}: description {len(desc)} chars > 500 (Codex cap)")
        errors.extend(unsafe_frontmatter_scalars(sk))
        for tool in RETIRED_TOOLS:
            if tool in body:
                errors.append(f"{skill_dir.name}: references retired tool {tool}")
        for reference in REFERENCE_PATH_RE.findall(body):
            if reference.startswith("storefront-engine/"):
                candidates = [
                    ROOT / "skills" / reference,
                ]
            else:
                candidates = [
                    skill_dir / reference,
                ]
            if not any(path.is_file() for path in candidates):
                errors.append(
                    f"{skill_dir.name}: references missing document {reference}"
                )
        if re.search(r"<[^>]+data-island=|data-props=['\"]", body):
            errors.append(
                f"{skill_dir.name}: raw compiled island markup in an authoring skill; "
                "use <lx-island> source format instead"
            )

    # Phase scheme: nothing outside Phase 1-5 / 4a / 4b
    bad_phase = re.compile(r"Phase (-1|0|2A|2B|A\b|B\b)")
    for md in SKILLS.rglob("*.md"):
        text = md.read_text()
        for stale, replacement in STALE_GUIDANCE.items():
            if stale in text:
                errors.append(
                    f"{md.relative_to(ROOT)}: stale guidance {stale!r}; {replacement}"
                )
        for i, line in enumerate(text.split("\n"), 1):
            if bad_phase.search(line):
                errors.append(f"{md.relative_to(ROOT)}:{i}: stale phase numbering: {line.strip()[:80]}")

    for reference in REFERENCES.rglob("*.md"):
        text = reference.read_text()
        if re.search(r"<[^>]+data-island=|data-props=['\"]", text):
            errors.append(
                f"{reference.relative_to(ROOT)}: use source-format markup, not compiled island examples"
            )

    # Local agent discovery remains a symlink to the canonical tree.
    for link in [ROOT / ".agents/skills"]:
        if not link.is_symlink():
            errors.append(f"{link.relative_to(ROOT)}: expected symlink")
        elif not link.resolve().exists():
            errors.append(f"{link.relative_to(ROOT)}: broken symlink")

    return errors


def derived_counts() -> dict[str, int]:
    islands_dir = REFERENCES / "islands"
    schemas = [
        json.loads(path.read_text())
        for path in islands_dir.glob("*/schema.json")
    ]
    return {
        "skills": len([d for d in SKILLS.iterdir() if d.is_dir() and (d / "SKILL.md").exists()]),
        "references": len(
            [p for p in REFERENCES.rglob("*.md") if "islands" not in p.parts]
        ),
        "island_schemas": len(schemas),
        "active_islands": sum(
            not schema.get("deprecated", False) for schema in schemas
        ),
    }


def check_chatgpt_listing(plugin: dict) -> None:
    """OpenAI public-submission limits (developers.openai.com/plugins/deploy/submission)."""
    ui = plugin["extensions"]["com.openai"]["interface"]
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", plugin["name"]) and len(plugin["name"]) <= 64
    assert len(ui["displayName"]) <= 30, "displayName > 30"
    assert len(ui["shortDescription"]) <= 30, "shortDescription > 30"
    assert len(ui["longDescription"]) <= 4000, "longDescription > 4000"
    assert len(ui["defaultPrompt"]) <= 3 and all(len(p) <= 128 for p in ui["defaultPrompt"]), "defaultPrompt"
    assert len(plugin["keywords"]) <= 25, "keywords > 25"
    for k in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        assert ui[k].startswith("https://") and len(ui[k]) <= 1024, k


def build_chatgpt() -> dict[str, str]:
    """ChatGPT plugin: same skills as Codex, portable manifest, OAuth MCP.

    chatgpt/skills is a checked-in symlink to ../skills; zip with
    scripts/package-chatgpt.sh so the upload carries real folders.
    """
    codex = json.loads((ROOT / "codex/.codex-plugin/plugin.json").read_text())
    plugin = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": codex["name"],
        "version": plugin_version(),
        "description": codex["description"],
        "author": codex["author"],
        "homepage": codex["homepage"],
        "repository": codex["repository"],
        "license": codex["license"],
        "keywords": codex["keywords"],
        "mcpServers": "./mcp.json",
        "extensions": {"com.openai": {"interface": {
            **codex["interface"],
            "supportURL": "https://docs.trylexsis.com/troubleshooting",
            "privacyPolicyURL": "https://trylexsis.com/privacy-policy",
            "termsOfServiceURL": "https://trylexsis.com/terms-of-service",
            "logo": "./assets/logo.png",
            "composerIcon": "./assets/logo.png",
        }}},
    }
    mcp = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {
            "lexsis-ai": {
                "type": "streamable-http",
                "url": "https://mcp.trylexsis.com/mcp",
                "extensions": {"com.openai": {"auth": {"type": "oauth", "client": {"mode": "dcr"}}}},
            }
        },
    }
    check_chatgpt_listing(plugin)
    dump = lambda o: json.dumps(o, indent=2) + "\n"
    return {"chatgpt/plugin.json": dump(plugin), "chatgpt/mcp.json": dump(mcp)}


def main() -> int:
    check = "--check" in sys.argv

    shared_reference_changes = sync_skill_shared_references(check=check)
    legacy_plugin_changes = remove_legacy_claude_plugin(check=check)
    errors = validate()
    if errors:
        print(f"VALIDATION FAILED ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1

    outputs = build_chatgpt()
    # Generated output must never carry retired tools — if it does, a canonical
    # skill re-introduced one and the allowlist above needs pruning.
    for rel, content in outputs.items():
        for tool in RETIRED_TOOLS:
            if tool in content:
                print(f"FATAL: generated {rel} would contain retired tool {tool}")
                return 1
    changed = [*shared_reference_changes, *legacy_plugin_changes]
    for rel, content in outputs.items():
        path = ROOT / rel
        if not path.exists() or path.read_text() != content:
            changed.append(rel)
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)

    counts = derived_counts()
    print(f"skills={counts['skills']} references={counts['references']} island_schemas={counts['island_schemas']}")
    if check:
        if changed:
            print(f"DRIFT: {len(changed)} generated file(s) out of date: {', '.join(changed)}")
            print("Run: python3 scripts/build-distributions.py")
            return 1
        print("All generated distributions up to date.")
    else:
        print(f"Regenerated: {', '.join(changed) if changed else 'nothing (already current)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
