#!/usr/bin/env python3
"""Generate and validate sitemap.xml and papers.xml for Jinfu-Gu-Research.

- papers.xml:  ALL live preprint landing pages from research.json with <lastmod>.
- sitemap.xml: Root /, key curated routes, topics/, notes/, ALL live papers (with <lastmod>),
               ALL 8 preserved consolidated predecessor pages, and ALL live/consolidated PDFs
               in papers/*.pdf (excluding withdrawn papers and noindex arXiv redirect stubs).

Usage:
  python3 scripts/build_sitemaps.py          # write sitemap.xml and papers.xml
  python3 scripts/build_sitemaps.py --check  # fail if either file is stale or incomplete
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://gjf-web.github.io/Jinfu-Gu-Research/"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", NS)

ARCHIVED_CONSOLIDATED = (
    "cluster-fidelity-gap",
    "dephased-bell-squashing",
    "hidden-spectrum-stability",
    "cubic-octagon",
    "partial-search",
    "purification-order",
    "qutrit-propagators",
    "rank-five-collisions",
    "repeater-multiplexing",
)

STATIC_ROUTES = (
    "",
    "featured/",
    "citations/",
    "questions/",
    "topics/",
    "origins/",
    "timeline/",
    "evidence/",
    "cite/",
    "zh/",
    "papers/",
    "theorems/",
    "sources/",
    "notes/",
)


def _xml_text(entries: list[tuple[str, str | None]]) -> str:
    root = ET.Element(f"{{{NS}}}urlset")
    seen: set[str] = set()
    for loc, lastmod in entries:
        if loc in seen:
            continue
        seen.add(loc)
        url_el = ET.SubElement(root, f"{{{NS}}}url")
        ET.SubElement(url_el, f"{{{NS}}}loc").text = loc
        if lastmod:
            ET.SubElement(url_el, f"{{{NS}}}lastmod").text = lastmod
    ET.indent(root, space="  ")
    return '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


def _load_dates() -> dict[str, str]:
    dates: dict[str, str] = {}
    pv_path = ROOT / "public-versions.json"
    if pv_path.is_file():
        for item in json.loads(pv_path.read_text(encoding="utf-8")):
            slug = item.get("slug")
            stamp = item.get("latest_display_update") or item.get("first_display") or ""
            if slug and len(stamp) >= 10:
                dates[slug] = stamp[:10]
    return dates


def _pdf_owner(stem: str, valid_slugs: set[str]) -> str | None:
    if stem in valid_slugs:
        return stem
    matches = [s for s in valid_slugs if stem.startswith(s + "-")]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        return max(matches, key=len)
    return None


def build_outputs() -> tuple[str, str, int, int]:
    catalog = json.loads((ROOT / "research.json").read_text(encoding="utf-8"))["records"]
    live_slugs = [r["slug"] for r in catalog]
    live_set = set(live_slugs)
    valid_slugs = live_set | set(ARCHIVED_CONSOLIDATED)
    dates = _load_dates()

    # 1. papers.xml: exact live paper landing pages with <lastmod>
    paper_entries: list[tuple[str, str | None]] = []
    for r in catalog:
        slug = r["slug"]
        dh = r.get("display_history") or {}
        lastmod = dates.get(slug) or (dh.get("latest_display_update") or dh.get("first_display") or "")[:10] or None
        paper_entries.append((BASE + slug + "/", lastmod))
    papers_xml = _xml_text(paper_entries)

    # 2. sitemap.xml: static routes + topics + notes + live papers + consolidated + live PDFs
    site_entries: list[tuple[str, str | None]] = [(BASE + route, None) for route in STATIC_ROUTES]
    for sub in ("topics", "notes"):
        d = ROOT / sub
        if d.is_dir():
            for child in sorted(d.iterdir()):
                if child.is_dir() and (child / "index.html").is_file():
                    site_entries.append((f"{BASE}{sub}/{child.name}/", None))

    site_entries.extend(paper_entries)

    for slug in ARCHIVED_CONSOLIDATED:
        if (ROOT / slug / "index.html").is_file():
            site_entries.append((f"{BASE}{slug}/", dates.get(slug)))

    pdfs_dir = ROOT / "papers"
    if pdfs_dir.is_dir():
        for pdf in sorted(pdfs_dir.glob("*.pdf")):
            owner = _pdf_owner(pdf.stem, valid_slugs)
            if owner is None:
                continue
            site_entries.append((f"{BASE}papers/{pdf.name}", dates.get(owner)))

    sitemap_xml = _xml_text(site_entries)
    return papers_xml, sitemap_xml, len(paper_entries), len({u for u, _ in site_entries})


def main() -> None:
    check = "--check" in sys.argv
    papers_xml, sitemap_xml, n_papers, n_total = build_outputs()
    outputs = [(ROOT / "papers.xml", papers_xml), (ROOT / "sitemap.xml", sitemap_xml)]
    for path, content in outputs:
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Stale or missing {path.name}; run python3 scripts/build_sitemaps.py")
        else:
            path.write_text(content, encoding="utf-8")
    label = "OK" if check else "WROTE"
    print(f"{label}: papers.xml ({n_papers} live papers) & sitemap.xml ({n_total} URLs).")


if __name__ == "__main__":
    main()
