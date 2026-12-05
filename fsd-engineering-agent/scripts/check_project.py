#!/usr/bin/env python3
"""Mechanical Definition-of-Done check for a project built with fsd-engineering-agent.

Usage: python check_project.py <project-dir>
Exit code 0 = all checks passed, 1 = something failed.
It checks that deliverables exist and scans for obvious secrets.
It cannot judge quality: review the rest yourself.
"""
import re
import sys
from pathlib import Path

REQUIRED = [
    ("README.md", "README with what/install/usage/limits"),
    ("CHANGELOG.md", "Changelog"),
    ("docs/behavior-spec.md", "Behavior spec"),
    ("docs/architecture.md", "Architecture doc"),
    ("docs/test-report.md", "Test report (real results or NOT RUN with reason)"),
    ("docs/provenance.md", "Provenance log"),
]
SECRET_PATTERNS = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"ghp_[A-Za-z0-9]{36}", "GitHub token"),
    (r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]", "hardcoded credential-like value"),
]
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "build", "dist"}
TEXT_EXT = {".py", ".js", ".ts", ".java", ".kt", ".json", ".yml", ".yaml", ".toml", ".md", ".txt", ".cfg", ".ini", ".env", ".sh", ".gradle"}


def has_tests(root: Path) -> bool:
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.is_file() and (p.name.startswith("test_") or p.name.endswith(("_test.py", ".test.js", ".test.ts", "Test.java"))):
            return True
        if p.is_dir() and p.name in {"tests", "test", "__tests__"} and any(p.iterdir()):
            return True
    return False


def scan_secrets(root: Path):
    hits = []
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts) or not p.is_file():
            continue
        if p.suffix.lower() not in TEXT_EXT and p.name != ".env":
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pattern, label in SECRET_PATTERNS:
            if re.search(pattern, text):
                hits.append((str(p.relative_to(root)), label))
    return hits


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        print(f"FAIL: {root} is not a directory")
        return 1

    failed = 0

    def report(ok: bool, msg: str):
        nonlocal failed
        print(("PASS  " if ok else "FAIL  ") + msg)
        if not ok:
            failed += 1

    for rel, label in REQUIRED:
        f = root / rel
        ok = f.is_file() and f.stat().st_size > 50
        report(ok, f"{rel} - {label}")

    report(has_tests(root), "tests exist (test_*.py, *_test.py, *.test.js, tests/ ...)")

    spec = root / "docs/behavior-spec.md"
    if spec.is_file():
        t = spec.read_text(encoding="utf-8", errors="ignore")
        report(bool(re.search(r"\bB-\d{3}\b", t)), "behavior spec has requirement IDs (B-001...)")
        report(bool(re.search(r"VERIFIED|INFERRED|UNVERIFIED", t)), "behavior spec has evidence labels")

    rep = root / "docs/test-report.md"
    if rep.is_file():
        t = rep.read_text(encoding="utf-8", errors="ignore")
        report(bool(re.search(r"(?i)passed|NOT RUN", t)), "test report states results or NOT RUN")

    hits = scan_secrets(root)
    report(not hits, "no obvious secrets" if not hits else "possible secrets: " + ", ".join(f"{f} ({l})" for f, l in hits))

    print()
    print("RESULT: " + ("ALL CHECKS PASSED" if failed == 0 else f"{failed} CHECK(S) FAILED"))
    print("Reminder: this does not verify quality, legality or that tests were truly run. Review the Definition of Done by hand.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
