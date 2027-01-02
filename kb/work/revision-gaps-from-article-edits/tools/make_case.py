#!/usr/bin/env python3
"""Make one case directory from Git: before.md, after.md, passage.md, control-passage.md.

--commit is the edit whose RESULT contains the defect. To test the text just
before correcting commit X, pass X^. The script finds the last commit at or
before that revision which changed the article; before.md is its parent.

Without --out, print the paragraphs and how many later versions keep each.
"""
import argparse
import random
import subprocess
from pathlib import Path

from common import fenced, git, paragraphs

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--article", required=True, help="repository path, e.g. kb/articles/research-program.md")
ap.add_argument("--commit", required=True)
ap.add_argument("--out", type=Path, help="new case directory; its name is the case ID (letters and digits only)")
ap.add_argument("--passage", help="first words of the target paragraph")
ap.add_argument("--seed", type=int, default=0, help="seed for drawing the control paragraph")
ap.add_argument("--min-later", type=int, default=3,
                help="draw a control only if at least this many later commits changed the article (default 3)")
a = ap.parse_args()

rev = git("log", "-1", "--format=%H", a.commit, "--", a.article).strip()
if not rev:
    raise SystemExit("no commit at or before that revision changed the article")
after = git("show", f"{rev}:{a.article}")
later = git("log", "--reverse", "--format=%H", f"{rev}..HEAD", "--", a.article).split()
versions = []
for c in later:
    try:
        versions.append({p for _, p in paragraphs(git("show", f"{c}:{a.article}"))})
    except subprocess.CalledProcessError:
        raise SystemExit(f"article missing at {c}; was it moved or deleted?")
paras = paragraphs(after)
kept = [sum(p in v for v in versions) for _, p in paras]
print(f"version {rev[:9]}; {len(later)} later commits; {len(paras)} paragraphs")

target = None
if a.passage:
    hits = [p for _, p in paras if p.startswith(a.passage)]
    if len(hits) != 1:
        raise SystemExit(f"--passage matches {len(hits)} paragraphs; give more words")
    target = hits[0]

if not a.out:
    for (s, p), n in zip(paras, kept):
        print(f"{n}/{len(later)}\t{len(p.split())}w\t{s[:30]}\t{p[:70]!r}")
    raise SystemExit
if not a.out.name.isalnum():
    raise SystemExit("case ID must contain only letters and digits")

a.out.mkdir(parents=True)  # fails rather than overwrite a case
(a.out / "after.md").write_text(fenced(after))
try:
    (a.out / "before.md").write_text(fenced(git("show", f"{rev}^:{a.article}")))
except subprocess.CalledProcessError:
    print("no earlier version: before.md not written, so after-edit tests cannot use this case")
if target:
    (a.out / "passage.md").write_text(fenced(target))
    pool = [p for (_, p), n in zip(paras, kept)
            if n == len(later) and len(p.split()) >= 40 and p[0] not in "|>" and p != target]
    if len(later) < a.min_later:
        print(f"only {len(later)} later commits: too few to call a paragraph stable; choose a control by hand")
    elif not pool:
        print("no paragraph of 40 words survives every later commit; choose a control by hand")
    else:
        (a.out / "control-passage.md").write_text(fenced(random.Random(a.seed).choice(pool)))
        print(f"control drawn from {len(pool)} candidates")
    whole = [s for s in dict.fromkeys(s for s, _ in paras)
             if later and all(n == len(later) for (t, _), n in zip(paras, kept) if t == s)]
    print("sections unchanged since (candidates for control-section.txt):", whole or "none")
(a.out / "source.md").write_text(f"- Article: `{a.article}`\n- Version under test (after.md): `{rev[:9]}`\n"
                                 f"- Later commits to the article when made: {len(later)}\n- Control seed: {a.seed}\n")
print(f"wrote {a.out}. Still to write by hand: request.md, and the key row OUTSIDE the repository.")
