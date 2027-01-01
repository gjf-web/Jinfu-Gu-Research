# AI Start Here — `Jinfu-Gu-Research`

This repository is the **public, score-free** working-preprint showcase and cryptographic archive for Jinfu Gu (`132` live preprints, `8` consolidated predecessors, `5` withdrawn to arXiv).

## Fast Zero-Dependency Commands

```bash
# 1. Query papers, Lean 4 grades, and research IDs (<0.1s, zero external deps)
python3 scripts/ai_showcase_query.py --lean-grade end_to_end_closed
python3 scripts/ai_showcase_query.py --research-id UP26-001 --json
python3 scripts/ai_showcase_query.py --keyword "squashed" --limit 10

# 2. Fast pre-push integrity checks (<2s)
python3 scripts/curate.py --check
python3 scripts/discoverability.py --check
node scripts/build-search.mjs --check
node tests/search.mjs
python3 scripts/verify_catalogue_bridge.py
python3 scripts/check_showcase_hygiene.py
```

## Canonical Machine-Readable Files

| File | Purpose |
| :--- | :--- |
| `catalogue-bridge.json` | **Score-free public projection** linking showcase slugs to permanent `research_id`, honest `lean_grade`, `checks_zip`, `latex_source`, and `arxiv_id` (`v2_score`/`v2_grade` forbidden here). |
| `research.json` | Full catalogue of all `132` live preprints (titles, questions, results, scopes, sources, PDF/BibTeX URLs). |
| `lean-audits.json` | Machine-readable index of all Lean 4.19.0 audit bundles (`<slug>/lean/lean-audit.zip`). |
| `questions/problems.json` | Question-first index used by search and discovery. |
| `public-versions.json` | Page SHA-256 digests and public version metadata. |
| `llms.txt` | Compact Markdown overview for LLM readers. |

## Hard Public-Repo Rules

1. **Zero internal scores**: Never add `v2_score`, `v2_grade`, or internal ranking tables to this public repo. They live strictly in the private companion research repository.
2. **Zero clickable private links**: Never publish clickable `https://` links pointing to the private `open-problems-and-solutions` repository (external visitors get 404). Record private provenance as plain text (`upstream_archive_ref: "open-problems-and-solutions:..."`).
3. **Zero arXiv duplication**: Withdrawn arXiv papers remain recorded in `catalogue-bridge.json` (`status: "withdrawn_to_arxiv"`), while `arxiv.json` holds `0` hosted records.
4. **Never mutate historical PDFs/ZIPs**: Always keep `<slug>/SHA256SUMS` accurate after editing metadata or HTML pages.

See [AGENTS.md](AGENTS.md) for the full publishing & consolidation protocol.
