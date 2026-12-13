# When two removable links cannot both be removed

**Counterfactual on a historical snapshot, not a proposed cleanup.** Removing two links can destroy the reason for removing either one. Changing what the reader must be able to do changes which links are dispensable. This matters when trying to infer the value of findings from the questions they help answer, and when batching maintenance decisions.

## A four-edge witness

At `83868ff97`, the heads for `continual-learning` and `improvement-loop` each added the same two notes. See lines 15–16 of both files under `kb/tags/`. Each head also links to the other (lines 11 and 52 or 48). Neither has another linked head printing either note. Take the note about what a retained instruction preserves:

- Start at either head. Remove its direct link and you can still follow the other head and find the note.
- Approve both removals against the unmodified snapshot, then apply both. Now neither head prints the link. No head elsewhere prints this particular note either.
- Yet the historical completeness test still passes for this member. It checks whether the note **carries** a tag whose head is linked, not whether that other head lists the note. The check and the imagined reader test legitimately ask different questions. Membership data and any external collector have not been deleted.

The same one-neighbour problem holds for the note about reusable orchestration strategies. There is an important difference: `artifact-analysis` prints this one. More intermediate heads can help only if a surviving occurrence can be reached. A longer allowance can't bring back the last printed link.

**Scope.** The old rule is in `83868ff97:kb/types/tag-readme.md` and `src/commonplace/lib/validation.py:1076–1105` at that commit. [ADR 140](../../../../reference/adr/140-tag-heads-are-selective.md) later withdrew the promise. There is no current obligation to provide the paths tested here. A direct link can be useful editorially even when a longer path exists. We don't erase the differing reasons given for recommending each link in any live file.

## How far does the witness extend?

Compare each modified head marked complete on both sides of `83868ff97` with its parent. Of 60 newly linked member pairs in 14 heads, six had no other contracted cover: four under failure modes, two under method-guided action. Hold those six and all other links fixed. For the other 54, remove just the printed pointer, not the relation to the tag, not a heading or whole paragraph. X1 independently matched these counts and the 23 → 19 result below. T3 later reproduced the broader minima with a separate parse and shortest-path check. This comparison starts **after** the additions: T3 found 53 of the 54 candidates acquired the starting tag in the very same commit. It is not a claim that 54 previously useful routes were nearly lost.

| Test for the 54 | Pairs still passing after each link is removed alone | After all 54 are removed |
|---|---:|---:|
| Old membership test | 54 | 54 |
| Can a reader find an explicit link directly or through one linked head? | 23 | 19 |

Of those 23 individually removable links, four are the reciprocal pairs above. Keeping one link per pair suffices, not both. The 31 without a backup must stay. So **33 of the 54** are sufficient and necessary to keep a route for each of the 54 starting questions under this path limit. Merely subtracting 23 from 54 would leave 31.

Now consider other uses. The 54 links concern 51 distinct targets. Across the 30 heads these targets carry 215 head–member assignments, 187 of which had an explicit path directly or through one linked head. Hold those **same 187** questions fixed. The minimum rises to **37**. Four further links matter when starting at `kb-maintenance`. For example, `review-system` can lose its new link to the note on reasoning production versus evaluation and still find the note through `evaluation`. But `kb-maintenance` links to `review-system`, not directly to `evaluation`. It loses its short path. Looking only at the head being edited misses the upstream use.

## A prediction with a different allowance

[Prediction before computing longer paths](log.md): admitting a second intermediate head should remove those four additional requirements. It did. Neither losing four requirements nor the initial witness predicts the other counts in this table.

| Intermediate heads allowed | Of the original 187, routes lost if all 54 go | Minimum of 54 to keep for just their own starts | Minimum to keep for all 187 |
|---:|---:|---:|---:|
| 1 | 65 | 33 | 37 |
| 2 | 35 | 24 | 24 |
| 3 | 19 | 9 | 9 |
| 4 | 17 | 8 | 8 |
| Any | 17 | 8 | 8 |

Each target can be solved separately **because** we are varying only the final links to notes. An intermediate head link can serve many targets. If that too may change, adding the per-target minima needn't solve the joint problem. The table counts the existence of a short path assuming perfect choices. It is not a prediction of which path an agent sees, how many files an ordinary reader opens, or how much time an editor could save. The 28 previously unserved assignments are not being repaired. This is a fixed-snapshot result, not a maintenance recommendation.

## Reproduce

One-shot check from the repository root (`python3` 3.9+). The link and inline tag syntax here is specific to these files at this revision. It is not a general Markdown parser or substitute for validation. A question is served if any eligible last link survives. Enumerate subsets for one target at a time (at most two candidate links per target). No checkout or other files required.

```python
from functools import cache
from itertools import combinations
from pathlib import PurePosixPath as Path
from posixpath import normpath
from re import findall, search
from subprocess import check_output

v = "83868ff97"
def git(*args):
    return check_output(["git", *args], text=True).splitlines()

@cache
def page(p, rev=v):
    return "\n".join(git("show", rev + ":" + p))

def links(s):
    return {normpath("kb/tags/" + x)
            for x in findall(r"\]\(([^)# ]+\.md)(?:#[^)]*)?\)", s)}

def name(p):
    return Path(p).name.removesuffix("-README.md")

@cache
def tags(q):
    m = search(r"(?m)^tags: *\[([^\]]*)\]", page(q))
    assert m, q
    return {x.strip(" \"'") for x in m[1].split(",")}

def marked(s):
    return "\ncomplete: true\n" in s.split("\n---", 1)[0] + "\n"

heads = {p for p in git("ls-tree", "-r", "--name-only", v, "kb/tags")
         if p.endswith("-README.md")}
edges = {p: links(page(p)) for p in heads}
changed = heads.intersection(git("diff", "--name-only", "--diff-filter=M",
                               v + "^", v, "--", "kb/tags"))
both = {p for p in changed if marked(page(p)) and marked(page(p, v + "^"))}
new = {(p, q) for p in both for q in edges[p] - links(page(p, v + "^"))
       if not q.startswith("kb/tags/") and name(p) in tags(q)}
optional = {(p, q) for p, q in new if any(name(h) in tags(q) for h in edges[p] & heads)}
targets = {q for p, q in optional}
print(len(heads), len(both), len(new), len(optional), len(targets))

@cache
def reachable(p, n):
    seen = {p}
    for _ in range(n):
        seen |= {h for k in seen for h in edges[k] & heads}
    return seen

def routes(p, q, n):
    return {(h, q) for h in reachable(p, n) if q in edges[h]}

members = {(p, q) for p in heads for q in targets if name(p) in tags(q)}
served = {(p, q) for p, q in members if routes(p, q, 1)}
print(len(members), len(served))
print(sum(bool(routes(p, q, 1) - {(p, q)}) for p, q in optional),
      sum(bool(routes(p, q, 1) - optional) for p, q in optional))

def minimum(requests, n):
    need = 0
    for q in targets:
        demands = [routes(p, q, n) for p, t in requests if t == q]
        choices = [e for e in optional if e[1] == q]
        for k in range(len(choices) + 1):
            if any(all(r - optional or r.intersection(kept) for r in demands)
                   for kept in combinations(choices, k)):
                need += k
                break
        else:
            raise ValueError(q)
    return need

for n in (1, 2, 3, 4, len(heads)):
    lost = {(p, q) for p, q in served if not routes(p, q, n) - optional}
    print(n, len(lost), minimum(optional, n), minimum(served, n))
```
