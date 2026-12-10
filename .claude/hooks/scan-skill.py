#!/usr/bin/env python3
"""PostToolUse hook: security-scan a skill after Claude writes or edits one of its files."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

edited = Path(json.load(sys.stdin)["tool_input"]["file_path"])
skill = next(
    (d for d in edited.parents if d.parent.name == "skills" and (d / "SKILL.md").is_file()),
    None,
)
if skill is None:
    sys.exit(0)

scanner = shutil.which("skill-scanner") or str(Path.home() / ".local/bin/skill-scanner")
if not Path(scanner).is_file():
    print("Skill not scanned. Install with: uv tool install cisco-ai-skill-scanner", file=sys.stderr)
    sys.exit(1)

with tempfile.TemporaryDirectory() as tmp:
    # Scan a copy without Python caches, which the scanner reports as unverifiable.
    copy = Path(tmp) / skill.name
    shutil.copytree(skill, copy, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    report = Path(tmp) / "report.json"
    run = subprocess.run(
        [scanner, "scan", str(copy), "--use-behavioral", "--format", "json", "--output-json", str(report)],
        capture_output=True,
        text=True,
    )
    if not report.is_file():
        print(f"Skill scan failed for {skill.name}:\n{run.stderr[-1000:]}", file=sys.stderr)
        sys.exit(1)
    findings = json.loads(report.read_text())["findings"]

serious = [f for f in findings if f["severity"] in ("CRITICAL", "HIGH")]
if serious:
    print(f"Security scan of skill '{skill.name}' found problems. Check each one and tell the user:", file=sys.stderr)
    for f in serious:
        print(f"- {f['severity']} {f['title']} ({f.get('file_path')}:{f.get('line_number')})", file=sys.stderr)
    sys.exit(2)
