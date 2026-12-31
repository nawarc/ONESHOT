"""Check syntax of examples in a local full-output scenario trace."""

import argparse
import ast
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True,
                        help="Full JSONL output from trace-scenarios.py")
    args = parser.parse_args()
    records = [json.loads(line) for line in args.input.read_text(encoding="utf-8").splitlines()]
    with tempfile.TemporaryDirectory() as directory:
        for record in records:
            case, condition = record["case"], record["condition"]
            answer = record.get("answer", "")
            if case == 1:
                blocks = re.findall(r"```html\s*\n(.*?)```", answer, re.DOTALL)
                if not blocks:
                    print(case, condition, "no HTML block")
                    continue
                scripts = re.findall(r"<script[^>]*>(.*?)</script>", blocks[0],
                                     re.DOTALL | re.IGNORECASE)
                print(case, condition, "closing HTML tag", "</html>" in blocks[0])
                if scripts and shutil.which("node"):
                    path = Path(directory) / "example.js"
                    path.write_text("\n".join(scripts), encoding="utf-8")
                    run = subprocess.run(["node", "--check", str(path)], capture_output=True)
                    print(case, condition, "JavaScript syntax", "pass" if run.returncode == 0 else "fail")
                else:
                    print(case, condition, "JavaScript syntax unverified")
            if case == 9:
                blocks = re.findall(r"```python\s*\n(.*?)```", answer, re.DOTALL)
                if not blocks:
                    print(case, condition, "no Python block")
                    continue
                try:
                    ast.parse(blocks[0])
                    print(case, condition, "Python syntax pass")
                except SyntaxError:
                    print(case, condition, "Python syntax fail")


if __name__ == "__main__":
    main()
