# Should cheap word matching replace the little map?

**Decision at stake:** avoid maintaining a second set of human labels if searching the existing text already exposes the necessary material. This is a deliberately narrow screen, not an attempt to evaluate the connect skill. A and B here refer to [the reader questions](probes.md), not the separate repair exercise.

Before running: use the first six queries as written, one at a time. Two candidate reads apiece, then five as a sensitivity check. Check for these independently useful addresses suggested by the key: A 01+02, B 16+23, C 11, D 06+04, E 09+10, F 33+32. Other answers may be equally good. Losing an address does not prove a wrong answer. All targets were chosen after the live readers but before the term replay; D's 04 is a possible source of the old rationale, not essential to every answer. Report addresses and whole sets separately. Do not tune a new rule to these same six.

Reuse [the adjacent replay’s lexical score](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/closure/replay.md#reproduce): shared words of four or more ASCII letters, inverse frequency, normalized by square root of candidate vocabulary. No suffix correction, rewrite or stop list. Omit zero-score matches rather than winning on filename order. First search within 42 by title and then title with body (excluding `From`). Then mix in theory notes at `4d85b5e2dc`, using their titles in the title run and titles plus descriptions in the body run. The latter is a stress case for a unified search, not an equal-detail comparison or a simulation of future findings. Other theory documents may be *better* results but are not the target of this lookup.

## Result

| Surface | target addresses in first 2 (of 11) | first 5 | all requested addresses in first 5 (of 6 questions) |
|---|---:|---:|---:|
| 42 titles | 0 | 0 | 0 |
| 42 with bodies | 1 | 3 | 0 |
| 492 titles | 0 | 0 | 0 |
| 492 with bodies/descriptions | 1 | 3 | 0 |

With titles alone only 16 scored at all (rank 6 locally, 15 mixed). With bodies, 32 was first under both conditions. Others varied: 02 moved from fifth to fourth, 23 from fifth to third, 10 from seventh to 27th and 01 from 13th to 87th. Zero overlap for 04, 06, 11 and 33 in both. The queries intentionally use unfamiliar vocabulary. Already failing on 42 is a reason **not** to blame all misses on growing to 492. Raw word overlap at this budget would remove access to known leads. Keep human- or model-readable alternatives, not an automatic word cutoff. No conclusion about semantic search, query rewriting, other questions or the quality of untargeted results.

## Reproduce from repository root

Uses one-shot Python and read-only Git. Ranks start at 1. `None` means no positive score.

```python
from pathlib import Path
from collections import Counter
import math, re, subprocess

def words(s):
    return set(re.findall('[a-z]{4,}',s.lower()))

base = Path('kb/work/findings-and-theory/field-trial')
q = dict(re.findall(r'^([A-F])\. (.+)$', (base/'evidence/probes.md').read_text(), re.M))
wanted = dict(zip('ABCDEF', ['01 02','16 23','11','06 04','09 10','33 32']))
assert len(q) == len(wanted)
pieces = {p.name[:2]:p.read_text().split('\nFrom:')[0].strip() for p in (base/'bank').glob('[0-9][0-9]-*.md') if p.name[:2] <= '42'}
assert len(pieces) == 42
rev = '4d85b5e2dc'
docs = {}
for path in subprocess.check_output(['git','ls-tree','-r','--name-only',rev,'--','kb/theory/']).decode().splitlines():
    p = Path(path)
    if p.suffix != '.md' or p.name in ('COLLECTION.md','README.md') or p.name.endswith('.brief.md'): continue
    s = subprocess.check_output(['git','show',rev+':'+path]).decode().splitlines()
    docs[path] = '\n'.join(next((l[len(k):] for l in s if l.startswith(k)), '') for k in ('# ', 'description:'))
for mix in [False, True]:
    for extended in [False, True]:
        texts = pieces | (docs if mix else {})
        D = {k: words(v if extended else v.split('\n')[0]) for k,v in texts.items()}
        df = Counter(w for d in D.values() for w in d)
        print(len(D),'body' if extended else 'title')
        hits = Counter()
        for letter, query in q.items():
            terms = words(query)
            def score(k):
                return sum(math.log(len(D)/df[t]) for t in sorted(terms & D[k])) / math.sqrt(max(1,len(D[k])))
            ranking = sorted((k for k in D if score(k)>0), key=lambda k:(-score(k), k))
            targets = set(wanted[letter].split())
            print(letter, [(k,ranking.index(k)+1 if k in ranking else None) for k in sorted(targets)])
            for cap in [2,5]:
                found = targets & set(ranking[:cap])
                hits[cap] += len(found)
                hits['all'+str(cap)] += (found==targets)
        print(hits)
```
