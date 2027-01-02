# Jinfu-Gu-Research · Agent & Maintenance Protocol

This repository (`gjf-web/Jinfu-Gu-Research`) is the public non-arXiv working-preprint showcase and cryptographic edition archive for Jinfu Gu. All automated agents and maintainers MUST obey the rules below before modifying or pushing any file.

## 1. arXiv Exclusion & Solo Companion Policy
- **Strict arXiv exclusion**: Once a paper is posted on arXiv, withdraw its hosted landing page, PDF mirrors, evidence ZIP, redirect stubs, live catalogue entries, `archive.bib` entries, and public `catalogue-bridge.json` / `arxiv.json` / `lean-audits.json` entries from this repository; arXiv serves as the sole canonical public host. Withdrawn-to-arXiv audit tracking resides exclusively in the private companion research repository.
- **First-display non-arXiv priority retention**: If a preprint was **first displayed in this repository before** an independent external arXiv preprint on the same or overlapping topic (for example `catalytic-cost`, `exact-bell-self-testing`, `ising-gibbs-sampling`, and `laughlin-torus-gap`), keep it hosted here with a neutral first-display chronology and related-work note rather than withdrawing it. Only the author's own arXiv publications are withdrawn under the no-duplication rule.
- **Preserve solo non-arXiv companions**: Before withdrawing an arXiv paper, inspect its folder for any independent non-arXiv companion preprint (for example `beyond-entanglement-profiles`, which was rescued and promoted to a standalone top-level preprint when `three-qubit-entanglement` / `arXiv:2612.22293v1` was withdrawn).
- **Record withdrawals privately**: Log withdrawn arXiv slugs in the private companion research repository's `catalogue-bridge.json` (`status: "withdrawn_to_arxiv"`) and keep `scripts/timeline.py`'s historical git-replay exclusion tuple updated (matching the `anderson-interior` withdrawal precedent `11990da`). Never leave stale links in `featured.json`, `priority/records.json`, `lean-audits.json`, `citations.json`, `archive.bib`, `tests/queries.tsv`, or cross-referenced `<slug>/index.html` pages.

## 2. Consolidation of Earlier Base Preprints
- When an upgraded or merged general-theory paper supersedes one or more narrower showcase preprints (such as the `UP26-001`–`UP26-006` batch):
  1. Remove the superseded predecessor(s) from all live top-level catalogues (`research.json`, `questions/problems.json`, `index.html`, `zh/index.html`, `questions/`, `theorems/`, `sources/`, `papers/`, `topics/`, `README.md`, `QUESTIONS.md`, `llms.txt`, `public-versions.json`, `atom.xml`).
  2. **Preserve permanent URLs & provenance**: Keep every consolidated predecessor directory (`<old-slug>/`, PDF, `lean/` audit archive, `display-history.json`, `evidence/<old-slug>.zip`, and `timeline/` entry) intact with a top `#superseded-notice` banner and `"superseded_by"` field in `record.json`.
  3. Nest explicit links to each consolidated predecessor inside the new parent paper's `record.json["addenda"]` (`role: "predecessor"`), `<parent>/index.html` (`#earlier-editions`), `<parent>/README.md`, and `index.html` / `zh/index.html` cards.
  4. Register every consolidated predecessor in `scripts/evidence.py` and `scripts/timeline.py`'s `archived` set, and verify `scripts/build-search.mjs` indexes `role === "predecessor"` entries so predecessor titles/slugs remain searchable.

## 3. Cross-Repo Governance (`catalogue-bridge.json`) & Honest Verification Disclosure
- **Single source of truth (score-free public projection)**: Root `catalogue-bridge.json` (`projection: "public_score_free"`) is the **score-free public projection** of `open-problems-and-solutions/research/academic-value/catalogue-bridge.json`. Every live paper, consolidated predecessor, and withdrawn-to-arXiv record MUST appear with its exact `research_id` (or `null` if genuinely unmapped—never guess an ID), `lean_grade`, `checks_zip`, `latex_source`, and `arxiv_id`. **Hard rule: NEVER commit `v2_score`, `v2_grade`, or internal ranking tables to this public repository**; internal V2 scores reside strictly in the private companion research repo.
- **No clickable private-repo links**: Because `open-problems-and-solutions` is private, NEVER emit clickable `https://` links to it in public HTML, Markdown, JSON, or search files (external readers get 404). Preserve private provenance as plain text via `upstream_archive_ref: "open-problems-and-solutions:<path>"`.
- **Honest Lean 4 grading (no overclaiming)**: Always distinguish:
  - `end_to_end_closed`: Zero-assumption, zero-`sorry`, 3-axiom Lean 4.19.0 closure of core theorems.
  - `analytic_interface`: Logic verified in Lean 4 with explicitly isolated standard analytic/PDE/external interfaces.
  - `gap_flagged`: Formalization gap or discrepancy detected during audit; flagged for repair or withdrawal.
  - `base_only_python_new` / `python_checks_only`: New generalized theorems verified via offline Python `checks.zip` only, NOT Lean 4 formalized (inherited base Lean 4 audits must be explicitly scoped to the earlier base preprint).
