#!/usr/bin/env python3
"""Query Automotive SPICE PRM/PAM v4.1 and BGB 2.1 Guidelines Markdown docs."""

from __future__ import annotations

import argparse
import io
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


PROCESS_CATALOG = [
    ("Primary - Acquisition", [("ACQ.4", "Supplier Monitoring")]),
    ("Primary - Supply", [("SPL.2", "Product Release")]),
    (
        "Primary - System Engineering",
        [
            ("SYS.1", "Requirements Elicitation"),
            ("SYS.2", "System Requirements Analysis"),
            ("SYS.3", "System Architectural Design"),
            ("SYS.4", "System Integration and Integration Verification"),
            ("SYS.5", "System Verification"),
        ],
    ),
    ("Primary - Validation", [("VAL.1", "Validation")]),
    (
        "Primary - Software Engineering",
        [
            ("SWE.1", "Software Requirements Analysis"),
            ("SWE.2", "Software Architectural Design"),
            ("SWE.3", "Software Detailed Design and Unit Construction"),
            ("SWE.4", "Software Unit Verification"),
            ("SWE.5", "Software Component Verification and Integration Verification"),
            ("SWE.6", "Software Verification"),
        ],
    ),
    (
        "Primary - Machine Learning Engineering",
        [
            ("MLE.1", "Machine Learning Requirements Analysis"),
            ("MLE.2", "Machine Learning Architecture"),
            ("MLE.3", "Machine Learning Training"),
            ("MLE.4", "Machine Learning Model Testing"),
        ],
    ),
    (
        "Primary - Hardware Engineering",
        [
            ("HWE.1", "Hardware Requirements Analysis"),
            ("HWE.2", "Hardware Design"),
            ("HWE.3", "Verification against Hardware Design"),
            ("HWE.4", "Verification against Hardware Requirements"),
        ],
    ),
    (
        "Supporting",
        [
            ("SUP.1", "Quality Assurance"),
            ("SUP.8", "Configuration Management"),
            ("SUP.9", "Problem Resolution Management"),
            ("SUP.10", "Change Request Management"),
            ("SUP.11", "Machine Learning Data Management"),
        ],
    ),
    (
        "Organizational - Management",
        [
            ("MAN.3", "Project Management"),
            ("MAN.5", "Risk Management"),
            ("MAN.6", "Measurement"),
        ],
    ),
    ("Organizational - Process Improvement", [("PIM.3", "Process Improvement")]),
    ("Organizational - Reuse", [("REU.2", "Reuse of Products")]),
]

PAM_PROC_RE = re.compile(r"^#{2,3}\s+\*\*4\.\d+\.\d+\.\s+([A-Z]{3}\.\d+)\s+(.+?)\*\*\s*$")
BGB_PROC_RE = re.compile(
    r"^(?:#+\s*|-\s+)?\*\*3\.\d+\s+([A-Z]{3}\.\d+)\s+(.+?)\*\*\s*$"
)
PAM_PA_RE = re.compile(r"^#{2,3}\s+\*\*5\.\d+\.\d+\.\s+(PA\s+[1-5]\.[12])\s+(.+?)\*\*\s*$")
BGB_PA_RE = re.compile(r"^#+\s*\*\*[45]\.[12]\s+(PA\s+[23]\.[12])\s+(.+?)\*\*\s*$")
RULE_RE = re.compile(r"\[\s*([A-Z0-9.]+\.RL\.\d+)\s*\]")
IIC_ROW_RE = re.compile(r"^\|\*\*(\d{2}-\d{2})\*\*\|([^|]*)\|(.*)$")


