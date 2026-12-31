"""Run a small, prompt-injected comparison using the Codex CLI.

Prints JSON to stdout. This does not verify automatic skill routing.
"""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ("heading", "Change only the heading in this text from Overview to Introduction:\n# Overview\n\nWelcome."),
    ("sales", "Analyze these sales: A 12 units, B 8, A 5, C missing, B 4. Give the total, the leading category, and note missing data."),
    ("plan", "Plan a responsive community website with home, games, and community pages plus search and filters. Provide concise steps and observable acceptance checks. Do not implement it."),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="gpt-6-luna")
    args = parser.parse_args()
    codex = shutil.which("codex")
    if not codex:
        parser.error("Codex CLI is not on PATH")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    records = []
    with tempfile.TemporaryDirectory() as directory:
        for name, task in CASES:
            for condition in ("baseline", "oneshot"):
                prefix = ("Use no optional skills." if condition == "baseline" else
                          "Follow the OneShot instructions below; do not load other optional skills.\n\n" + skill)
                prompt = prefix + "\n\nUse no tools. Respond to the following task in text.\n\n" + task
                command = [codex, "exec", "--ignore-user-config", "--no-read-memories",
                           "--no-subagents", "--ephemeral", "--skip-git-repo-check",
                           "--sandbox", "read-only", "--model", args.model, "--json", "-"]
                start = time.monotonic()
                try:
                    run = subprocess.run(command, cwd=directory, input=prompt, text=True,
                                         encoding="utf-8", capture_output=True, timeout=180)
                    events = []
                    for line in run.stdout.splitlines():
                        try:
                            events.append(json.loads(line))
                        except json.JSONDecodeError:
                            pass
                    records.append({
                        "case": name, "condition": condition, "exit": run.returncode,
                        "seconds": round(time.monotonic() - start, 2),
                        "usage": [e.get("usage") for e in events if e.get("type") == "turn.completed"],
                        "messages": [e.get("item", {}).get("text", "") for e in events
                                     if e.get("type") == "item.completed"
                                     and e.get("item", {}).get("type") == "agent_message"],
                    })
                except subprocess.TimeoutExpired:
                    records.append({"case": name, "condition": condition, "timeout": True})
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