- **Mandatory editorial disclosure**: Every new LaTeX manuscript (`main.tex`) and landing page (`index.html`) must include a `\paragraph{Scope and assistance.}` / `#verification` disclosure stating proved vs. numerically verified vs. open scope, AI assistance, exact verification boundary, and `This review preprint has not been externally peer reviewed.`

## 4. Two-Commit Publishing Protocol & Pre-Push Verification
- New standalone preprints follow the two-commit archive protocol:
  1. **Commit 1**: Publish `<slug>/main.tex`, `<slug>/paper.pdf`, `papers/<slug>.pdf`, deterministic `<slug>/checks.zip`, `citation.bib`, `record.json`, `index.html`, `README.md`, `SHA256SUMS`, and update all site catalogues and `tests/queries.tsv`.
  2. **Commit 2**: Lock Commit 1's actual SHA into `<slug>/display-history.json`, deterministic `evidence/<slug>.zip`, `evidence/manifest.json`, `evidence/bundles.sha256`, `evidence/index.html`, `timeline.json`, `timeline/index.html`, `public-versions.json`, and refreshed `<slug>/SHA256SUMS`.
- **Mandatory checks before every `git push origin main`**:
  1. `python3 scripts/curate.py --check` (preserves `lean_url` & `verification_url` on featured entries).
  2. `node scripts/build-search.mjs --check`.
  3. `node tests/search.mjs` (100% pass across all live papers in `index.html` and `questions/index.html`).
  4. `python3 scripts/verify_catalogue_bridge.py` (verifies 100% parity between score-free `catalogue-bridge.json`, `research.json`, `arxiv.json`, and `lean-audits.json`).
  5. `python3 scripts/check_showcase_hygiene.py` (verifies zero V2 score leaks, zero clickable private-repo links, valid root JSON, and every `<slug>/SHA256SUMS` file on disk).
  6. `python3 scripts/ai_showcase_query.py` provides zero-dependency AI querying over `catalogue-bridge.json`, `research.json`, and `lean-audits.json` (see [AI_START_HERE.md](AI_START_HERE.md)).
  7. Never force-push `main`; always verify `git ls-remote origin refs/heads/main` matches local `HEAD`.

## 5. Three-Tier Homepage Organization & Editorial Entry Policy
- The public homepage (`index.html`) organizes all live non-arXiv preprints into three score-free editorial tiers (keeping every `<section class="row">` unhidden so search and `tests/search.mjs` traverse the full archive): **Selected flagship preprints** (matching `scripts/curate.py` / `featured/`), **Preprints & technical archive**, and **Superseded preprints** (external supersession or consolidation into an expanded edition, preserved with `#superseded-notice` banners for chronology and permanent URLs).
- **No internal scoring labels**: Never display internal review scores, tiers, or rankings in public HTML, Markdown, JSON, or search files.
- New standalone additions should clear internal pre-display review and carry honest Lean 4 / `checks.zip` boundaries before promotion to `Selected flagship preprints`.

## 6. External-Citation & Permanent-URL Preservation Lock
- **Never delete externally cited slugs or PDFs**: Every slug listed in `citations.json["protected_live_slugs"]` (and every companion PDF in `papers/` referenced by external repositories or open-problem platforms) MUST remain live and unchanged.
- **Strict non-arXiv public archive**: Do NOT host redirect stubs or `withdrawn_to_arxiv` entries in public JSON (`catalogue-bridge.json`, `arxiv.json`, `lean-audits.json`, `citations.json`); keep arXiv-withdrawal audit logs exclusively in the private companion research repo. Historical Git commit permalinks (e.g. `blob/<sha>/papers/...`) remain immutable for external readers.
- **Sitemap regression guard**: Run `python3 scripts/build_sitemaps.py --check` (also enforced inside `scripts/check_showcase_hygiene.py`) before every push so `sitemap.xml` and `papers.xml` never collapse after withdrawals or rebuilds.