def find_repo_root(explicit_root: str | None) -> Path:
    if explicit_root:
        root = Path(explicit_root).resolve()
        if (root / "automotive-spice-prm-pam-v41").is_dir():
            return root
        raise FileNotFoundError(f"Repository root does not contain ASPICE folders: {root}")

    for candidate in [Path.cwd(), *Path(__file__).resolve().parents]:
        if (
            (candidate / "automotive-spice-prm-pam-v41" / "docs").is_dir()
            and (candidate / "automotive-spice-guidelines" / "docs").is_dir()
        ):
            return candidate
    raise FileNotFoundError("Could not locate ASPICE repository root. Pass --root <path>.")


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def extract_sections(lines: list[str], header_re: re.Pattern[str]) -> dict[str, tuple[int, int, str]]:
    matches: list[tuple[str, int, str]] = []
    for idx, line in enumerate(lines):
        m = header_re.match(line.strip())
        if m:
            key = re.sub(r"\s+", " ", m.group(1).upper())
            matches.append((key, idx, line.strip()))
    sections: dict[str, tuple[int, int, str]] = {}
    for pos, (key, start, title) in enumerate(matches):
        end = matches[pos + 1][1] if pos + 1 < len(matches) else len(lines)
        sections[key] = (start, end, title)
    return sections


def clean_markdown_block(lines: list[str], max_lines: int | None = None) -> str:
    out: list[str] = []
    blank_run = 0
    for line in lines:
        stripped = line.rstrip()
        if not stripped:
            blank_run += 1
            if blank_run <= 1:
                out.append("")
        else:
            blank_run = 0
            out.append(stripped)
    while out and not out[-1]:
        out.pop()
    if max_lines is not None and len(out) > max_lines:
        omitted = len(out) - max_lines
        out = out[:max_lines] + [f"... ({omitted} more lines omitted; increase --max-lines or view source file)"]
    return "\n".join(out)


def extract_rules_from_lines(lines: list[str], rel_path: str, base_line: int = 1) -> list[dict[str, str | int]]:
    rules: list[dict[str, str | int]] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = RULE_RE.search(line)
        if m:
            rule_id = m.group(1)
            block = [line.strip()]
            j = i + 1
            while j < len(lines):
                nxt = lines[j].strip()
                if not nxt or nxt.startswith("#") or RULE_RE.search(nxt) or nxt.startswith("!["):
                    break
                if nxt.startswith("- **[") or nxt.startswith("**["):
                    break
                block.append(nxt)
                j += 1
            rules.append(
                {
                    "id": rule_id,
                    "file": rel_path,
                    "line": base_line + i,
                    "text": " ".join(block),
                }
            )
            i = j
        else:
            i += 1
    return rules


def cmd_list_processes(_: argparse.Namespace, __: Path) -> int:
    for group, items in PROCESS_CATALOG:
        print(f"## {group}")
        for proc_id, name in items:
            print(f"  - {proc_id}: {name}")
    return 0


def cmd_process(args: argparse.Namespace, root: Path) -> int:
    proc_id = args.process_id.strip().upper()
    pam_file = root / "automotive-spice-prm-pam-v41" / "docs" / "04-process-reference-model.md"
    bgb_file = root / "automotive-spice-guidelines" / "docs" / "03-process-performance.md"

    found = False
    if args.source in ("pam", "both"):
        pam_lines = read_lines(pam_file)
        pam_secs = extract_sections(pam_lines, PAM_PROC_RE)
        if proc_id in pam_secs:
            found = True
            start, end, _ = pam_secs[proc_id]
            print(f"=== PAM v4.1: {proc_id} ({pam_file.relative_to(root).as_posix()}:{start + 1}-{end}) ===")
            if not args.rules_only:
                print(clean_markdown_block(pam_lines[start:end], args.max_lines))
                print()

    if args.source in ("guidelines", "both"):
        bgb_lines = read_lines(bgb_file)
        bgb_secs = extract_sections(bgb_lines, BGB_PROC_RE)
        if proc_id in bgb_secs:
            found = True
            start, end, _ = bgb_secs[proc_id]
            rel = bgb_file.relative_to(root).as_posix()
            if args.rules_only:
                rules = extract_rules_from_lines(bgb_lines[start:end], rel, start + 1)
                print(f"=== BGB 2.1 Rating Rules for {proc_id} ({len(rules)} rules) ===")
                if not rules:
                    print("(No explicit [*.RL.*] rules in this section.)")
                for r in rules:
                    print(f"- ({r['file']}:{r['line']}) {r['text']}")
            else:
                print(f"=== BGB 2.1 Guidelines: {proc_id} ({rel}:{start + 1}-{end}) ===")
                print(clean_markdown_block(bgb_lines[start:end], args.max_lines))
            print()

    if not found:
        print(f"Process '{proc_id}' not found. Run 'list-processes' to see valid IDs.", file=sys.stderr)
        return 1
    return 0


