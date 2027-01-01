#!/usr/bin/env python3
"""Verify internal integrity and cross-catalogue consistency of catalogue-bridge.json."""
from __future__ import annotations

import argparse
import csv
from collections import Counter
import json
import pathlib
import sys

VALID_STATUSES = {"live", "consolidated_predecessor", "withdrawn_to_arxiv"}
VALID_LEAN_GRADES = {
    "end_to_end_closed",
    "analytic_interface",
    "gap_flagged",
    "in_progress",
    "synced_lean_base",
    "synced_lean_upstream",
    "base_only_python_new",
    "python_checks_only",
    "none",
}


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def public_projection(data: dict) -> dict:
    """Return the score-free, non-arXiv public projection used for cross-repo parity checks."""
    recs = [
        {k: v for k, v in r.items() if k not in ("v2_score", "v2_grade")}
        for r in data.get("records", [])
        if r.get("status") != "withdrawn_to_arxiv"
    ]
    live = [r for r in recs if r["status"] == "live"]
    summary = {
        "total_records": len(recs),
        "live": len(live),
        "consolidated_predecessor": sum(1 for r in recs if r["status"] == "consolidated_predecessor"),
        "withdrawn_to_arxiv": 0,
        "mapped_to_research_id": sum(1 for r in recs if r.get("research_id") is not None),
        "live_mapped_to_research_id": sum(1 for r in live if r.get("research_id") is not None),
        "lean_grade_breakdown_live": dict(Counter(r["lean_grade"] for r in live)),
    }
    return {
        "schema_version": data.get("schema_version"),
        "summary": summary,
        "records": recs,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--counterpart', type=pathlib.Path, help='Other repository bridge JSON from a pinned/equally current checkout')
    parser.add_argument('--expected-grades', type=pathlib.Path, help='Private audited slug-to-grade mapping from current pinned evidence')
    args = parser.parse_args()
    root = pathlib.Path(__file__).resolve().parents[1]
    # Detect whether running inside Jinfu-Gu-Research or open-problems-and-solutions
    if (root / "research.json").exists():
        bridge_path = root / "catalogue-bridge.json"
        mode = "showcase"
    else:
        bridge_path = root / "research/academic-value/catalogue-bridge.json"
        mode = "research"

    data = json.loads(bridge_path.read_text())
    require(data.get("schema_version") == "1.0", "Unexpected schema_version")
    recs = data.get("records")
    require(isinstance(recs, list) and len(recs) > 0, "Empty bridge records")

    seen_slugs = set()
    for r in recs:
        require(r.get("status") in VALID_STATUSES, f"Invalid status: {r}")
        require(r.get("lean_grade") in VALID_LEAN_GRADES, f"Invalid lean_grade: {r.get('lean_grade')} for {r.get('showcase_slug')}")
        slug = r.get("showcase_slug")
        if slug is not None:
            require(slug not in seen_slugs, f"Duplicate showcase_slug: {slug}")
            seen_slugs.add(slug)
        if r["status"] == "live":
            require(slug is not None and r.get("arxiv_id") is None, f"Live paper must not carry arxiv_id: {slug}")
        elif r["status"] == "consolidated_predecessor":
            require(slug is not None and r.get("consolidated_into"), f"Consolidated predecessor missing target: {slug}")
        elif r["status"] == "withdrawn_to_arxiv":
            require(bool(r.get("arxiv_id")), f"Withdrawn-to-arXiv entry missing arxiv_id: {slug}")

    # Verify summary counts match actual records
    summary = data["summary"]
    require(summary["total_records"] == len(recs), "summary.total_records mismatch")
    for st in VALID_STATUSES:
        require(summary[st] == sum(1 for r in recs if r["status"] == st), f"summary.{st} mismatch")
    require(summary["mapped_to_research_id"] == sum(1 for r in recs if r["research_id"] is not None), "summary.mapped mismatch")

    live = [r for r in recs if r["status"] == "live"]
    require(summary["live_mapped_to_research_id"] == sum(r["research_id"] is not None for r in live), "summary.live_mapped_to_research_id mismatch")
    require(summary["lean_grade_breakdown_live"] == dict(Counter(r["lean_grade"] for r in live)), "summary.lean_grade_breakdown_live mismatch")
    if args.counterpart is not None:
        other = json.loads(args.counterpart.read_text(encoding="utf-8"))
        require(public_projection(data) == public_projection(other), "Cross-repository bridge public projection differs")
    if args.expected_grades is not None:
        indexed = {r["showcase_slug"]: r["lean_grade"] for r in recs}
        expected = json.loads(args.expected_grades.read_text())
        require(isinstance(expected, dict) and len(expected) > 0, "Empty audited grade mapping")
        for slug, grade in expected.items():
            require(grade in VALID_LEAN_GRADES and indexed.get(slug) == grade, f"Audit grade drift for {slug}: {indexed.get(slug)} vs {grade}")

    if mode == "showcase":
        for r in recs:
            require("v2_score" not in r and "v2_grade" not in r, f"Public showcase bridge must be score-free: {r.get('showcase_slug')}")
            require(r.get("status") != "withdrawn_to_arxiv", f"Public showcase bridge must exclude withdrawn_to_arxiv records: {r.get('showcase_slug')}")
        require(summary["withdrawn_to_arxiv"] == 0, "Public showcase bridge summary.withdrawn_to_arxiv must be 0")
        rj = json.loads((root / "research.json").read_text())["records"]
        live_in_rj = {r["slug"] for r in rj}
        live_in_bridge = {r["showcase_slug"] for r in recs if r["status"] == "live"}
        require(live_in_rj == live_in_bridge, f"Showcase research.json vs bridge live mismatch: {live_in_rj ^ live_in_bridge}")
        arx = json.loads((root / "arxiv.json").read_text())["records"]
        require(len(arx) == 0, "Showcase arxiv.json must have 0 hosted records under no-arXiv-duplication policy")
        for r in recs:
            if r["status"] == "consolidated_predecessor":
                require(r["consolidated_into"] in live_in_rj, f"Consolidated parent not live: {r['consolidated_into']}")
        print(f"OK (showcase, score-free, non-arXiv): {len(recs)} bridge records ({len(live_in_rj)} live, {summary['consolidated_predecessor']} consolidated, 0 withdrawn_to_arxiv)")
    else:
        with (root / "research/academic-value/ranking.csv").open() as f:
            valid_ids = {row["主号"].strip(): float(row["学术价值 V2"]) for row in csv.DictReader(f)}
        for r in recs:
            rid = r["research_id"]
            if rid is not None:
                require(rid in valid_ids, f"Unknown research_id in bridge: {rid} ({r['showcase_slug']})")
                require(abs(valid_ids[rid] - float(r["v2_score"])) < 1e-6, f"V2 score drift for {rid}: bridge={r['v2_score']} vs ranking.csv={valid_ids[rid]}")
        print(f"OK (research): {len(recs)} bridge records, {summary['mapped_to_research_id']} verified against ranking.csv (0 drift)")


if __name__ == "__main__":
    main()
