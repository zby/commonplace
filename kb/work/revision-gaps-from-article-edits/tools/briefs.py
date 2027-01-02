#!/usr/bin/env python3
"""Build reviewer briefs: one file RUN/briefs/CASE-ARM.md per case and arm.

Scope arms:       W whole article, S section of the passage, P passage,
                  P0 passage without the article, CP control passage,
                  CS control section
After-edit arms:  reread        plain reread of an edit (needs before.md, request.md)
                  intent        the same plus intent.md
                  conversation  the same plus conversation.md
                  uncapped      the same, up to ten findings
--check NAME=FILE adds an after-edit arm NAME that uses FILE as its check.
--base-check FILE replaces the plain reread in intent, conversation and uncapped.
"""
import argparse
from pathlib import Path

from common import TEMPLATES, paragraphs, section_text, unfenced

SCOPE = ["W", "S", "P", "P0", "CP", "CS"]
EDIT = ["reread", "intent", "conversation", "uncapped"]
CAP, NO_CAP = "at most three distinct findings", "every distinct finding, up to ten"
CONTEXT = " The rest of the article is context: use it to judge the {0}, but report only problems in the {0}."


def tpl(name):
    return (TEMPLATES / name).read_text().strip()


def hand_written(path):
    text = path.read_text().strip()
    if not text or "TODO" in text:
        raise SystemExit(f"{path} is empty or still a stub")
    return text


def section_arm(article, name):
    opening = name == "OPEN"
    where = ("the opening, from the title to the first section heading, which is" if opening
             else f"the section titled “{name}”, which is")
    line = (f"Review only {where} repeated after the article in <scope> tags."
            + CONTEXT.format("opening" if opening else "section"))
    return line, section_text(article, name)


def scope_brief(case, arm):
    article = unfenced(case / "after.md")
    if arm == "W":
        line, text = "Review the whole article.", None
    elif arm in ("P", "CP"):
        line = "Review only the paragraph repeated after the article in <scope> tags." + CONTEXT.format("paragraph")
        text = unfenced(case / ("passage.md" if arm == "P" else "control-passage.md"))
    elif arm == "P0":
        line = ("Review only the paragraph below in <scope> tags. "
                "It is taken from a longer article that is not supplied.")
        text = unfenced(case / "passage.md")
    elif arm == "S":
        passage = unfenced(case / "passage.md")
        line, text = section_arm(article, next(s for s, p in paragraphs(article) if p == passage))
    else:
        line, text = section_arm(article, (case / "control-section.txt").read_text().strip())
    parts = [tpl("review-scope.txt").replace("{scope}", line), tpl("no-files.txt")]
    if arm != "P0":
        parts.append(f"<article>\n{article}\n</article>")
    if text:
        parts.append(f"<scope>\n{text}\n</scope>")
    return "\n\n".join(parts) + "\n"


def edit_brief(case, arm, check):
    worker = tpl("review-after-edit.txt")
    if arm == "uncapped":
        assert worker.count(CAP) == 1
        worker = worker.replace(CAP, NO_CAP)
    parts = [worker, tpl("no-files.txt"), check.read_text().strip(),
             "Request:\n\n" + hand_written(case / "request.md")]
    if arm in ("intent", "conversation"):
        parts.append("Earlier author context:\n\n" + hand_written(case / f"{arm}.md"))
    parts += [f"<previous-article>\n{unfenced(case / 'before.md')}\n</previous-article>",
              f"<proposed-article>\n{unfenced(case / 'after.md')}\n</proposed-article>"]
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cases", type=Path, help="directory of case directories")
    ap.add_argument("run", type=Path, help="run directory, outside the repository")
    ap.add_argument("--arms", nargs="*", default=[], choices=SCOPE + EDIT)
    ap.add_argument("--check", action="append", default=[], metavar="NAME=FILE")
    ap.add_argument("--base-check", type=Path, default=TEMPLATES / "check-reread.txt")
    ap.add_argument("--only", nargs="*", help="case IDs (default: all)")
    a = ap.parse_args()
    arms = {x: a.base_check for x in a.arms}
    for c in a.check:
        name, _, file = c.partition("=")
        if not name.isalnum() or name in SCOPE + EDIT or not file:
            ap.error("--check needs NAME=FILE; NAME must be new, letters and digits only")
        arms[name] = Path(file)
    if not arms:
        ap.error("name at least one arm or check")
    out = a.run / "briefs"
    out.mkdir(parents=True, exist_ok=True)
    cases = [d for d in sorted(a.cases.iterdir()) if d.is_dir() and (not a.only or d.name in a.only)]
    n = 0
    for case in cases:
        for arm, check in arms.items():
            try:
                text = scope_brief(case, arm) if arm in SCOPE else edit_brief(case, arm, check)
            except FileNotFoundError as e:
                print(f"skip {case.name}-{arm}: no {Path(e.filename).name}")
                continue
            (out / f"{case.name}-{arm}.md").write_text(text)
            n += 1
    print(f"{n} briefs in {out}")