def cmd_pa(args: argparse.Namespace, root: Path) -> int:
    raw = re.sub(r"\s+", " ", args.pa_id.strip().upper())
    if re.match(r"^[1-5]\.[12]$", raw):
        raw = f"PA {raw}"

    pam_file = root / "automotive-spice-prm-pam-v41" / "docs" / "05-process-capability-levels.md"
    pam_lines = read_lines(pam_file)
    pam_secs = extract_sections(pam_lines, PAM_PA_RE)

    found = False
    if raw.startswith("GP "):
        # Locate specific GP section inside 05-process-capability-levels.md and matching guideline file
        gp_pat = re.compile(rf"\*\*{re.escape(raw)}\b")
        for idx, line in enumerate(pam_lines):
            if gp_pat.search(line):
                found = True
                end = min(len(pam_lines), idx + 35)
                for j in range(idx + 1, len(pam_lines)):
                    if re.match(r"^#{2,3}\s+\*\*GP\s+\d", pam_lines[j].strip()) or PAM_PA_RE.match(pam_lines[j].strip()):
                        end = j
                        break
                print(f"=== PAM v4.1: {raw} ({pam_file.relative_to(root).as_posix()}:{idx + 1}-{end}) ===")
                print(clean_markdown_block(pam_lines[idx:end], args.max_lines))
                print()
                break
        bgb_docs = sorted((root / "automotive-spice-guidelines" / "docs").glob("0[4-7]-capability-level-*.md"))
        for doc in bgb_docs:
            doc_lines = read_lines(doc)
            rel = doc.relative_to(root).as_posix()
            hits = [i for i, l in enumerate(doc_lines) if raw in l.upper()]
            if hits:
                found = True
                print(f"=== BGB 2.1 mentions of {raw} in {rel} ===")
                for i in hits[:12]:
                    lo = max(0, i - 1)
                    hi = min(len(doc_lines), i + 4)
                    print(f"--- line {i + 1} ---")
                    print(clean_markdown_block(doc_lines[lo:hi]))
                print()
        if not found:
            print(f"Generic Practice '{raw}' not found.", file=sys.stderr)
            return 1
        return 0

    if args.source in ("pam", "both") and raw in pam_secs:
        found = True
        start, end, _ = pam_secs[raw]
        print(f"=== PAM v4.1: {raw} ({pam_file.relative_to(root).as_posix()}:{start + 1}-{end}) ===")
        print(clean_markdown_block(pam_lines[start:end], args.max_lines))
        print()

    if args.source in ("guidelines", "both"):
        level = raw.split()[1].split(".")[0] if " " in raw else ""
        level_map = {
            "2": root / "automotive-spice-guidelines" / "docs" / "04-capability-level-2.md",
            "3": root / "automotive-spice-guidelines" / "docs" / "05-capability-level-3.md",
            "4": root / "automotive-spice-guidelines" / "docs" / "06-capability-level-4.md",
            "5": root / "automotive-spice-guidelines" / "docs" / "07-capability-level-5.md",
        }
        doc = level_map.get(level)
        if doc and doc.exists():
            doc_lines = read_lines(doc)
            rel = doc.relative_to(root).as_posix()
            secs = extract_sections(doc_lines, BGB_PA_RE)
            if raw in secs:
                found = True
                start, end, _ = secs[raw]
                print(f"=== BGB 2.1 Guidelines: {raw} ({rel}:{start + 1}-{end}) ===")
                print(clean_markdown_block(doc_lines[start:end], args.max_lines))
            else:
                found = True
                print(f"=== BGB 2.1 Guidelines: {raw} ({rel}) ===")
                print(clean_markdown_block(doc_lines, args.max_lines))

    if not found:
        print(f"Process Attribute '{raw}' not found (use PA 1.1..PA 5.2 or GP x.y.z).", file=sys.stderr)
        return 1
    return 0


