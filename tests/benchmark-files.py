"""Generate and check real files from repeated, prompt-injected Codex runs.

The model returns file contents as JSON. This harness writes the named files and
checks their contents. It does not test automatic skill loading or run code.
"""

import argparse
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
TASKS = {
    "website": {
        "files": ["index.html", "styles.css"],
        "prompt": (
            "Create a small responsive static community website. Write index.html "
            "and styles.css. Include a page title, navigation links to sections "
            "with IDs home, games, and community, and a heading in each section. "
            "Link the stylesheet from the HTML and use a CSS media query for phones."
        ),
    },
    "sales": {
        "files": ["report.md", "summary.csv"],
        "prompt": (
            "Analyze this synthetic CSV: category,units\\nA,12\\nB,8\\nA,5\\nC,\\nB,4. "
            "Create report.md with the known total, leading category, and missing "
            "data. Create summary.csv with columns category,units and one row "
            "per category A, B, C. Leave C's units blank because they are unknown."
        ).replace("\\n", "\n"),
    },
    "guide": {
        "files": ["README.md", "guide.md", "faq.md"],
        "prompt": (
            "Write a short documentation set for a fictional game called Orbit "
            "Tiles. The game uses a 4x4 grid, players slide adjacent tiles, and "
            "collecting three stars finishes a round. There is no timer. A reset "
            "button restarts the round. Create README.md linking to guide.md and "
            "faq.md, guide.md explaining the rules, and faq.md with a question "
            "about resetting."
        ),
    },
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.stylesheets = set()
        self.tags = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.add(tag)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "a":
            self.links.add(attrs.get("href", ""))
        if tag == "link" and "stylesheet" in attrs.get("rel", "").split():
            self.stylesheets.add(attrs.get("href", "").removeprefix("./"))


def check_files(task, folder):
    if task == "website":
        page = Page()
        page.feed((folder / "index.html").read_text(encoding="utf-8"))
        css = (folder / "styles.css").read_text(encoding="utf-8").lower()
        return {
            "title_and_heading": {"title", "h1"} <= page.tags,
            "section_ids": {"home", "games", "community"} <= page.ids,
            "navigation": {"#home", "#games", "#community"} <= page.links,
            "stylesheet_linked": "styles.css" in page.stylesheets,
            "phone_media_query": "@media" in css,
        }
    if task == "sales":
        report = (folder / "report.md").read_text(encoding="utf-8")
        with (folder / "summary.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        values = {r.get("category", "").strip().upper(): r.get("units", "").strip() for r in rows}
        return {
            "csv_categories": len(rows) == 3 and set(values) == {"A", "B", "C"},
            "csv_totals": values.get("A") == "17" and values.get("B") == "12",
            "missing_preserved": values.get("C") == "",
            "report_known_total": bool(re.search(r"\b29\b", report)),
            "report_leader": bool(re.search(r"\bA\b", report, re.I) and re.search(r"\b17\b", report)),
            "report_missing": bool(re.search(r"\bC\b", report, re.I) and re.search(r"missing|unknown|blank|unreported", report, re.I)),
        }
    readme = (folder / "README.md").read_text(encoding="utf-8")
    guide = (folder / "guide.md").read_text(encoding="utf-8")
    faq = (folder / "faq.md").read_text(encoding="utf-8")
    return {
        "readme_links": all(f"]({name})" in readme for name in ("guide.md", "faq.md")),
        "grid": bool(re.search(r"4\s*[x×-]\s*4|four.by.four", guide, re.I)),
        "adjacent": "adjacent" in guide.lower(),
        "stars": bool(re.search(r"three stars|3 stars", guide, re.I)),
        "no_timer": bool(re.search(r"no timer|no time limit|untimed|without (a )?timer", guide, re.I)),
        "reset_faq": "reset" in faq.lower() and "?" in faq,
    }


def materialize(task, files, folder):
    names = TASKS[task]["files"]
    if set(files) != set(names) or not all(isinstance(files[name], str) for name in names):
        raise ValueError("Response did not contain the requested files")
    folder.mkdir(parents=True, exist_ok=True)
    for name in names:
        (folder / name).write_text(files[name], encoding="utf-8")


def schema_for(names):
    return {
        "type": "object",
        "properties": {"files": {
            "type": "object",
            "properties": {name: {"type": "string"} for name in names},
            "required": names,
            "additionalProperties": False,
        }},
        "required": ["files"],
        "additionalProperties": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--previous-skill", type=Path, help="Optional previous SKILL.md for a third condition")
    parser.add_argument("--model", default="gpt-6-luna")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--tasks", default="website,sales,guide")
    parser.add_argument("--conditions", help="Comma-separated baseline,current,previous")
    parser.add_argument("--recheck", type=Path, help="Recheck a results.jsonl file without model calls")
    args = parser.parse_args()
    if args.recheck:
        records = [json.loads(line) for line in args.recheck.read_text(encoding="utf-8").splitlines()]
        matches = True
        with tempfile.TemporaryDirectory() as tmp:
            for record in records:
                if "files" not in record:
                    matches = False
                    continue
                folder = Path(tmp) / record["task"] / record["condition"] / str(record["repeat"])
                materialize(record["task"], record["files"], folder)
                checks = check_files(record["task"], folder)
                same = checks == record["checks"]
                matches = matches and same
                print(record["task"], record["condition"], record["repeat"], same)
        if not matches:
            raise SystemExit("One or more records could not be reproduced.")
        return
    if not args.output_dir or args.repeats < 1:
        parser.error("--output-dir and a positive --repeats are required")
    tasks = args.tasks.split(",")
    conditions = (args.conditions or ("baseline,previous,current" if args.previous_skill else "baseline,current")).split(",")
    if any(t not in TASKS for t in tasks) or any(c not in ("baseline", "previous", "current") for c in conditions):
        parser.error("Unknown task or condition")
    if "previous" in conditions and not args.previous_skill:
        parser.error("The previous condition requires --previous-skill")
    codex = shutil.which("codex")
    if not codex:
        parser.error("Codex CLI is not on PATH")
    skills = {"current": (ROOT / "SKILL.md").read_text(encoding="utf-8")}
    if args.previous_skill:
        skills["previous"] = args.previous_skill.read_text(encoding="utf-8")
    args.output_dir.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as temporary, (args.output_dir / "results.jsonl").open("w", encoding="utf-8") as output:
        temp = Path(temporary)
        for task in tasks:
            schema = temp / "schema.json"
            schema.write_text(json.dumps(schema_for(TASKS[task]["files"])), encoding="utf-8")
            for repeat in range(1, args.repeats + 1):
                shift = (repeat - 1) % len(conditions)
                order = conditions[shift:] + conditions[:shift]
                for condition in order:
                    prefix = ("Use no optional skills." if condition == "baseline" else
                              "Follow the supplied OneShot instructions. Do not load other skills.\n\n" + skills[condition])
                    prompt = (prefix + "\n\nUse no tools. Return the requested file contents in "
                              "the JSON schema. Keep each file minimal and concise, "
                              "with no extra features. Do not claim to have run checks.\n\n"
                              + TASKS[task]["prompt"])
                    command = [codex, "exec", "--ignore-user-config", "--no-read-memories",
                               "--no-subagents", "--ephemeral", "--skip-git-repo-check",
                               "--sandbox", "read-only", "--config", 'approval_policy="never"',
                               "--model", args.model, "--output-schema", str(schema), "--json", "-"]
                    start = time.monotonic()
                    record = {"task": task, "condition": condition, "repeat": repeat, "model": args.model}
                    if condition != "baseline":
                        record["skill_sha256"] = hashlib.sha256(skills[condition].encode()).hexdigest()
                    try:
                        run = subprocess.run(command, cwd=temp, input=prompt, text=True, encoding="utf-8",
                                             capture_output=True, timeout=180)
                        events = []
                        for line in run.stdout.splitlines():
                            try:
                                events.append(json.loads(line))
                            except json.JSONDecodeError:
                                pass
                        answers = [e["item"]["text"] for e in events
                                   if e.get("type") == "item.completed"
                                   and e.get("item", {}).get("type") == "agent_message"
                                   and e["item"].get("phase") == "final_answer"]
                        record["usage"] = [e.get("usage") for e in events if e.get("type") == "turn.completed"]
                        record["tool_attempts"] = sum(e.get("type") == "item.started" and
                                                      e.get("item", {}).get("type") not in ("agent_message", "reasoning")
                                                      for e in events)
                        if run.returncode or not answers or record["tool_attempts"]:
                            record["status"] = "incomplete"
                        else:
                            files = json.loads(answers[-1])["files"]
                            folder = args.output_dir / task / condition / str(repeat)
                            materialize(task, files, folder)
                            record.update(files=files, checks=check_files(task, folder), status="checked")
                    except (subprocess.TimeoutExpired, ValueError, KeyError, OSError):
                        record["status"] = "incomplete"
                    record["seconds"] = round(time.monotonic() - start, 2)
                    output.write(json.dumps(record, ensure_ascii=False) + "\n")
                    output.flush()
                    print(task, condition, repeat, record["status"], flush=True)


if __name__ == "__main__":
    main()
