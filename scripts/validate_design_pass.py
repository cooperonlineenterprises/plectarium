#!/usr/bin/env python3
"""Read-only coverage/link checks for the 2026-09-26 design pass, not product tests."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESIGN = Path("docs/architecture/2026-09-26")
DISPOSITIONS = {
    "Accepted", "Provisional", "Proposed", "Deferred for evidence",
    "External decision required",
}


def strict_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def register_view(register, roots):
    """One generated navigation view of the canonical JSON register."""
    def link(ref, label):
        target = roots[ref["repository"]] / ref["path"]
        relative = Path(os.path.relpath(target, ROOT / DESIGN)).as_posix()
        if ref.get("anchor"):
            relative += "#" + ref["anchor"]
        return f"[{label}]({relative})"

    lines = [
        "# Question-to-decision register", "",
        "Generated navigation for the single canonical [JSON register](question-register.json)",
        "by `scripts/validate_design_pass.py --render-register-view`. Substantive",
        "decisions remain in their owning repositories. Every row also records an",
        "owner, exact next action, resolution criterion and reconsideration trigger in JSON.", "",
        "**Disposition scope:** Accepted means locally adopted/reaffirmed design;",
        "Provisional means adopted within explicit limits; Proposed selects a preferred",
        "option awaiting a specified adoption step; Deferred for evidence retains an",
        "explicit interim rule/investigation; External decision required names the",
        "missing owner information/authority. None of these implies implementation",
        "qualification, contract stabilization, public naming rights or release support.", "",
        "| Question / original source | Selected answer | Disposition | Owning decision / analysis | Follow-up |",
        "|---|---|---|---|---|",
    ]
    for row in register["questions"]:
        qid = row["id"]
        label = row["decision"]["repository"] + " " + Path(row["decision"]["path"]).name[:8]
        review_links = ""
        if row.get("verification"):
            review_links += " · " + link(row["verification"], "independent audit")
        if row.get("corrections"):
            review_links += " · " + ", ".join(link(ref, ref["anchor"]) for ref in row["corrections"])
        lines.append(
            f'| <a id="{qid}"></a>{link(row["source"], qid)} | '
            f'{row["answer"]} | **{row["disposition"]}** | '
            f'{link(row["decision"], label)} · {link(row["analysis"], "options/evidence")}{review_links} | '
            f'{link(row["backlog"], row["backlog"]["anchor"])} |'
        )
    counts = Counter(row["disposition"] for row in register["questions"])
    lines += ["", "Thirty questions: " + "; ".join(f"{counts[k]} {k}" for k in sorted(counts)) + ".", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family-root", type=Path, required=True)
    parser.add_argument("--render-register-view", action="store_true",
                        help="Explicitly write the Markdown navigation projection, then check.")
    parser.add_argument("--verification", action="store_true",
                        help="Also check independent-review coverage, findings and preserved inputs.")
    args = parser.parse_args()
    roots = {"plectarium": ROOT, "plectarium-family": args.family_root.resolve()}
    errors = []
    register = json.loads((ROOT / DESIGN / "question-register.json").read_text(),
                          object_pairs_hook=strict_pairs)
    rendered = register_view(register, roots)
    view_path = ROOT / DESIGN / "question-register.md"
    if args.render_register_view:
        view_path.write_text(rendered)
    if not view_path.is_file() or view_path.read_text() != rendered:
        errors.append("navigation view missing/stale; use --render-register-view")
    source_paths = {
        "plectarium-family": "standalone-capability-family-packet-v1/OPEN-QUESTIONS.md",
        "plectarium": "plectarium-product-build-packet-v1/OPEN-QUESTIONS.md",
    }
    expected = {f"A{i:02}" for i in range(1, 11)}
    for owner, rel in source_paths.items():
        ids = re.findall(r"^## ((?:FQ|OQ)-\d{3})\b", (roots[owner] / rel).read_text(), re.M)
        if len(ids) != len(set(ids)):
            errors.append(f"duplicate source question in {owner}")
        expected.update(ids)
    rows = register["questions"]
    actual = [row["id"] for row in rows]
    if len(actual) != len(set(actual)):
        errors.append("duplicate register question")
    if set(actual) != expected:
        errors.append(f"coverage mismatch missing={sorted(expected-set(actual))} extra={sorted(set(actual)-expected)}")

    def check_reference(ref, label):
        owner = ref.get("repository")
        rel = Path(ref.get("path", ""))
        if owner not in roots or rel.is_absolute() or ".." in rel.parts:
            errors.append(f"{label}: unconfined/unknown reference")
            return
        path = roots[owner] / rel
        if not path.is_file() or path.is_symlink():
            errors.append(f"{label}: missing/unsafe reference {owner}/{rel}")
            return
        anchor = ref.get("anchor")
        if anchor and f'id="{anchor}"' not in path.read_text():
            errors.append(f"{label}: missing explicit anchor {anchor}")

    required_text = ("answer", "owner", "next_action", "resolution_criterion", "reconsideration")
    for row in rows:
        qid = row["id"]
        if row.get("disposition") not in DISPOSITIONS:
            errors.append(f"{qid}: unknown disposition")
        for field in required_text:
            if not isinstance(row.get(field), str) or not row[field].strip():
                errors.append(f"{qid}: missing {field}")
        for field in ("source", "decision", "analysis", "backlog"):
            if not row.get(field):
                errors.append(f"{qid}: missing {field} reference")
            else:
                check_reference(row[field], f"{qid}/{field}")
        if row.get("verification"):
            check_reference(row["verification"], f"{qid}/verification")
        for ref in row.get("corrections", []):
            check_reference(ref, f"{qid}/correction")
        if qid.startswith("FQ-") and row.get("decision", {}).get("repository") != "plectarium-family":
            errors.append(f"{qid}: family decision owned outside family")
        if not qid.startswith("FQ-") and row.get("decision", {}).get("repository") != "plectarium":
            errors.append(f"{qid}: suite decision owned outside suite")
        if register.get("adoption_state") == "locally_adopted_design" and row.get("disposition") in {"Accepted", "Provisional"}:
            ref = row["decision"]
            path = roots[ref["repository"]] / ref["path"]
            if path.is_file():
                header = json.loads(path.read_text().split("---", 2)[1], object_pairs_hook=strict_pairs)
                if header.get("status") != "accepted":
                    errors.append(f"{qid}: adopted disposition lacks accepted owning decision")
    for owner in roots:
        for rel in (DESIGN / "backlog.md", DESIGN / "README.md"):
            if not (roots[owner] / rel).is_file():
                errors.append(f"missing handoff {owner}/{rel}")
    if args.verification:
        review_root = ROOT / DESIGN / "verification"
        findings = json.loads((review_root / "findings-register.json").read_text(),
                              object_pairs_hook=strict_pairs)
        items = findings["findings"]
        ids = [item["id"] for item in items]
        if set(ids) != {f"VNV-{i:02}" for i in range(1, 8)} or len(ids) != 7:
            errors.append("verification: seven unique reported findings must be dispositioned")
        if {item["id"] for item in findings["failure_coverage"]} != {f"FC-{i:02}" for i in range(1, 12)}:
            errors.append("verification: requested eleven failure cases are not covered")
        if len(findings["review_areas"]) != 7 or len(set(findings["review_areas"])) != 7:
            errors.append("verification: seven review areas are not covered")
        if findings["original_questions_audited"] != len(expected) or findings["original_decisions_audited"] != 6:
            errors.append("verification: question/decision audit scope mismatch")
        for item in items:
            for field in ("evidence", "original_location", "smallest_correction", "owner",
                          "design_closure_criterion", "remaining_work"):
                if not isinstance(item.get(field), str) or not item[field].strip():
                    errors.append(f'{item["id"]}: missing {field}')
            if item.get("design_disposition") != "corrected_and_independently_reviewed":
                errors.append(f'{item["id"]}: design correction not closed')
            if item.get("runtime_qualification") != "not_established":
                errors.append(f'{item["id"]}: review must not promote runtime qualification')
            for field in ("review", "correction", "followup", "adoption"):
                check_reference(item[field], f'{item["id"]}/{field}')
            adopted = item["adoption"]
            adopted_path = roots[adopted["repository"]] / adopted["path"]
            if adopted_path.is_file():
                adopted_header = json.loads(adopted_path.read_text().split("---", 2)[1], object_pairs_hook=strict_pairs)
                if adopted_header.get("status") != "accepted":
                    errors.append(f'{item["id"]}: closed correction lacks accepted owning adoption')
            if not set(item["questions"]).issubset(expected):
                errors.append(f'{item["id"]}: unknown question')
        for case in findings["failure_coverage"]:
            if not set(case["related_findings"]).issubset(ids) or not case.get("evidence_limit"):
                errors.append(f'{case["id"]}: missing finding/evidence boundary')
        history = json.loads((review_root / "history/manifest.json").read_text(), object_pairs_hook=strict_pairs)
        for entry in history["snapshots"]:
            path = review_root / entry["snapshot"]
            if path.is_symlink() or not path.resolve().is_relative_to((review_root / "history").resolve()):
                errors.append("verification: unsafe historical snapshot path")
            elif not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
                errors.append(f'verification: changed preserved input {entry["original_path"]}')
    if errors:
        for error in errors:
            print("[FAIL]", error)
        return 1
    print(f"[PASS] {len(rows)} unique scoped questions; decision/analysis/backlog owners, anchors and resolution fields resolve")
    print(json.dumps(dict(sorted(Counter(row["disposition"] for row in rows).items())), sort_keys=True))
    if args.verification:
        print("[PASS] 7 findings dispositioned; 11 failure cases and all review areas covered; preserved input hashes match")
    print("[LIMIT] Structural coverage only; option quality, approval, implementation and qualification require separate evidence/review")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