def cmd_rule(args: argparse.Namespace, root: Path) -> int:
    query = args.query.strip()
    norm_q = re.sub(r"[^A-Z0-9]", "", query.upper())
    docs_dir = root / "automotive-spice-guidelines" / "docs"
    all_rules: list[dict[str, str | int]] = []
    for md in sorted(docs_dir.glob("*.md")):
        lines = read_lines(md)
        rel = md.relative_to(root).as_posix()
        all_rules.extend(extract_rules_from_lines(lines, rel, 1))

    matched = []
    q_lower = query.lower()
    for r in all_rules:
        rid_norm = re.sub(r"[^A-Z0-9]", "", str(r["id"]).upper())
        if q_lower in str(r["id"]).lower() or q_lower in str(r["text"]).lower() or (norm_q and norm_q in rid_norm):
            matched.append(r)

    if not matched:
        print(f"No rating rules matched '{query}'.")
        return 1

    print(f"Matched {len(matched)} rating rule(s) for '{query}':")
    for r in matched[: args.limit]:
        print(f"- [{r['id']}] ({r['file']}:{r['line']})")
        print(f"  {r['text']}")
    if len(matched) > args.limit:
        print(f"... ({len(matched) - args.limit} more; pass --limit {len(matched)} to view all)")
    return 0


def cmd_iic(args: argparse.Namespace, root: Path) -> int:
    iic_file = root / "automotive-spice-prm-pam-v41" / "docs" / "annex-b-information-item-characteristics.md"
    lines = read_lines(iic_file)
    entries: list[dict[str, str | int]] = []
    current: dict[str, str | int] | None = None

    for idx, line in enumerate(lines):
        s = line.strip()
        m = IIC_ROW_RE.match(s)
        if m:
            if current:
                entries.append(current)
            current = {
                "id": m.group(1),
                "name": m.group(2).strip(),
                "line": idx + 1,
                "body": [m.group(3).strip().rstrip("|")],
            }
        elif current is not None:
            if s.startswith("|**ID**|") or s.startswith("## ") or s.startswith("> ©"):
                entries.append(current)
                current = None
            elif s.startswith("|"):
                parts = [p.strip() for p in s.strip("|").split("|")]
                text = " ".join(p for p in parts if p)
                if text:
                    current["body"].append(text)
    if current:
        entries.append(current)

    q = args.query.strip().lower()
    hits = [
        e
        for e in entries
        if q in str(e["id"]).lower() or q in str(e["name"]).lower() or any(q in b.lower() for b in e["body"])
    ]
    if not hits:
        print(f"No Annex B Information Item matched '{args.query}'.")
        return 1

    rel = iic_file.relative_to(root).as_posix()
    print(f"Matched {len(hits)} Information Item(s) in {rel}:")
    for e in hits[: args.limit]:
        print(f"\n### {e['id']} — {e['name']} ({rel}:{e['line']})")
        for b in e["body"]:
            print(f"  {b}")
    return 0


