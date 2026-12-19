"""The inbound contexts of one note: the passages under kb/ that link to it, collected without a model.

The role report (`criteria.ROLE`) judges a note's role in the KB from these
contexts. `collect()` reads every Markdown file under kb/ except the note,
kb/reports/, kb/workflow-state/, kb/work/ and hidden directories (such as the ignored source
snapshots), and keeps each file with a local link that resolves to the note.
Group references by owning document before truncation, keeping brief evidence separate.
For each document give its repository path, title and description, and
each passage that holds such a link: the list item, table row, heading or
paragraph around it. Links inside code and quotations do not count, as for
link validation. The text is bounded by the caps below and says when a cap
cut something.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from commonplace.lib import frontmatter
from commonplace.lib.naming import (
    WRITE_BRIEF_TYPE,
    is_write_brief_path,
    write_brief_name_for,
    write_brief_target_for,
)
from commonplace.lib.note_parser import (
    extract_title,
    find_markdown_link_offsets,
    strip_frontmatter,
)
from commonplace.lib.project_paths import kb_root
from commonplace.lib.review_workflows import criteria
from commonplace.lib.validation import resolve_local_link_target

INPUT = criteria.SUPPLIED[criteria.ROLE]
"""The input role the role report reads the collected text under: `inbound`."""
ORIGIN = "controller: inbound links collected from kb/"
"""The origin recorded for the collected text, which is no file."""
EXCLUDED = ("reports", "workflow-state", "work")
"""Directories directly under kb/ whose files are not inbound contexts: operational outputs and workshops."""
HISTORICAL_COLLECTIONS = ("agent-memory-systems",)
"""Frozen historical collections directly under kb/ whose files are not live dependents."""
KIND_ORDER = {"live": 0, "source": 1, "historical": 2}
"""Cap priority: live dependents first, then dated source records, then frozen historical/archived records."""
KIND_LABELS = {
    "live": "live dependent",
    "source": "dated source record (check for untaken recommendations; narrative is dated)",
    "historical": "historical/archived record (frozen; not a live dependent)",
}
MAX_LINKING_DOCUMENTS = 30
MAX_PASSAGES_PER_FILE = 5
MAX_PASSAGE_CHARS = 1200
_LIST_ITEM = re.compile(r"\s*(?:[-*+]|\d+[.)])\s")
_HEADING = re.compile(r"#{1,6}\s")


@dataclass(frozen=True)
class Linking:
    path: str                         # repository path of the linking file
    title: str
    description: str
    passages: tuple[str, ...]         # each passage that holds a link to the note, in file order
    kind: str = "live"                # one of KIND_ORDER: live, source, or historical
    brief_passages: tuple[str, ...] = ()


def _kind(kb_rel: Path) -> str:
    """Classify a kb-relative path as a live dependent, dated source record, or frozen historical/archived record."""
    parts = kb_rel.parts
    if parts[0] in HISTORICAL_COLLECTIONS or any(part in {"archive", "superseded"} for part in parts[:-1]):
        return "historical"
    if parts[0] == "sources":
        return "source"
    return "live"


def _passage(body: str, offset: int) -> str:
    """The list item, table row, heading or paragraph of `body` that holds `offset`."""
    lines = body.splitlines(keepends=True)
    index, seen = 0, len(lines[0]) if lines else 0
    while seen <= offset and index + 1 < len(lines):
        index += 1
        seen += len(lines[index])
    line = lines[index]
    if _HEADING.match(line) or line.lstrip().startswith("|"):
        return line.strip()

    def boundary(text: str) -> bool:
        return not text.strip() or bool(_HEADING.match(text))
    start = index
    while start > 0 and not boundary(lines[start - 1]) and not _LIST_ITEM.match(lines[start]):
        start -= 1
    end = index + 1
    while end < len(lines) and not boundary(lines[end]) and not _LIST_ITEM.match(lines[end]):
        end += 1
    return "".join(lines[start:end]).strip()


def _candidates(root: Path, note: Path) -> list[Path]:
    kb = kb_root(root)
    found = []
    for path in sorted(kb.rglob("*.md")):
        parts = path.relative_to(kb).parts
        if parts[0] in EXCLUDED or any(part.startswith(".") for part in parts) or path.resolve() == note:
            continue
        if path.is_file():
            found.append(path)
    return found


def linking(root: Path, note: str) -> list[Linking]:
    """Return one entry per referring document, including links found only in its brief."""
    root = root.resolve()
    kb = kb_root(root)
    target = (root / note).resolve()
    if is_write_brief_path(target):
        raise ValueError(f"request inbound links for the owning document: {write_brief_target_for(target)}")
    candidates = _candidates(root, target)
    available = set(candidates)
    grouped: dict[Path, dict[Path, tuple[str, ...]]] = {}
    for path in candidates:
        owner = write_brief_target_for(path) if is_write_brief_path(path) else path
        if owner == target:
            continue
        text = path.read_text(encoding="utf-8")
        if target.name not in text:                     # a link to the note names its file
            continue
        body = strip_frontmatter(text)
        passages = tuple(dict.fromkeys(
            _passage(body, offset) for offset, link in find_markdown_link_offsets(body)
            if resolve_local_link_target(path, link) == target))
        if passages:
            if owner != path and frontmatter.parse(text).data.get("type") != WRITE_BRIEF_TYPE:
                raise ValueError(f"invalid linking brief type: {path}")
            if owner not in available:
                raise ValueError(f"linking brief has no available owner: {path}")
            grouped.setdefault(owner, {})[path] = passages

    found = []
    for owner, files in grouped.items():
        text = owner.read_text(encoding="utf-8")
        parsed = frontmatter.parse(text)
        description = parsed.data.get("description") if parsed.ok else None
        brief = owner.with_name(write_brief_name_for(owner))
        if brief in files and (not parsed.ok or parsed.data.get("brief") != brief.name):
            raise ValueError(f"linking brief not declared by {owner}: {brief}")
        found.append(Linking(owner.relative_to(root).as_posix(), extract_title(strip_frontmatter(text)),
                             description if isinstance(description, str) else "", files.get(owner, ()),
                             _kind(owner.relative_to(kb)), files.get(brief, ())))
    found.sort(key=lambda entry: (KIND_ORDER[entry.kind], not entry.passages, entry.path))
    return found


def _quoted(passage: str) -> str:
    if len(passage) > MAX_PASSAGE_CHARS:
        passage = passage[:MAX_PASSAGE_CHARS].rstrip() + f" [cut at {MAX_PASSAGE_CHARS} characters]"
    return "\n".join(f"> {line}" if line.strip() else ">" for line in passage.splitlines())


def _render_passages(passages: tuple[str, ...]) -> str:
    text = "".join(_quoted(p) + "\n" for p in passages[:MAX_PASSAGES_PER_FILE])
    if len(passages) > MAX_PASSAGES_PER_FILE:
        text += (f"\nOnly the first {MAX_PASSAGES_PER_FILE} passages are shown; "
                 f"{len(passages) - MAX_PASSAGES_PER_FILE} more were cut.\n")
    return text


def render(note: str, found: list[Linking]) -> str:
    """The inbound contexts as one Markdown text."""
    scope = ("Markdown files under kb/, except kb/reports/, kb/workflow-state/, kb/work/, hidden directories "
             "and the note and its brief")
    head = f"# Inbound contexts of `{note}`\n\n"
    if not found:
        return head + f"No document links to this note. Searched: {scope}.\n"
    text = head + f"{len(found)} referring document(s), including brief-only links. Searched: {scope}.\n"
    if len(found) > MAX_LINKING_DOCUMENTS:
        text += (f"\nOnly the first {MAX_LINKING_DOCUMENTS} documents (live first, then dated source records, "
                 f"then historical/archived records) are shown; {len(found) - MAX_LINKING_DOCUMENTS} more were cut.\n")
    for entry in found[:MAX_LINKING_DOCUMENTS]:
        kind = KIND_LABELS[entry.kind] if entry.passages else f"{entry.kind} document (brief only)"
        text += (f"\n## `{entry.path}`\n\n- Kind: {kind}\n- Title: {entry.title}\n"
                 f"- Description: {entry.description or '(none)'}\n")
        text += _render_passages(entry.passages)
        if entry.brief_passages:
            owner = Path(entry.path)
            brief = owner.with_name(write_brief_name_for(owner))
            text += f"\nWriter intent from `{brief.as_posix()}` (not evidence of use in the body):\n"
            text += _render_passages(entry.brief_passages)
    return text


def collect(root: Path, note: str) -> str:
    """The rendered inbound contexts of the repository-relative `note`."""
    return render(note, linking(root, note))


def supplied(root: Path, note: str) -> dict[str, str]:
    """The collected text as one operational input: origin and text."""
    return {"origin": ORIGIN, "text": collect(root, note)}
