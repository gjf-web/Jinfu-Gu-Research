#!/usr/bin/env python3
"""Fast (<1s) public-showcase hygiene checks for CI and pre-push verification.

Verifies:
1. catalogue-bridge.json is score-free (zero v2_score / v2_grade fields).
2. Zero V2 score leaks across public *.html, *.md, *.json (excluding AGENTS.md & AI_START_HERE.md).
3. Zero clickable https:// links pointing to private open-problems-and-solutions across public text files.
4. All root JSON files parse cleanly.
5. Every <slug>/SHA256SUMS entry exists and matches SHA-256 on disk.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PRIV_URL_RE = re.compile(r"https://(?:github\.com|gjf-web\.github\.io)/[^\"'\s<>)]*open-problems-and-solutions")
V2_LEAK_RE = re.compile(r"\b(?:v2_score|v2_grade)\b|学术价值\s*V2|\bV2\s*评分")
SKIP_DOC_LEAK = {"AGENTS.md", "AI_START_HERE.md"}


def check_root_json() -> int:
    count = 0
    for p in sorted(ROOT.glob("*.json")):
        json.loads(p.read_text(encoding="utf-8"))
        count += 1
    return count


def check_bridge_score_free() -> int:
    data = json.loads((ROOT / "catalogue-bridge.json").read_text(encoding="utf-8"))
    if data.get("projection") != "public_score_free":
        raise SystemExit("catalogue-bridge.json missing projection='public_score_free'")
    for r in data["records"]:
        if "v2_score" in r or "v2_grade" in r:
            raise SystemExit(f"Score leak in catalogue-bridge.json: {r.get('showcase_slug')}")
    return len(data["records"])


def check_public_leaks_and_links() -> tuple[int, int]:
    files_scanned = 0
    for ext in ("*.html", "*.md", "*.json", "*.txt"):
        for p in ROOT.rglob(ext):
            rel = p.relative_to(ROOT).as_posix()
            if rel.startswith((".git/", ".local/", "node_modules/")):
                continue
            if rel in SKIP_DOC_LEAK:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            files_scanned += 1
            if PRIV_URL_RE.search(txt):
                raise SystemExit(f"Clickable private-repo link found in public file: {rel}")
            if V2_LEAK_RE.search(txt):
                raise SystemExit(f"Internal V2 score leak found in public file: {rel}")
    # Also scan root search-index.js if present
    si = ROOT / "search-index.js"
    if si.exists():
        txt = si.read_text(encoding="utf-8", errors="ignore")
        files_scanned += 1
        if PRIV_URL_RE.search(txt):
            raise SystemExit("Clickable private-repo link found in search-index.js")
        if V2_LEAK_RE.search(txt):
            raise SystemExit("Internal V2 score leak found in search-index.js")
    return files_scanned, 0


def check_slug_sha256sums() -> tuple[int, int]:
    manifests = 0
    entries = 0
    for sf in sorted(ROOT.glob("*/SHA256SUMS")):
        manifests += 1
        for line in sf.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            expected, rel = line.split("  ", 1)
            # Bare names refer to this paper, even if the homepage has the same filename.
            fp = (sf.parent if "/" not in rel else ROOT) / rel
            if not fp.is_file():
                fp = sf.parent / rel
            if not fp.is_file():
                raise SystemExit(f"Missing file listed in {sf.relative_to(ROOT)}: {rel}")
            actual = hashlib.sha256(fp.read_bytes()).hexdigest()
            if actual != expected:
                raise SystemExit(f"SHA256 mismatch in {sf.relative_to(ROOT)}: {rel}")
            entries += 1
    return manifests, entries


def check_sitemaps_and_citations() -> tuple[int, int]:
    base = "https://gjf-web.github.io/Jinfu-Gu-Research/"
    rj = json.loads((ROOT / "research.json").read_text(encoding="utf-8"))["records"]
    live_slugs = {r["slug"] for r in rj}
    live_urls = {base + s + "/" for s in live_slugs}

    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    papers_locs = {
        el.text.strip()
        for el in ET.parse(ROOT / "papers.xml").findall(".//sm:loc", ns)
        if el.text
    }
    if papers_locs != live_urls:
        raise SystemExit(
            f"papers.xml mismatch vs research.json: missing={len(live_urls - papers_locs)} extra={len(papers_locs - live_urls)}"
        )

    site_locs = {
        el.text.strip()
        for el in ET.parse(ROOT / "sitemap.xml").findall(".//sm:loc", ns)
        if el.text
    }
    required_site = {base, base + "citations/", base + "featured/"} | live_urls
    if not required_site.issubset(site_locs):
        raise SystemExit(f"sitemap.xml missing {len(required_site - site_locs)} required URLs")

    cit = json.loads((ROOT / "citations.json").read_text(encoding="utf-8"))
    for slug in cit.get("protected_live_slugs", []):
        if slug not in live_slugs or not (ROOT / slug / "index.html").is_file():
            raise SystemExit(f"Protected externally cited slug missing or not live: {slug}")
    for slug in ("squashed-entanglement", "scrooge-heredity", "three-qubit-entanglement", "weak-coin-flipping", "anderson-interior"):
        if (ROOT / slug).exists():
            raise SystemExit(f"Excluded arXiv paper directory must not exist in public showcase: {slug}")
    cb = json.loads((ROOT / "catalogue-bridge.json").read_text(encoding="utf-8"))
    if any(r.get("status") == "withdrawn_to_arxiv" for r in cb["records"]):
        raise SystemExit("Public catalogue-bridge.json must not contain withdrawn_to_arxiv records")
    return len(papers_locs), len(site_locs)


def main() -> None:
    n_json = check_root_json()
    n_bridge = check_bridge_score_free()
    n_scan, _ = check_public_leaks_and_links()
    n_man, n_ent = check_slug_sha256sums()
    n_papers_xml, n_site_xml = check_sitemaps_and_citations()
    print(
        f"OK: showcase hygiene passed ({n_json} root JSON, {n_bridge} score-free bridge records, "
        f"{n_scan} public files scanned with 0 leaks/0 private URLs, {n_man} SHA256SUMS / {n_ent} files verified, "
        f"papers.xml={n_papers_xml}, sitemap.xml={n_site_xml})."
    )


if __name__ == "__main__":
    main()