def cmd_concept(args: argparse.Namespace, root: Path) -> int:
    targets = [
        root / "automotive-spice-guidelines" / "docs" / "01-application.md",
        root / "automotive-spice-guidelines" / "docs" / "02-key-concepts.md",
        root / "automotive-spice-guidelines" / "docs" / "08-assessment-process.md",
        root / "automotive-spice-guidelines" / "docs" / "09-improvement-process.md",
        root / "automotive-spice-guidelines" / "docs" / "10-assessment-recommendations.md",
        root / "automotive-spice-guidelines" / "docs" / "11-assessor-qualification.md",
        root / "automotive-spice-prm-pam-v41" / "docs" / "01-introduction.md",
        root / "automotive-spice-prm-pam-v41" / "docs" / "02-statement-of-compliance.md",
        root / "automotive-spice-prm-pam-v41" / "docs" / "03-process-capability-determination.md",
        root / "automotive-spice-prm-pam-v41" / "docs" / "annex-c-key-concepts.md",
    ]
    q = args.query.strip().lower()
    total_hits = 0
    for path in targets:
        if not path.exists():
            continue
        lines = read_lines(path)
        rel = path.relative_to(root).as_posix()
        heading_hits: list[int] = []
        body_hits: list[int] = []
        for idx, line in enumerate(lines):
            if q in line.lower():
                if line.lstrip().startswith("#"):
                    heading_hits.append(idx)
                else:
                    body_hits.append(idx)
        chosen = heading_hits[:3] if heading_hits else body_hits[:3]
        if chosen:
            print(f"=== {rel} ===")
            for idx in chosen:
                total_hits += 1
                lo = max(0, idx - 1)
                hi = min(len(lines), idx + 8)
                print(f"--- lines {lo + 1}-{hi} ---")
                print(clean_markdown_block(lines[lo:hi]))
            print()
    if total_hits == 0:
        print(f"No matches for '{args.query}' in methodology/key-concept docs.")
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Query local ASPICE PRM/PAM v4.1 and BGB 2.1 docs.")
    parser.add_argument("--root", help="Repository root path (auto-detected by default).")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list-processes", help="List all 32 ASPICE PRM/PAM v4.1 processes.")

    p_proc = sub.add_parser("process", help="Inspect a process (e.g., SWE.3, SYS.2, MAN.3).")
    p_proc.add_argument("process_id", help="Process ID such as SWE.3 or SYS.2.")
    p_proc.add_argument("--source", choices=("pam", "guidelines", "both"), default="both")
    p_proc.add_argument("--rules-only", action="store_true", help="Only print BGB 2.1 [*.RL.*] rating rules.")
    p_proc.add_argument("--max-lines", type=int, default=220, help="Max output lines per section (default: 220).")

    p_pa = sub.add_parser("pa", help="Inspect a Process Attribute (PA 1.1..PA 5.2) or Generic Practice (GP x.y.z).")
    p_pa.add_argument("pa_id", help="Process attribute or GP ID, e.g., 'PA 2.1', '2.1', or 'GP 2.2.4'.")
    p_pa.add_argument("--source", choices=("pam", "guidelines", "both"), default="both")
    p_pa.add_argument("--max-lines", type=int, default=220)

    p_rule = sub.add_parser("rule", help="Search BGB 2.1 [*.RL.*] rating rules by ID or keyword.")
    p_rule.add_argument("query", help="Rule ID (e.g., SPL.2.RL.3, PA2.2) or keyword (e.g., traceability).")
    p_rule.add_argument("--limit", type=int, default=25)

    p_iic = sub.add_parser("iic", help="Search Annex B Information Item Characteristics.")
    p_iic.add_argument("query", help="IIC ID (e.g., 04-04) or keyword (e.g., Software architecture).")
    p_iic.add_argument("--limit", type=int, default=10)

    p_con = sub.add_parser("concept", help="Search key concepts, assessment process, and rating framework docs.")
    p_con.add_argument("query", help="Topic keyword (e.g., agile, MBD, traceability, sampling, interview).")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    root = find_repo_root(args.root)
    dispatch = {
        "list-processes": cmd_list_processes,
        "process": cmd_process,
        "pa": cmd_pa,
        "rule": cmd_rule,
        "iic": cmd_iic,
        "concept": cmd_concept,
    }
    return dispatch[args.command](args, root)


if __name__ == "__main__":
    raise SystemExit(main())
