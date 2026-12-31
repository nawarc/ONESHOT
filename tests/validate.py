"""Check repository structure without running an agent or requiring packages."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
version_match = re.search(r'^  version: "([^"]+)"$', skill, re.MULTILINE)
if not version_match:
    errors.append("SKILL.md: missing metadata version")
else:
    version = version_match.group(1)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if f"**Current skill version:** {version}" not in readme:
        errors.append("README.md: version differs from SKILL.md")
    if not re.search(rf"^## {re.escape(version)}$", changelog, re.MULTILINE):
        errors.append("CHANGELOG.md: current version heading is missing")

for document in sorted(ROOT.rglob("*.md")):
    if ".git" in document.relative_to(ROOT).parts:
        continue
    content = document.read_text(encoding="utf-8")
    content = re.sub(r"^```.*?^```[^\n]*", "", content, flags=re.MULTILINE | re.DOTALL)
    for target in re.findall(r"!?\[[^\]\n]+\]\(([^)\s]+)\)", content):
        parts = urlsplit(target)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        destination = document.parent / unquote(parts.path)
        if not destination.exists():
            errors.append(f"{document.relative_to(ROOT)}: missing link {target}")

cases = (ROOT / "tests/test-cases.md").read_text(encoding="utf-8")
numbers = [int(n) for n in re.findall(r"^## (\d+)\.", cases, re.MULTILINE)]
if numbers != list(range(1, 22)):
    errors.append("tests/test-cases.md: expected 21 sequential scenarios")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print("Repository structure checks passed.")
