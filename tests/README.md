# Archive search regression tests

Both the [archive](../index.html) and the [question page](../questions/index.html) load the same local index and ranking code. The active paper sections, PDF and citation links remain in static HTML. Search runs in the browser without a remote search service.

## Reproduce

From a checkout containing the baseline revision, run the following commands at the repository root with Node.js 20 or newer. No npm install or network connection is needed.

```sh
node scripts/build-search.mjs --check
node tests/search.mjs --ref=d2af40fceb7c7bdfbfef680ee94a5987163fee04
node tests/search.mjs --verbose
```

The baseline option reads the old HTML and embedded scripts via Git. Use the same current test labels and catalog for both runs. The comparison below uses the 92-record snapshot in that commit. To reproduce later, check out the revision containing this report. Without a baseline checkout, omit the second command. The runner uses a small DOM adapter for the archive template and executes the actual page scripts. It checks the row order, count, empty state, shareable query, reset, subject filter and static links. It does not measure browser rendering, indexing by crawlers or external AI search.

## Results for 92 preprints

The first two score columns use the previous implementation. Both pages now give the same scores. Each page is measured separately. Repeated questions across metadata fields count as separate checks. These are regression cases used during development, so the percentages do not estimate accuracy on unseen user queries.

| Check | Cases | Questions page before | Home before | Each page after |
| --- | ---: | ---: | ---: | ---: |
| Question from problems.json, Top 1 | 92 | 92 | 89 | 92 |
| Question from research.json, Top 1 | 92 | 92 | 92 | 92 |
| Title, Top 1 | 92 | 92 | 92 | 92 |
| Chinese topic, Top 1 | 92 | 91 | 91 | 92 |
| English paraphrase, Top 1 | 92 | 85 | 84 | 92 |
| Chinese paraphrase, Top 1 | 92 | 70 | 71 | 92 |
| Short English question, Top 1 | 16 | 14 | 12 | 16 |
| Short Chinese question, Top 1 | 16 | 10 | 10 | 16 |
| Abstract fragment, Top 1 | 92 | 85 | 66 | 92 |
| Words from the URL slug, Top 1 | 92 | 86 | 89 | 89 |
| Exact ID result set | 169 | 102 | 96 | 169 |
| Ordering within ID matches, Top 1 | 11 | 10 | 10 | 11 |
| Unknown, conflicting or out-of-catalog IDs, empty set | 41 | 5 | 5 | 41 |
| Unrelated queries, empty set | 5 | 3 | 3 | 5 |
| **Checks meeting the column criterion** | **994** | **837** | **810** | **991** |

The three short labels that still rank their namesake second are “gaussian tomography”, “catalytic cost” and “local product errors”. Each has a competing paper on a closely related topic. The test reports both Top 1 and Top 3 for these labels and requires all 92 in the first three. Other scored groups require all checks to pass. The 184 additional checks pairing every title and catalog question with an impossible identifier, as well as UI and static assertions, are outside the table.

The two original examples, `Q999 quantum` and `9999.99999 quantum`, each returned 88 entries on the question page and 85 on the home page. They now return zero on both. The complete KPZ question and the Chinese question about mixing in the two-dimensional transverse-field Ising model retain a unique match.

## Matching rules and updates

- Look up IDs before text ranking. Multiple IDs must all match the same record. Extra words rank the matching set. For example, `Q50` yields the collection, `Q50 #49` selects one item, and `A55 Q08` identifies the weak coin flipping paper.
- The index keeps problem roles and distinguishes a paper's own arXiv ID from related sources. A version suffix selects the same work. `B20` includes an original question and a special case. `2608.20063` links to two preprints through related literature. A link does not imply a solution to the cited problem.
- The separate arXiv entry `2612.13091` has no local paper slug in arxiv.json. It remains accessible from the home page's arXiv section and is outside the 92 searchable entries.
- Text ranking uses inverse document frequency, term coverage, topic and title weights, ordered phrases in the abstract and a bilingual vocabulary. The hand-written queries in the two TSV files have three columns in order, the target slug, English and Chinese. The fragment check uses the first five qualifying words from each abstract. Short labels are indexed as ordinary words.
- After a catalog update, align the static rows, research.json, questions/problems.json and arxiv.json. Run `node scripts/build-search.mjs`, add paraphrases for any new slugs, then rerun the checks. Commit the generated search-index.js with the metadata change. Keep source identifiers in structured fields. Abstract text and equation labels cannot establish a problem number.

## Discovery links and domain directory

After updating the catalog, subject pages and bilingual query examples, run
`python3 scripts/discovery.py --root ../root-site` with the separate domain repository
checked out there. Omit --root to build only the archive. Repeat with --check
to detect stale outputs. Review and deploy the archive before the domain homepage.
The Chinese directory reuses the Chinese query fixtures as navigation hints. They
are regression examples and cannot independently measure external search visibility.

## Public evidence and reading routes

Run `python3 scripts/timeline.py` with complete public Git history, then
`python3 scripts/curate.py`. Repeat both with `--check` to detect drift.
For new display revisions, look up the public commit in the repository's
GitHub Pages deployments. Store its full SHA, the successful status timestamp
(with UTC offset), job URL and statuses API URL in `deployments.json`.
If only a later build is available, the explicit later_snapshot mapping
requires a descendant commit with an identical paper PDF or unchanged note body excluding display dates. Leave unverified
events unmatched. Do not infer a research date from either timestamp.
Review source roles in research.json before classifying a direct problem entry.
Check author order against the preprint and validate CITATION.cff against
the CFF 1.2.0 schema when changing the catalogue citation.

## Ordinary evidence releases

Run `python3 scripts/evidence.py` after preparing public manuscript pages and
their histories. Repeat with `--check` and run `python3 scripts/timeline.py --check`
with full history after pushing. Keep the original file in papers/ and the
catalogue URL. The local paper.pdf is an identical mirror for citation metadata.
Do not treat a mirror as a manuscript revision. An external arXiv edition
retains its versioned URL. Historical authors and versions can differ.

Verify the per-paper bundles with `(cd evidence && shasum -a 256 -c bundles.sha256)`.
Use an ordinary GitHub release at the verified commit. Attach the manifest,
bundle checksums, consolidated archive and release checksums. Compare uploaded
asset digests to local files before publishing. Issue a new tag for a new
snapshot. Do not backdate the release or publish analytics or private inputs.

Run `python3 scripts/discoverability.py` after updating the timeline, evidence
and curated pages. Run it again with `--check`. This updates only presentation,
HTML digest records and the comparison against the first public evidence release.
Its fixed commit and SHA-256 refer to the original released manifest. Keep the
original release and tag intact. Recheck scope before adding a problem label.
