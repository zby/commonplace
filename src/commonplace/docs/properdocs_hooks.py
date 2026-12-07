"""ProperDocs hooks: metadata badges, collection navigation and generated listings."""

import os
import re
from functools import cache
from pathlib import Path

from properdocs.plugins import event_priority
from properdocs.structure.files import File, InclusionLevel

from commonplace.docs.site_links import install as install_site_links
from commonplace.lib import index_directory, index_generated
from commonplace.lib.index_directory import UNPUBLISHED_COLLECTIONS
from commonplace.lib.naming import COLLECTION_CONTRACT_TYPE
from commonplace.lib.note_parser import find_markdown_links, parse_document
from commonplace.lib.project_paths import VALIDATION_IGNORE_MARKER

# Across the KB, validation-ignore markers also exclude subtrees from the
# site: exact captures and trial bundles are data, not vouched-for pages.
# properdocs.yml separately excludes the operational state/ area.

# Published collections left out of the main menu; their pages still build.
HIDDEN_FROM_NAV = frozenset({"agent-memory-systems", "types"})

# The "Agentic Systems" menu entry gathers these two collections into one
# dropdown: public research entrances, with generated analyses as a directory.
AGENTIC_SYSTEMS_GROUP = ("agentic-system-analyses", "agentic-systems")

# Lens directories under agentic-systems/comparisons/ hold cross-system pages
# for one analyst member; each gets a build-time list of that member across
# the current analyses. Topic pages link these lists without exposing the layout.
LENS_ROOT = Path("agentic-systems/comparisons")
LENSES = {"runtime": "Runtime", "memory": "Memory", "epistemic": "Epistemic", "workflow": "Workflow"}
# Extra members a lens list links beside its own member.
LENS_COMPANIONS = {"memory": {"memory-profile": "Profile"}}


def on_config(config):
    """Generate top-level nav from kb/<collection>/README.md files.

    Public directories directly under docs_dir with a README.md become
    top-nav entries. Tags comes first, followed by alphabetical discovery;
    the operational mailbox and HIDDEN_FROM_NAV are omitted, and the two
    agentic-systems collections share one public research dropdown.
    Fixed Home and GitHub entries bracket the auto-discovered list.
    """
    _tag_space.cache_clear()
    docs_dir = Path(config["docs_dir"])
    collection_entries = []
    grouped = False
    for child in sorted(
        docs_dir.iterdir(), key=lambda path: (path.name != "tags", path.name)
    ):
        if not child.is_dir() or child.name.startswith("."):
            continue
        if child.name in UNPUBLISHED_COLLECTIONS | HIDDEN_FROM_NAV:
            continue
        readme = child / "README.md"
        if not readme.exists():
            continue
        if child.name in AGENTIC_SYSTEMS_GROUP:
            if not grouped:
                collection_entries.append(_agentic_systems_entry(docs_dir))
                grouped = True
            continue
        label = child.name.replace("-", " ").title()
        collection_entries.append({label: readme.relative_to(docs_dir).as_posix()})

    # TODO: read external links (GitHub, etc.) from properdocs.yml
    # so consuming projects don't have to fork this hook to change them.
    config["nav"] = [
        {"Home": "index.md"},
        *collection_entries,
        {"GitHub": "https://github.com/zby/commonplace"},
    ]
    return config


def _agentic_systems_entry(docs_dir: Path) -> dict:
    # The mkdocs theme renders one dropdown cleanly on desktop and mobile.
    # Keep topics one click away on their index rather than nesting dropdowns.
    destinations = [
        ("Overview", "agentic-systems/README.md"),
        ("Research Topics", "agentic-systems/topics/README.md"),
        ("Comparisons", "agentic-systems/comparisons/README.md"),
        ("Systems Directory", "agentic-system-analyses/current-analyses.md"),
        ("Methods & Data", "agentic-systems/methods.md"),
    ]
    entries = []
    for label, target in destinations:
        source = "agentic-system-analyses/README.md" if label == "Systems Directory" else target
        if (docs_dir / source).exists():
            entries.append({label: target})
    return {"Agentic Systems": entries}


