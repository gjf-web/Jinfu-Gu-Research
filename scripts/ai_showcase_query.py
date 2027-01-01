#!/usr/bin/env python3
"""Zero-dependency, context-budget-safe AI query CLI over Jinfu-Gu-Research.

Examples:
  python3 scripts/ai_showcase_query.py --lean-grade end_to_end_closed
  python3 scripts/ai_showcase_query.py --research-id UP26-001 --json
  python3 scripts/ai_showcase_query.py --status consolidated_predecessor
  python3 scripts/ai_showcase_query.py --keyword "squashed" --limit 10
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    bridge = json.loads((ROOT / "catalogue-bridge.json").read_text(encoding="utf-8"))
    rj = {r["slug"]: r for r in json.loads((ROOT / "research.json").read_text(encoding="utf-8"))["records"]}
    la_raw = json.loads((ROOT / "lean-audits.json").read_text(encoding="utf-8"))
    la = {r["slug"]: r for r in la_raw.get("records", []) if r.get("slug")}
    return bridge, rj, la


def merge_record(b: dict, rj: dict, la: dict) -> dict:
    slug = b.get("showcase_slug")
    r = rj.get(slug, {}) if slug else {}
    lrec = la.get(slug, {}) if slug else {}
    out = dict(b)
    if r:
        out["url"] = r.get("url")
        out["question"] = r.get("question")
        out["edition"] = r.get("edition")
        out["upstream_archive_ref"] = r.get("upstream_archive_ref")
    if lrec:
        out["lean_modules"] = lrec.get("modules") or lrec.get("lean_modules")
        out["lean_bundle"] = lrec.get("bundle") or lrec.get("lean_audit_zip")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--slug", help="Exact showcase slug lookup")
    ap.add_argument("--research-id", help="Match permanent research_id (exact or prefix)")
    ap.add_argument("--status", choices=["live", "consolidated_predecessor", "withdrawn_to_arxiv"])
    ap.add_argument("--lean-grade", help="Filter by lean_grade (e.g. end_to_end_closed, analytic_interface, gap_flagged, synced_lean_base)")
    ap.add_argument("--keyword", "-k", help="Case-insensitive substring match over slug/title/research_id/question")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    bridge, rj, la = load_data()
    items = [merge_record(b, rj, la) for b in bridge["records"]]

    if args.slug:
        items = [x for x in items if x.get("showcase_slug") == args.slug]
    if args.research_id:
        want = args.research_id.upper()
        items = [x for x in items if (x.get("research_id") or "").upper().startswith(want)]
    if args.status:
        items = [x for x in items if x.get("status") == args.status]
    if args.lean_grade:
        items = [x for x in items if x.get("lean_grade") == args.lean_grade]
    if args.keyword:
        kw = args.keyword.lower()
        items = [
            x for x in items
            if kw in " ".join(str(x.get(f) or "") for f in ("showcase_slug", "title", "research_id", "question", "field")).lower()
        ]

    shown = items[: max(args.limit, 0)]
    if args.json:
        print(json.dumps({"total_matched": len(items), "shown": len(shown), "items": shown}, ensure_ascii=False, indent=2))
        return

    print(f"Matched {len(items)} / {len(bridge['records'])} bridge records (showing {len(shown)}):")
    for x in shown:
        slug = x.get("showcase_slug") or f"arxiv:{x.get('arxiv_id')}"
        rid = x.get("research_id") or "unmapped"
        print(f"  {slug:40s} | {x['status']:24s} | {rid:26s} | {x['lean_grade']:20s} | {str(x.get('title',''))[:44]}")


if __name__ == "__main__":
    main()
