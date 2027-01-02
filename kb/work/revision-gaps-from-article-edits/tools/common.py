"""Shared helpers for the workshop tools. See ../RUNBOOK.md."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(subprocess.run(["git", "-C", str(Path(__file__).resolve().parent), "rev-parse", "--show-toplevel"],
                           capture_output=True, text=True, check=True).stdout.strip())
TEMPLATES = Path(__file__).resolve().parent / "templates"
FENCE = "````"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def fenced(text):
    """Wrap article text so that validation does not read it as a live article."""
    return f"{FENCE}markdown\n{text.rstrip()}\n{FENCE}\n"


def unfenced(path):
    lines = path.read_text().rstrip("\n").split("\n")
    if lines[0] != f"{FENCE}markdown" or lines[-1] != FENCE:
        raise SystemExit(f"{path}: expected an outer {FENCE}markdown fence")
    return "\n".join(lines[1:-1])


def paragraphs(article):
    """Return (section, paragraph) pairs. OPEN is the text before the first ## heading."""
    section, out = "OPEN", []
    for p in re.split(r"\n\s*\n", article.split("\n---\n", 1)[1].strip()):
        p = p.strip()
        if p.startswith("## "):
            section = p[3:]
        elif not p.startswith("# "):
            out.append((section, p))
    return out


def section_text(article, section):
    parts = re.split(r"(?m)^(?=## )", article.split("\n---\n", 1)[1].strip())
    if section == "OPEN":
        return parts[0].strip()
    found = [x for x in parts if x.startswith(f"## {section}\n")]
    if len(found) != 1:
        raise SystemExit(f"section {section!r}: {len(found)} matches")
    return found[0].strip()


def state(run):
    f = Path(run) / "state.json"
    return json.loads(f.read_text()) if f.exists() else {}


def answered(attempt):
    # checkout-changed is a status, not a failure: the worker may still have answered.
    return bool(attempt.get("answer")) and attempt.get("worker_status", attempt.get("status")) == "answered"


def key_rows(path):
    """Rows `| ID | text |` of a key table, in file order."""
    rows = re.findall(r"(?m)^\| (\w+) \| (.*) \|$", Path(path).read_text())
    rows = [(k, v.strip()) for k, v in rows if k != "ID"]
    if not rows or any(" | " in v for _, v in rows):
        raise SystemExit(f"{path}: expected a table with two columns, ID and target text")
    return dict(rows)