def _cell(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _relative_link(target: Path, start: Path) -> str:
    """A Markdown link target, with "/" on every platform."""
    return Path(os.path.relpath(target, start)).as_posix()


def _lens_listing(lens: str, analyses, lens_dir: Path) -> str:
    companions = LENS_COMPANIONS.get(lens, {})
    header = ["System", f"{LENSES[lens]} account", *companions.values()]
    lines = [f"# {LENSES[lens]}: current analyses", "",
             "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for analysis in analyses:
        member = analysis.roles[lens]
        href = _relative_link(member.path, lens_dir)
        cells = [_cell(analysis.overview.frontmatter["system"]),
                 f"[{_cell(member.frontmatter.get('description', lens))}]({href})"]
        cells += [f"[{label.lower()}]({_relative_link(analysis.roles[role].path, lens_dir)})"
                  for role, label in companions.items()]
        lines.append("| " + " | ".join(cells) + " |")
    if not analyses:
        lines += ["", "No current analyses. Regeneration is separately commissioned."]
    return "\n".join(lines) + "\n"


def _replace_generated(files, config, src_uri: str, content: str) -> None:
    for existing in list(files):
        if existing.src_uri == src_uri:
            files.remove(existing)
    files.append(File.generated(config, src_uri, content=content, inclusion=InclusionLevel.INCLUDED))


# Redirect plugins snapshot documentation pages at their default-priority
# on_files event. Materialize virtual pages first so their old URLs get HTML
# redirects too, rather than a warning and no redirect file at post-build.
@event_priority(50)
def on_files(files, config):
    """Generate directory, analysis and tag listings and link the published guides to them.

    Content comes from the same lib generation the retired
    commonplace-refresh-indexes command used, but stays in memory: the pages
    exist only in the built site. A stale on-disk dir-index.md (gitignored
    leftover) is replaced by the generated version.
    """
    _exclude_marked_subtrees(files, Path(config["docs_dir"]).resolve())
    docs_dir = Path(config["docs_dir"]).resolve()
    root = docs_dir.parent
    published_paths = {
        Path(file.abs_src_path).resolve()
        for file in files.documentation_pages()
        if file.abs_src_path is not None
    }

    pages = index_directory.collect_site_index_pages(
        root, include=lambda path: path.resolve() in published_paths,
    )
    for output_path, content in pages:
        src_uri = output_path.relative_to(docs_dir).as_posix()
        stale = files.get_file_from_path(src_uri)
        if stale is not None:
            files.remove(stale)
        files.append(
            File.generated(
                config,
                src_uri,
                content=content,
                inclusion=InclusionLevel.INCLUDED,
            )
        )
        _link_from_readme(files, src_uri, "Complete file listing")

        # A directory URL resolves through index.html.  Authored README.md
        # already occupies that slot when present; otherwise expose the same
        # generated listing there as a build-time alias.  Keep dir-index.md as
        # the named generated artifact so existing links and redirect targets
        # remain stable.
        if output_path.name == "dir-index.md":
            directory = output_path.parent
            if not (directory / "README.md").is_file() and not (directory / "index.md").is_file():
                alias_uri = output_path.relative_to(docs_dir).with_name("index.md").as_posix()
                if files.get_file_from_path(alias_uri) is None:
                    files.append(
                        File.generated(
                            config,
                            alias_uri,
                            content=content,
                            inclusion=InclusionLevel.INCLUDED,
                        )
                    )

    collection = docs_dir / "agentic-system-analyses"
    if collection.is_dir():
        from commonplace.lib.agentic_analysis.analyses import current_analyses
        analyses = current_analyses(root)
        lines = ["# Current agentic-system analyses", "",
                 "| System | Description | Boundary | Run | Date | Evidence |", "|---|---|---|---|---|---|"]
        for analysis in analyses:
            data = analysis.overview.frontmatter
            href = analysis.overview.path.relative_to(collection).as_posix()
            values = [f"[{_cell(data['system'])}]({href})", *[_cell(data[key]) for key in
                      ("description", "reviewed-boundary", "run-id", "run-date", "evidence-tier")]]
            lines.append("| " + " | ".join(values) + " |")
        if len(lines) == 4:
            lines += ["", "No current analyses. Regeneration is separately commissioned."]
        _replace_generated(files, config, "agentic-system-analyses/current-analyses.md", "\n".join(lines) + "\n")
        _link_from_readme(files, "agentic-system-analyses/current-analyses.md", "Current analyses")
        for lens in LENSES:
            lens_dir = docs_dir / LENS_ROOT / lens
            if (lens_dir / "README.md").exists():
                _replace_generated(files, config, (LENS_ROOT / lens / "systems.md").as_posix(),
                                   _lens_listing(lens, analyses, lens_dir.resolve()))
                _link_from_readme(files, (LENS_ROOT / lens / "systems.md").as_posix(), "Current analyses")

    space = _tag_space(root)
    for tag, head in space.heads.items():
        if head.parent != docs_dir / "tags" or head not in published_paths:
            continue
        source = files.get_file_from_path(head.relative_to(docs_dir).as_posix())
        document, _ = parse_document(source.content_string)
        if document is None or (document.frontmatter or {}).get("type") != index_generated.TAG_README_TYPE:
            continue
        link, listing = index_generated.tag_members_page(tag, tag_space=space, published=published_paths.__contains__)
        _replace_generated(files, config, f"tags/{tag}-members.md", listing)
        _append_navigation(source, link)
    # Generated files must obey the same boundary as authored pages/assets.
    _exclude_marked_subtrees(files, docs_dir)
    return files


def _exclude_marked_subtrees(files, docs_dir: Path) -> None:
    marked: dict[Path, bool] = {}

    def is_marked(directory: Path) -> bool:
        if directory not in marked:
            marked[directory] = (directory / VALIDATION_IGNORE_MARKER).exists() or (
                directory != docs_dir and is_marked(directory.parent))
        return marked[directory]

    for file in files:
        # src_uri also identifies generated files, which have no source path.
        directory = (docs_dir / file.src_uri).resolve().parent
        if directory.is_relative_to(docs_dir) and is_marked(directory):
            file.inclusion = InclusionLevel.EXCLUDED


@cache
def _tag_space(root: Path) -> index_generated.TagSpace:
    """Per-build cache of one tag-space scan."""
    return index_generated.collect_tag_space(root)


def _root_for(config) -> Path | None:
    if config is None:
        return None
    return Path(config["docs_dir"]).resolve().parent


def _append_navigation(source: File, link: str) -> None:
    """Augment the build's Markdown input, shared by HTML and the .md companion."""
    source.content_bytes += f"\n\n{link}\n".encode()


def _link_from_readme(files, listing_uri: str, label: str) -> None:
    target = Path(listing_uri)
    readme = files.get_file_from_path(target.with_name("README.md").as_posix())
    if readme is not None and readme.inclusion.is_included():
        href = f"./{target.name}"
        if not {href, target.name}.intersection(find_markdown_links(readme.content_string)):
            _append_navigation(readme, f"[{label}]({href}) *(generated at build time)*")


def _tag_link(tag: str, note_dir: Path, root: Path | None) -> str:
    """Link a tag to its head when the head exists; otherwise plain text."""
    if root is not None:
        head = _tag_space(root).heads.get(tag)
        if head is not None:
            return f"[{tag}]({_relative_link(head, note_dir.resolve())})"
    return tag


def _outbound_links_table(entries) -> str | None:
    """A contract's `outbound-links` field as a Markdown table, or None if unreadable."""
    if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
        return None
    rows = ["| label | destinations | reader need |", "|---|---|---|"]
    for entry in entries:
        destinations = entry.get("destinations")
        if isinstance(destinations, list):
            destinations = ", ".join(str(item) for item in destinations)
        rows.append(f"| `{_cell(entry.get('label', ''))}` | {_cell(destinations or '')} "
                    f"| {_cell(entry.get('reader-need', ''))} |")
    return "\n".join(rows)


def _with_outbound_links(markdown: str, entries) -> str:
    """Show the declared labels where a body table used to be: at the end of the
    "Outbound links" section, or in a new section at the end of the page."""
    table = _outbound_links_table(entries)
    if table is None:
        return markdown
    block = (f"\n*Permitted footer labels, from the `outbound-links` field:*\n\n{table}\n" if entries
             else "\n*The `outbound-links` field permits no footer label.*\n")
    section = re.search(r"^## +Outbound links.*$", markdown, flags=re.MULTILINE | re.IGNORECASE)
    if section is None:
        return f"{markdown.rstrip()}\n\n## Outbound links\n{block}"
    following = re.compile(r"^## ", flags=re.MULTILINE).search(markdown, section.end())
    end = following.start() if following else len(markdown)
    return f"{markdown[:end].rstrip()}\n{block}\n{markdown[end:]}"


def on_page_markdown(markdown: str, page, config=None, **kwargs) -> str:
    install_site_links(page, config, kwargs.get("files"))
    meta = page.meta or {}
    if meta.get("type") == COLLECTION_CONTRACT_TYPE and "outbound-links" in meta:
        markdown = _with_outbound_links(markdown, meta["outbound-links"])

    status = meta.get("status")
    user_verified = meta.get("user-verified") is True
    note_type = meta.get("type")
    tags = meta.get("tags", [])
    if not status and not user_verified and not note_type and not tags:
        return markdown

    parts = []
    if note_type:
        parts.append(f"**Type:** {note_type}")
    if status:
        parts.append(f"**Status:** {status}")
    if user_verified:
        parts.append("**User verified:** yes")

    if tags:
        source = page.file.abs_src_path or Path(config["docs_dir"]) / page.file.src_uri
        note_dir = Path(source).parent
        root = _root_for(config)
        parts.append(
            "**Tags:** " + ", ".join(_tag_link(tag, note_dir, root) for tag in tags)
        )

    badge_line = " · ".join(parts)

    # Insert after the first heading. A function replacement keeps "\" in page values literal.
    return re.sub(
        r"(^# .+\n)",
        lambda match: f"{match.group(1)}\n{badge_line}\n",
        markdown,
        count=1,
        flags=re.MULTILINE,
    )
