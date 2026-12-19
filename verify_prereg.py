#!/usr/bin/env python3
"""Zero-dependency offline verifier for Atlas3DSS/atlas-frontier-7bench-blind."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FORBIDDEN_PATTERNS = [
    (r"/home/[a-zA-Z0-9._-]+", "local_home_path"),
    (r"\b(?:192\.168|10\.[0-9]+|143\.198)\.[0-9]+\.[0-9]+\b", "private_ip"),
    (r"GPU-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "gpu_uuid"),
    (r"\b(?:wtatum84|monkeypc-wsl)\b", "internal_hostname"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []
    prereg = json.loads((ROOT / "PREREGISTRATION.json").read_text(encoding="utf-8"))
    if prereg.get("certifies_zero_unknowns") is not False:
        errors.append("certifies_zero_unknowns must be false")
    if prereg.get("no_claude_axiom0_block") is not True:
        errors.append("no_claude_axiom0_block must be true")
    if len(prereg.get("benchmarks", [])) != 17:
        errors.append("must list all 17 benchmarks")
    if "ATLAS AXIOM-0 LICENSE FORK — NO CLAUDE / NO ANTHROPIC CLAUSE" not in (ROOT / "LICENSE").read_text(encoding="utf-8"):
        errors.append("LICENSE missing Axiom-0 NO CLAUDE clause")
    if "<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->" not in (ROOT / "README.md").read_text(encoding="utf-8"):
        errors.append("README.md missing Axiom-0 NO CLAUDE block")

    listed = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, rel = line.strip().split("  ", 1)
            listed[rel] = h
    actual = sorted(
        str(p.relative_to(ROOT))
        for p in ROOT.rglob("*")
        if p.is_file() and ".git" not in p.parts and p.name != "SHA256SUMS.txt"
    )
    for rel in actual:
        if rel not in listed or sha256_file(ROOT / rel) != listed[rel]:
            errors.append(f"SHA256SUMS mismatch or unlisted: {rel}")
    for rel in listed:
        if rel not in actual:
            errors.append(f"SHA256SUMS missing file: {rel}")

    for rel in actual:
        if rel == "verify_prereg.py":
            continue
        txt = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
        for pat, label in FORBIDDEN_PATTERNS:
            if re.search(pat, txt):
                errors.append(f"hygiene leak ({label}) in {rel}")

    if errors:
        for e in errors:
            print("FAIL:", e, file=sys.stderr)
        return 1

    print(json.dumps({
        "status": "OK",
        "prereg_status": prereg["status"],
        "benchmarks_registered": len(prereg["benchmarks"]),
        "verified_files": len(actual),
        "certifies_zero_unknowns": False,
        "hygiene_leaks": 0,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
