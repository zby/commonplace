"""Deterministic validation rules for KB artifacts and repository invariants."""

from __future__ import annotations

import hashlib
import re
import subprocess
from collections.abc import Callable, Collection, Mapping
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema.exceptions import ValidationError

from commonplace.lib import answers, frontmatter
from commonplace.lib.directory_artifact import (
    MANIFEST_NAME,
    DirectoryArtifact,
    load_directory_artifact,
    member_paths,
)
from commonplace.lib.directory_layout import Finding, layout_findings
from commonplace.lib.index_generated import (
    TagCatalog,
    collect_tag_catalog,
    head_path,
    tag_for_head,
    tags_collection,
)
from commonplace.lib.naming import (
    COLLECTION_CONTRACT_TYPE,
    MAX_NOTE_SLUG_LENGTH,
    MAX_NOTE_TITLE_LENGTH,
    WRITE_BRIEF_TYPE,
    is_write_brief_path,
    write_brief_name_for,
    write_brief_target_for,
)
from commonplace.lib.note_parser import (
    ParsedDocument,
    blank_fenced_code_blocks,
    find_markdown_links,
    find_markdown_links_with_text,
    parse_document,
)
from commonplace.lib.project_paths import (
    collection_for_path,
    is_collection_dir,
    is_collection_metadata,
    is_type_definition_content,
    iter_validation_markdown_files,
    kb_root,
    walk_validation,
)
from commonplace.lib.quote_grounding import SnapshotPin, resolve_citations
from commonplace.lib.quote_matching import (
    match_quote,
    parse_blockquotes,
)
from commonplace.lib.quote_verification import (
    INGEST_QUOTES_HEADING_RE,
    NEXT_H2_RE,
    QuoteResult,
    ingest_normalization,
    ingest_quotes_section,
    parse_prose_citations,
    verify_content,
)
from commonplace.lib.type_resolver import (
    CriterionSnapshot,
    TypeProfile,
    canonical_type_identity,
    resolve_type,
    resolve_type_definition,
    validate_instance,
)

TAG_README_TYPE = "types/tag-readme.md"
# Weight gates for tag-readme artifacts: the type contract is that a tag's
# curated head stays a cheap whole-read surface (ADR 026). Bytes gate; entry
# count is reported as diagnosis only.
TAG_README_SOFT_BYTES = 8 * 1024
TAG_README_HARD_BYTES = 16 * 1024
# Validator messages must name the fixing instruction so the maintenance loop
# is self-routing (ADR 026).
_TAG_README_FIX_HINT = "see kb/instructions/maintain-curated-indexes.md"

# Artifact-side grounding bound (ADR 122): a collection contract that sets
# this field limits how many distinct tracked sources each of its artifacts
# may cite without a verified verbatim quotation paired to each, so that the
# artifact's grounding review fits one pass. Note links are exempt;
# `(snapshot required)` sources always count.
UNQUOTED_SOURCE_LIMIT_FIELD = "unquoted-source-limit"
_UNQUOTED_SOURCES_FIX_HINT = (
    "quote the supporting passage verbatim via cp-skill-ground, or split the claim"
)

# Footer link permissions: a collection contract that declares this field
# lists each label permitted under the `Relevant Notes` footer with the
# destinations where it is permitted. Absent means the footers cannot be
# checked; an empty list permits no label.
OUTBOUND_LINKS_FIELD = "outbound-links"
_OUTBOUND_LINK_KEYS = frozenset({"label", "destinations", "reader-need"})

_OPERATIONAL_RESULT_TYPES = frozenset({"review-result", "edit-result"})

# Generated connect reports preserve the complete source-artifact stem and add
# `.connect` for a stable, reversible mapping. Exempting that derived filename
# assumes these reports remain disposable and gitignored; applying a special
# validator rule is design debt, not a good general naming scheme. The next
# report-filename redesign should budget for suffixes and remove this exception.
# A write brief's name is derived from its target's stem (ADR 092), so the
# target's slug limit already bounds it.
_NOTE_SLUG_LIMIT_EXEMPT_TYPES = frozenset({"connect-report", "write-brief"})

_PROPOSAL_ARCHIVE_RELATIVE_PATH = Path("kb/reference/proposals/archive")
_ADR_ROOT_RELATIVE_PATH = Path("kb/reference/adr")
ADR_TYPE = "reference/types/adr.md"
_ADR_SUPERSEDED_STATUSES = frozenset({"superseded", "deprecated"})


# A schema violation fails by default — the schema is the contract, so breaking a
# constraint blocks unless its author explicitly opts down. A subschema lowers its
# own severity with `severity: warn` (read from error.schema below), optionally
# keyed by a stable `ruleId` so it can be re-leveled or referenced later. This is
# the Spectral/Schematron pattern (severity authored on an identified rule); see
# kb/reference/adr/024-schema-severity-is-per-constraint-fail-by-default.md.
_DEFAULT_SCHEMA_SEVERITY = "fail"


@dataclass
class CheckResults:
    note_type: str
    passes: list[str] = field(default_factory=list)
    warns: list[str] = field(default_factory=list)
    fails: list[str] = field(default_factory=list)
    infos: list[str] = field(default_factory=list)
    # What a check could not judge, so a clean result is not read as coverage.
    unchecked: list[str] = field(default_factory=list)


@dataclass
class ParsedNote:
    path: Path
    content: str
    note_type: str
    profile: TypeProfile
    document: ParsedDocument


@dataclass(frozen=True)
class LoadedDocument:
    content: str
    document: ParsedDocument | None
    error: str | None


@dataclass(frozen=True)
class OutboundLinks:
    """The `outbound-links` declaration of the contract governing one artifact."""

    contract: Path
    # Label -> permitted destinations; None when the field is absent or unreadable.
    permissions: dict[str, tuple[str, ...]] | None
    error: str | None = None


def parse_outbound_links(value: object) -> tuple[dict[str, tuple[str, ...]] | None, str | None]:
    """Read an `outbound-links` value into label permissions, or say why it cannot be read."""
    if not isinstance(value, list):
        return None, "must be a list of entries"
    permissions: dict[str, tuple[str, ...]] = {}
    for index, entry in enumerate(value, 1):
        if not isinstance(entry, dict) or set(entry) != _OUTBOUND_LINK_KEYS:
            return None, f"entry {index} must have exactly the keys label, destinations, reader-need"
        label, destinations, need = entry["label"], entry["destinations"], entry["reader-need"]
        if not (isinstance(label, str) and label.strip() and isinstance(need, str) and need.strip()):
            return None, f"entry {index} needs a non-empty label and reader-need"
        if not (isinstance(destinations, list) and destinations
                and all(isinstance(item, str) and item.strip() for item in destinations)):
            return None, f"entry {index} ({label}) needs a non-empty list of destinations"
        if label in permissions:
            return None, f"label {label!r} is declared more than once"
        permissions[label] = tuple(item.strip().removeprefix("kb/").strip("/") for item in destinations)
    return permissions, None


@dataclass
class ValidationRunResults:
    paths: tuple[Path, ...]
    results: dict[Path, CheckResults]
    collection_structure: list[tuple[Path, str]]
    collection_warnings: list[tuple[Path, str]]


@dataclass
class ValidationRun:
    """Run deterministic checks over one target with shared parse/index caches."""

    repo_root: Path
    paths: tuple[Path, ...]
    collection: Path | None = None
    content_overrides: dict[Path, str | bytes] = field(default_factory=dict)
    # Explicit snapshots replace discovery; unrelated on-disk members are not inputs.
    member_snapshots: dict[Path, dict[str, bytes]] = field(default_factory=dict)
    criteria: CriterionSnapshot | None = None
    # Exact boundary source declaration authorizing local frozen inspection.
    frozen_source: Mapping[str, object] | None = None
    # The run parameters and run-id that run identity fields must equal.
    run_values: Mapping[str, str] | None = None
    assume_authored: bool = False
    _override_paths: dict[Path, Path] = field(default_factory=dict, init=False)
    _bytes: dict[Path, bytes] = field(default_factory=dict, init=False)
    _results: dict[Path, CheckResults] = field(default_factory=dict, init=False)
    _evaluating: list[Path] = field(default_factory=list, init=False)
    _artifacts: dict[Path, DirectoryArtifact] = field(default_factory=dict, init=False)
    _documents: dict[Path, LoadedDocument] = field(default_factory=dict, init=False)
    _notes: dict[Path, tuple[ParsedNote | None, str | None]] = field(
        default_factory=dict, init=False
    )
    _tag_catalog: TagCatalog | None = field(default=None, init=False)
    _git_ignored: dict[Path, bool] = field(default_factory=dict, init=False)
    _verbatim_quotes: dict[Path, list[QuoteResult]] = field(
        default_factory=dict, init=False
    )
    _snapshot_dirs: dict[Path, SnapshotDirectory] = field(
        default_factory=dict, init=False
    )

    def __post_init__(self) -> None:
        self.repo_root = self.repo_root.resolve()
        if self.collection is not None:
            self.collection = self.collection.resolve()
        self.member_snapshots = {
            path.resolve(): dict(members) for path, members in self.member_snapshots.items()
        }
        for directory, members in self.member_snapshots.items():
            member_paths(directory, names=members)  # Reject escapes before adding byte overrides.
            self.content_overrides.update({directory / name: data for name, data in members.items()})
        overrides = {}
        for path, content in self.content_overrides.items():
            key = self._resolve(path)
            self._override_paths[path] = self._override_paths[key] = key
            overrides[key] = content
        self.content_overrides = overrides
        self.paths = tuple(
            self._resolve(path.parent if path.name == MANIFEST_NAME else path) for path in self.paths
        )

    def _resolve(self, path: Path) -> Path:
        # A supplied file can be absent on disk. Keep its identity fixed while
        # validating it, even if another writer creates its parent directory.
        key = self._override_paths.get(path)
        return key if key is not None else path.resolve()

    def read_bytes(self, path: Path) -> bytes:
        """One exact-byte snapshot shared by hashing, parsing and workflow checks."""
        key = self._resolve(path)
        if key not in self._bytes:
            content = self.content_overrides.get(key)
            if content is None and self.criteria is not None:
                content = self.criteria.read(key)
            self._bytes[key] = (
                content.encode("utf-8") if isinstance(content, str)
                else content if content is not None else key.read_bytes()
            )
        return self._bytes[key]

    def artifact(self, directory: Path) -> DirectoryArtifact:
        key = directory.resolve()
        if key not in self._artifacts:
            self._artifacts[key] = load_directory_artifact(
                key, read=self.read_bytes, supplied_paths=self.content_overrides,
                member_names=self.member_snapshots.get(key), parse=self.require_document,
            )
        return self._artifacts[key]

    def require_document(self, path: Path) -> ParsedDocument:
        loaded = self.load_document(path)
        if loaded.document is None:
            raise ValueError(f"{path.name}: {loaded.error}")
        return loaded.document

    def load_document(self, path: Path) -> LoadedDocument:
        """Read and parse one Markdown artifact at most once during this run."""
        key = self._resolve(path)
        if key in self._documents:
            return self._documents[key]
        # Windows editors and checkouts write CRLF; checks match LF text. Hashing reads exact bytes.
        content = self.read_bytes(key).decode("utf-8").replace("\r\n", "\n")
        document, error = parse_document(content)
        loaded = LoadedDocument(content=content, document=document, error=error)
        self._documents[key] = loaded
        return loaded

    def load_frontmatter(self, path: Path) -> frontmatter.FrontmatterResult:
        """Serve type-spec frontmatter from this run's parse cache."""
        if self.criteria is not None:
            return self.criteria.frontmatter(path)
        loaded = self.load_document(path)
        if loaded.error:
            return frontmatter.FrontmatterResult(errors=[loaded.error])
        assert loaded.document is not None
        return frontmatter.FrontmatterResult(data=loaded.document.frontmatter or {})

    def parse_note(self, path: Path) -> tuple[ParsedNote | None, str | None]:
        """Resolve a cached parsed document's type for deterministic validation."""
        key = self._resolve(path)
        if key in self._notes:
            return self._notes[key]
        loaded = self.load_document(key)
        if loaded.error:
            result = (None, loaded.error)
            self._notes[key] = result
            return result
        assert loaded.document is not None

        try:
            profile = resolve_type(
                key,
                loaded.document.frontmatter,
                repo_root=self.repo_root,
                load_frontmatter=self.load_frontmatter,
                criteria=self.criteria,
            )
        except (FileNotFoundError, TypeError, ValueError) as exc:
            result = (None, str(exc))
            self._notes[key] = result
            return result

        result = (
            ParsedNote(
                path=key,
                content=loaded.content,
                note_type=profile.type_name,
                profile=profile,
                document=loaded.document,
            ),
            None,
        )
        self._notes[key] = result
        return result

    def unquoted_source_limit(self, path: Path) -> int | None:
        """The `unquoted-source-limit` the path's collection contract sets, if any."""
        try:
            collection = collection_for_path(path, self.repo_root)
        except ValueError:
            return None
        result = self.load_frontmatter(collection / "COLLECTION.md")
        limit = result.data.get(UNQUOTED_SOURCE_LIMIT_FIELD) if result.data else None
        return limit if isinstance(limit, int) and not isinstance(limit, bool) else None

    def outbound_links(self, path: Path) -> OutboundLinks | None:
        """The `outbound-links` declaration governing path, or None outside any collection.

        The governing contract is the nearest `COLLECTION.md` of the contract
        type other than path itself. Review results keep their criterion's name,
        so a `COLLECTION.md` in the review state tree is an assessment: skip it
        unread, because pinned criteria do not hold it.
        """
        boundary = kb_root(self.repo_root).resolve()
        reviews = boundary / "workflow-state/data/current/review"
        for directory in path.resolve().parents:
            if directory == boundary or boundary not in directory.parents:
                return None
            contract = directory / "COLLECTION.md"
            if contract == path.resolve() or directory.is_relative_to(reviews) or not contract.is_file():
                continue
            data = self.load_frontmatter(contract).data or {}
            if data.get("type") != COLLECTION_CONTRACT_TYPE:
                continue
            if OUTBOUND_LINKS_FIELD not in data:
                return OutboundLinks(contract, None)
            permissions, error = parse_outbound_links(data[OUTBOUND_LINKS_FIELD])
            return OutboundLinks(contract, permissions, error)
        return None

    def tag_catalog(self) -> TagCatalog:
        """Read collection roots and head filenames once; validation does not need member lists."""
        if self._tag_catalog is None:
            self._tag_catalog = collect_tag_catalog(self.repo_root)
        return self._tag_catalog

    def verbatim_quotes(self, parsed: ParsedNote) -> list[QuoteResult]:
        """Resolve a note's verbatim quotes once for every check that reads them."""
        if parsed.path not in self._verbatim_quotes:
            if self.criteria is None:
                self._verbatim_quotes[parsed.path] = verify_content(
                    parsed.content,
                    parsed.path,
                    load_source=lambda path: self.load_document(path).content,
                )
            else:
                from commonplace.lib.quote_matching import match_quote

                quotes = []
                for citation in parse_prose_citations(parsed.content):
                    source = (parsed.path.parent / citation.source).resolve() if citation.source else None
                    error, status = citation.error, "unresolved"
                    if error is None and source is not None:
                        try:
                            content = self.read_bytes(source).decode("utf-8")
                            region = ([c.quote for c in parse_blockquotes(ingest_quotes_section(content))]
                                      if source.name.endswith(".ingest.md") else content)
                            kind = ingest_normalization(content) if source.name.endswith(".ingest.md") else "prose"
                            matched = match_quote(citation.quote, region, kind=kind)
                            status = "match" if matched.matched else "mismatch"
                            error = matched.error
                        except (OSError, UnicodeError) as exc:
                            error = f"source error: {exc}"
                    detail = error or ("source unavailable" if status == "unresolved" else "")
                    quotes.append(QuoteResult(status, parsed.path, citation.line, citation.quote or None,
                                              source, detail))
                self._verbatim_quotes[parsed.path] = quotes
        return self._verbatim_quotes[parsed.path]

    def snapshots(self, directory: Path) -> SnapshotDirectory:
        """Share one snapshot-cache scan across every check in this run."""
        key = directory.resolve()
        if key not in self._snapshot_dirs:
            self._snapshot_dirs[key] = SnapshotDirectory(key)
        return self._snapshot_dirs[key]

    def prime_git_ignored(self, paths: tuple[Path, ...]) -> None:
        """Cache which paths Git actually excludes from version control.

        Git-ignored files can still be validated explicitly. They retain the
        structural pipeline, but authored-library length limits do not apply to
        them. A missing Git executable or non-worktree root fails closed: the
        ordinary authored limits remain in force.
        """
        self._prime_git_ignored_keys(tuple(self._resolve(path) for path in paths))

    def _prime_git_ignored_keys(self, keys: tuple[Path, ...]) -> None:
        pending: dict[str, Path] = {}
        for key in keys:
            if key in self._git_ignored:
                continue
            try:
                relative = key.relative_to(self.repo_root).as_posix()
            except ValueError:
                self._git_ignored[key] = False
                continue
            pending[relative] = key

        if not pending:
            return

        for key in pending.values():
            self._git_ignored[key] = False

        try:
            result = subprocess.run(
                ["git", "check-ignore", "-z", "--stdin"],
                cwd=self.repo_root,
                check=False,
                capture_output=True,
                input="\0".join(pending) + "\0",
                text=True,
                timeout=10,
            )
        except (OSError, subprocess.SubprocessError):
            return
        if result.returncode not in {0, 1}:
            return

        for relative in result.stdout.split("\0"):
            key = pending.get(relative)
            if key is not None:
                self._git_ignored[key] = True

    def is_git_ignored(self, path: Path) -> bool:
        """Return whether Git excludes one artifact from version control."""
        if self.assume_authored:
            # A publication slot is authored even if its working directory is ignored.
            return False
        key = self._resolve(path)
        # Resolving again can change the key as other workers create directories.
        self._prime_git_ignored_keys((key,))
        return self._git_ignored[key]

    def inbound_info(self, paths: tuple[Path, ...]) -> dict[Path, bool]:
        """Build authored-link inbound presence once for this evaluation."""
        keys = tuple(self._resolve(path) for path in paths)
        inbound: dict[Path, bool] = {path: False for path in keys}
        for source in keys:
            try:
                loaded = self.load_document(source)
            except (OSError, UnicodeError, ValueError):
                continue
            if loaded.document is None:
                continue
            for link in loaded.document.links:
                target = resolve_local_link_target(source, link)
                if target is None or target.suffix != ".md":
                    continue
                if target == source or (is_write_brief_path(source) and target == write_brief_target_for(source)):
                    continue
                if target in inbound:
                    inbound[target] = True

        return inbound

    def validate(self, path: Path) -> CheckResults:
        key = self._resolve(path)
        if key.name == MANIFEST_NAME:
            key = key.parent
        if key in self._results:
            return self._results[key]
        if key in self._evaluating:
            cycle = " -> ".join(str(p) for p in [*self._evaluating, key])
            return CheckResults("unknown", fails=[f"[base] dependency cycle: {cycle}"])
        self._evaluating.append(key)
        try:
            if key.is_dir() or key / MANIFEST_NAME in self.content_overrides:
                result = self._validate_artifact(key)
            else:
                parsed, parse_error = self.parse_note(key)
                if parse_error:
                    result = CheckResults("unknown", fails=[f"[base] {parse_error}"])
                else:
                    assert parsed is not None
                    result = _validate_parsed_note(parsed, run=self)
            self._results[key] = result
            return result
        except (OSError, UnicodeError, ValueError, TypeError) as exc:
            result = CheckResults("unknown", fails=[f"[base] {exc}"])
            self._results[key] = result
            return result
        finally:
            self._evaluating.pop()

    def artifact_profile(self, directory: Path) -> TypeProfile:
        return resolve_type(
            directory / MANIFEST_NAME, self.artifact(directory).manifest,
            repo_root=self.repo_root, load_frontmatter=self.load_frontmatter,
            criteria=self.criteria,
        )

    def artifact_findings(self, directory: Path) -> list[Finding]:
        """Layout and relation findings over the members present, by role.

        They do not wait for the schema: an incomplete working instance gets
        its absent members as findings and its relations checked as far as
        its members reach.
        """
        artifact = self.artifact(directory)
        profile = self.artifact_profile(directory)
        findings = []
        if profile.layout is not None:
            findings += layout_findings(profile.layout, {
                name: member.document for name, member in artifact.members.items()
            }, self.run_values)
        for rule in _DIRECTORY_TYPE_RULES.get(profile.type_path, []):
            findings += rule(artifact, layout=profile.layout, run=self)
        return findings

    def _validate_artifact(self, directory: Path) -> CheckResults:
        results = CheckResults("unknown")
        # A bad manifest must not suppress the ordinary member checks.
        paths = member_paths(
            directory, self.content_overrides, names=self.member_snapshots.get(directory.resolve()),
        )
        if self.criteria is None:
            # Resolve all members' ignore status with one Git process, not one per note.
            self.prime_git_ignored(tuple(path for path in paths if not path.is_symlink()))
        for path in paths:
            if path.is_symlink():
                results.fails.append(f"[base] member {path.name}: symlinks are not supported")
                continue
            _merge_labelled(results, self.validate(path), f"member {path.name}")
        try:
            artifact = self.artifact(directory)
            profile = self.artifact_profile(directory)
            results.note_type = profile.type_path
            if profile.schema is None:
                raise ValueError("directory artifact type must define a shared schema")
            errors = validate_instance(profile, artifact.validation_object())
            for error in errors:
                severity, message = _schema_error_message(error)
                getattr(results, "fails" if severity == "fail" else "warns").append(
                    f"[schema] {message}"
                )
            if not errors:
                results.passes.append("[schema] directory artifact requirements satisfied")
            findings = self.artifact_findings(directory)
            for finding in findings:
                (results.infos if finding.info else results.warns if finding.warn else results.fails).append(
                    f"[type: {profile.type_name}] {finding.render()}")
            failing = [finding for finding in findings if not finding.info]
            if not failing and (profile.layout is not None or _DIRECTORY_TYPE_RULES.get(profile.type_path)):
                results.passes.append(f"[type: {profile.type_name}] members, roles and relations satisfied")
        except (OSError, UnicodeError, ValueError, TypeError) as exc:
            results.fails.append(f"[base] artifact: {exc}")
        return results

    def evaluate(self) -> ValidationRunResults:
        """Evaluate the requested anchors in this run."""
        notes = tuple(path for path in self.paths if path.suffix == ".md" and not path.is_dir())
        paths = self.paths
        directories = {path for path in paths if path.is_dir()}
        paths = tuple(dict.fromkeys(
            path for path in paths if path.parent not in directories or path.is_dir()
        ))
        self.prime_git_ignored(paths)
        inbound = self.inbound_info(notes) if self.collection is not None else {}
        results: dict[Path, CheckResults] = {}

        for path in paths:
            result = self.validate(path)
            if (
                self.collection is not None
                and path in inbound
                and not inbound[path]
                and result.note_type not in {"text", "type-spec", "write-brief"}
            ):
                try:
                    scope = self.collection.relative_to(self.repo_root).as_posix()
                except ValueError:
                    scope = str(self.collection)
                result.infos.append(f"orphan check: no inbound links found in {scope}")
            results[path] = result

        structure = (
            validate_collection_structure(self.collection, repo_root=self.repo_root)
            if self.collection is not None
            else []
        )
        collection_warnings = (
            validate_source_snapshot_cache(
                self.collection,
                repo_root=self.repo_root,
                snapshots=self.snapshots(self.collection / ".snapshots"),
            )
            if self.collection is not None
            else []
        )
        if self.collection is not None:
            # Any path inside the target directory reaches its governing contract.
            declaration = self.outbound_links(self.collection / "_")
            if declaration is not None and declaration.error is not None:
                collection_warnings.append((
                    declaration.contract,
                    f"{OUTBOUND_LINKS_FIELD}: unreadable field, footer labels not checked: {declaration.error}",
                ))
        return ValidationRunResults(
            paths=paths,
            results=results,
            collection_structure=structure,
            collection_warnings=collection_warnings,
        )


# Type-specific validation rules, registered per canonical type path so adding a
# cross-file validator is a function plus a registration, not another branch
# in validate_note. Rules run after the generic checks and before schema
# validation, in registration order.
TypeRule = Callable[..., None]

_TYPE_RULES: dict[str, list[TypeRule]] = {}
_DIRECTORY_TYPE_RULES: dict[str, list[TypeRule]] = {}


def directory_type_rule(type_path: str) -> Callable[[TypeRule], TypeRule]:
    def register(rule: TypeRule) -> TypeRule:
        _DIRECTORY_TYPE_RULES.setdefault(type_path, []).append(rule)
        return rule
    return register



# A member type's identifier grammar: the identifiers a document body declares,
# in order. A correction keeps every identifier its accepted version declared.
DeclarationGrammar = Callable[[str], list[str]]
_DECLARATION_GRAMMARS: dict[str, DeclarationGrammar] = {}


def declaration_grammar(*type_paths: str) -> Callable[[DeclarationGrammar], DeclarationGrammar]:
    """Register the function that reads the identifiers a body of these types declares."""

    def register(grammar: DeclarationGrammar) -> DeclarationGrammar:
        for type_path in type_paths:
            _DECLARATION_GRAMMARS[type_path] = grammar
        return grammar

    return register


def dropped_declarations(type_path: str, incumbent: bytes, draft: bytes) -> list[str]:
    """Identifiers the accepted version declared that the draft does not, by the type's grammar."""
    grammar = _DECLARATION_GRAMMARS.get(type_path)
    if grammar is None:
        return []
    bodies = []
    for data in (incumbent, draft):
        document, _ = parse_document(data.decode("utf-8", errors="replace"))
        bodies.append(document.body if document is not None else "")
    return sorted(set(grammar(bodies[0])) - set(grammar(bodies[1])))


def type_rule(*type_paths: str) -> Callable[[TypeRule], TypeRule]:
    """Register a rule for the given canonical type paths."""

    def register(rule: TypeRule) -> TypeRule:
        for type_path in type_paths:
            _TYPE_RULES.setdefault(type_path, []).append(rule)
        return rule

    return register


def validate_title_and_slug(
    results: CheckResults,
    path: Path,
    document: ParsedDocument,
    *,
    note_type: str,
    git_ignored: bool,
) -> None:
    title = document.title.strip()
    title_length = len(title)
    slug_length = len(path.stem)

    if git_ignored or note_type in _OPERATIONAL_RESULT_TYPES:
        reason = "git-ignored artifact" if git_ignored else note_type
        exemption = f"({reason}; authored-artifact limit not applied)"
        results.passes.append(f"title: {title_length} chars {exemption}")
        results.passes.append(f"filename slug: {slug_length} chars {exemption}")
        return

    if title_length > MAX_NOTE_TITLE_LENGTH:
        results.fails.append(
            f"title: {title_length} chars exceeds limit of {MAX_NOTE_TITLE_LENGTH}"
        )
    else:
        results.passes.append(
            f"title: {title_length} chars (within {MAX_NOTE_TITLE_LENGTH}-char limit)"
        )

    if note_type in _NOTE_SLUG_LIMIT_EXEMPT_TYPES:
        results.passes.append(
            f"filename slug: {slug_length} chars "
            f"(derived {note_type} name; authored-artifact limit not applied)"
        )
    elif slug_length > MAX_NOTE_SLUG_LENGTH:
        results.fails.append(
            f"filename slug: {slug_length} chars exceeds limit of {MAX_NOTE_SLUG_LENGTH}"
        )
    else:
        results.passes.append(
            f"filename slug: {slug_length} chars (within {MAX_NOTE_SLUG_LENGTH}-char limit)"
        )


def resolve_local_link_target(source: Path, link: str) -> Path | None:
    """Resolve a local relative link target with URL syntax normalized once."""
    parsed = urlsplit(link)
    if parsed.scheme or parsed.netloc:
        return None
    link_path = unquote(parsed.path)
    if not link_path or Path(link_path).is_absolute():
        return None
    return (source.parent / link_path).resolve()


def _local_link_targets(source: Path, links: tuple[str, ...]) -> dict[str, Path | None]:
    """Resolve each URL path once per document, regardless of fragment or query."""
    paths: dict[tuple[str, str, str], Path | None] = {}
    targets = {}
    for link in links:
        parsed = urlsplit(link)
        key = (parsed.scheme, parsed.netloc, unquote(parsed.path))
        if key not in paths:
            paths[key] = resolve_local_link_target(source, link)
        targets[link] = paths[key]
    return targets


def validate_links_from_document(
    results: CheckResults,
    path: Path,
    links: tuple[str, ...],
    *,
    available_paths: Collection[Path] = (),
    closed_directory: Path | None = None,
    targets: Mapping[str, Path | None] | None = None,
) -> None:
    """Resolve links against disk and normalized paths supplied by this validation run."""
    missing: list[str] = []
    targets = _local_link_targets(path, links) if targets is None else targets
    for link in links:
        target = targets[link]
        if target is None:
            continue
        in_closed_artifact = closed_directory is not None and target.parent == closed_directory
        if target not in available_paths and (in_closed_artifact or not target.exists()):
            missing.append(link)

    if missing:
        for link in missing:
            results.warns.append(f"link health: missing target {link}")
    else:
        results.passes.append("link health: all local relative links resolve")


def validate_proposal_archive_links(
    results: CheckResults,
    path: Path,
    links: tuple[str, ...],
    *,
    repo_root: Path,
    targets: Mapping[str, Path | None] | None = None,
) -> None:
    """Keep archived proposals from becoming load-bearing library sources.

    The boundary is crossed only from outside (ADR 056): a link from one
    archived file to another stays inside the frozen set and re-admits
    nothing to the frontier, so archive-internal links are not checked here.
    """
    source = path.resolve()
    kb = kb_root(repo_root).resolve()
    archive = (repo_root / _PROPOSAL_ARCHIVE_RELATIVE_PATH).resolve()
    archive_readme = archive / "README.md"
    work = kb / "work"

    for exempt_root in (work, archive):
        try:
            source.relative_to(exempt_root)
            return
        except ValueError:
            pass

    if source == archive_readme:
        return

    try:
        collection_for_path(source, repo_root)
    except ValueError:
        if not is_type_definition_content(source, kb):
            return

    forbidden: list[str] = []
    targets = _local_link_targets(source, links) if targets is None else targets
    for link in links:
        target = targets[link]
        if target is None or target == archive_readme:
            continue
        try:
            target.relative_to(archive)
        except ValueError:
            continue
        forbidden.append(link)

    if forbidden:
        for link in forbidden:
            results.fails.append(
                "proposal archive boundary: library artifact links to "
                f"archived proposal {link}"
            )
    else:
        results.passes.append(
            "proposal archive boundary: no links to archived proposal files"
        )


def validate_quote_citations(results: CheckResults, content: str) -> None:
    """Shape-check quote-anchored citations (a blockquote + `> ---` attribution).

    Main-review publication resolves generated quote anchors against its frozen
    source. The source is not retained in the KB, so standing validation only
    confirms that each citation is well-formed and names a source.
    """
    citations = parse_blockquotes(content)
    flagged = 0
    for citation in citations:
        problems = []
        if citation.error:
            problems.append(f"source error: {citation.error}")
        if not citation.quote.strip():
            problems.append("no quoted text above the attribution")
        if problems:
            flagged += 1
            results.warns.append(
                "quote-anchored citation: " + "; ".join(problems)
                + f": > --- {citation.attribution}"
            )
    if citations and not flagged:
        results.passes.append(f"quote-anchored citations: {len(citations)} well-formed")


def validate_verbatim_quotes(
    results: CheckResults, quote_results: list[QuoteResult]
) -> None:
    """Resolve `verbatim`-marked quotations against the sources they cite.

    A `verbatim` citation claims a quoted span is copied exactly from a linked
    source retained in the KB. That is mechanically decidable, so leaving it
    hand-trusted is the state the derived-copy rule forbids: a false `verbatim`
    claim is a false copy, and false copies fail rather than warn.

    `unresolved` candidates are reported only in notes that demonstrably use the
    convention (they carry at least one resolvable verbatim quote). Prose that
    merely discusses verbatim citation near a link would otherwise warn in every
    KB that never adopted the convention, and a check that cries wolf teaches
    authors to ignore it — which is the failure this check exists to prevent.
    """
    if not quote_results:
        return

    resolved = [r for r in quote_results if r.status in ("match", "mismatch")]
    mismatches = [r for r in quote_results if r.status == "mismatch"]
    matches = [r for r in quote_results if r.status == "match"]

    for result in mismatches:
        source = result.source.name if result.source else "linked source"
        results.fails.append(
            f"verbatim quote: {result.detail} in {source} (line {result.line}): {result.quote!r}"
        )

    if resolved:
        for result in (r for r in quote_results if r.status == "unresolved"):
            results.warns.append(
                f"verbatim quote: {result.detail} (line {result.line})"
            )

    if matches and not mismatches:
        results.passes.append(
            f"verbatim quotes: {len(matches)} resolve against their cited sources"
        )


EMPTY_INGEST_QUOTES_SENTENCE = "No source quotes have been retained yet."
SNAPSHOT_REQUIRED_MARKER = "(snapshot required)"
SNAPSHOT_SHA256_RE = re.compile(
    r"^snapshot_sha256:\s*(?P<checksum>[0-9a-f]{64})\s*$",
    re.MULTILINE,
)
ORIGINAL_SNAPSHOT_SHA256_RE = re.compile(
    r"^original_snapshot_sha256:\s*(?P<checksum>[0-9a-f]{64})\s*$",
    re.MULTILINE,
)


def name_paired_snapshot(path: Path) -> Path:
    slug = path.name[: -len(".ingest.md")]
    return path.parent / ".snapshots" / f"{slug}.md"


def _content_outside_ingest_quotes(content: str) -> str:
    heading = INGEST_QUOTES_HEADING_RE.search(content)
    if heading is None:
        return content
    next_heading = NEXT_H2_RE.search(content, heading.end())
    section_end = next_heading.start() if next_heading is not None else len(content)
    return content[: heading.start()] + content[section_end:]


def _display_snapshot_path(path: Path, sources_dir: Path) -> str:
    try:
        return path.resolve().relative_to(sources_dir.resolve()).as_posix()
    except ValueError:
        return str(path)


def _http_source_from_content(content: str) -> str | None:
    source = frontmatter.parse(content).data.get("source")
    if not isinstance(source, str) or not source.startswith(("http://", "https://")):
        return None
    return source


@dataclass(frozen=True)
class SnapshotFacts:
    """Identity facts of one local snapshot file: exact bytes and source URL."""

    sha256: str | None = None
    source: str | None = None
    error: str | None = None


class SnapshotDirectory:
    """Read each snapshot in one flat cache directory at most once."""

    def __init__(self, directory: Path) -> None:
        self.directory = directory
        self._facts: dict[Path, SnapshotFacts] = {}
        self._scanned = False

    def read(self, path: Path) -> SnapshotFacts:
        key = path.resolve()
        if key not in self._facts:
            try:
                data = key.read_bytes()
            except OSError as error:
                self._facts[key] = SnapshotFacts(error=str(error))
            else:
                self._facts[key] = SnapshotFacts(
                    sha256=hashlib.sha256(data).hexdigest(),
                    source=_http_source_from_content(
                        data.decode("utf-8", errors="replace")
                    ),
                )
        return self._facts[key]

    def all(self) -> dict[Path, SnapshotFacts]:
        if not self._scanned:
            for path in sorted(self.directory.glob("*.md")):
                if path.is_file():
                    self.read(path)
            self._scanned = True
        return self._facts

    def with_sha256(self, checksum: str) -> tuple[Path, ...]:
        return tuple(p for p, f in self.all().items() if f.sha256 == checksum)

    def with_source(self, source: str | None) -> tuple[Path, ...]:
        if source is None:
            return ()
        return tuple(p for p, f in self.all().items() if f.source == source)


def validate_ingest_snapshot_pairing(
    results: CheckResults,
    content: str,
    path: Path,
    *,
    snapshots: SnapshotDirectory | None = None,
) -> None:
    """Diagnose retained snapshot bytes that are not name-paired to an ingest.

    Snapshot absence remains valid because the cache is ignored. When local
    bytes are present, however, the ingest's durable checksum can distinguish a
    missing cache entry from filename drift without authorizing the alternate
    path for grounding or mutation.
    """
    recorded = SNAPSHOT_SHA256_RE.search(content)
    # A missing checksum is the ingest schema's required-field failure.
    if not path.name.endswith(".ingest.md") or recorded is None:
        return

    expected = name_paired_snapshot(path)
    if snapshots is None:
        snapshots = SnapshotDirectory(expected.parent)
    source = _http_source_from_content(content)
    checksum = recorded.group("checksum")
    shown = _display_snapshot_path(expected, path.parent)

    def located(paths: tuple[Path, ...]) -> str:
        return ", ".join(_display_snapshot_path(match, path.parent) for match in paths)

    def warn(message: str) -> None:
        results.warns.append(f"snapshot pairing: {message}")

    if expected.is_file():
        facts = snapshots.read(expected)
        if facts.error is not None:
            warn(f"{shown} is unreadable ({facts.error})")
        elif facts.sha256 == checksum:
            if source is not None and facts.source not in (None, source):
                warn(
                    f"{shown} matches snapshot_sha256 but its source URL "
                    "differs from the ingest"
                )
        elif exact := tuple(
            match for match in snapshots.with_sha256(checksum)
            if match != expected.resolve()
        ):
            warn(
                f"{shown} does not match snapshot_sha256; the exact recorded "
                f"bytes are at {located(exact)}"
            )
        else:
            by_url = snapshots.with_source(source)
            detail = f"; the source URL matches {located(by_url)}" if by_url else ""
            warn(
                f"{shown} does not match snapshot_sha256 and no exact local "
                f"match was found{detail}"
            )
        return

    exact = snapshots.with_sha256(checksum)
    if len(exact) == 1:
        warn(
            f"expected {shown} is absent; snapshot_sha256 locates the exact "
            f"recorded bytes at {located(exact)}"
        )
    elif exact:
        warn(
            f"expected {shown} is absent; snapshot_sha256 matches multiple "
            f"local files ({located(exact)})"
        )
    elif by_url := snapshots.with_source(source):
        warn(
            f"expected {shown} is absent; its source URL matches "
            f"{located(by_url)}, but snapshot_sha256 identifies different bytes"
        )


def validate_ingest_quotes(results: CheckResults, content: str, path: Path) -> None:
    """Verify attributed extracts when name-paired, checksum-pinned bytes exist.

    Missing bytes remain conditional under ADR 073, but are explicitly reported
    as unverified, never as a successful quote check. Pairing owns checksum and
    canonical-source diagnostics independently of the populated Quotes section.
    """
    if not path.name.endswith(".ingest.md"):
        return
    section = ingest_quotes_section(content)
    citations = parse_blockquotes(section)
    if not citations:
        if section.strip() and section.strip() != EMPTY_INGEST_QUOTES_SENTENCE:
            results.fails.append("source quotes: expected attributed blockquotes in Quotes section")
        return
    covered = set()
    for citation in citations:
        covered.update(range(citation.line - len(citation.quote.split("\n")) - 1, citation.line))
    if any(line.strip() and index not in covered for index, line in enumerate(section.splitlines())):
        results.fails.append("source quotes: Quotes contains text outside attributed extracts")
    outside_quotes = _content_outside_ingest_quotes(content)
    if EMPTY_INGEST_QUOTES_SENTENCE in outside_quotes:
        results.fails.append("source quotes: populated Quotes section conflicts with "
                             f"{EMPTY_INGEST_QUOTES_SENTENCE!r} elsewhere in the ingest")
    if SNAPSHOT_REQUIRED_MARKER in outside_quotes:
        results.warns.append("source quotes: populated Quotes section coexists with "
                            f"{SNAPSHOT_REQUIRED_MARKER!r}; verify the marker still names a claim "
                            "that needs broader snapshot context")
    recorded = SNAPSHOT_SHA256_RE.search(content)
    if recorded is None:
        results.fails.append("source quotes: source error: missing snapshot_sha256")
        return
    snapshot = name_paired_snapshot(path)
    # Attribution paths are repository-relative, as in analysis results. Compare
    # against the exact name-paired path even when no local snapshot is retained.
    expected_path = (Path("kb/sources/.snapshots") / snapshot.name).as_posix()
    pin = SnapshotPin(expected_path, recorded["checksum"], snapshot)
    resolutions = resolve_citations(citations, pin, kind=ingest_normalization(content))
    for resolution in resolutions:
        if resolution.status == "mismatch":
            results.fails.append(f"source quote at Quotes line {resolution.citation.line}: {resolution.detail}")
    unverified = [resolution for resolution in resolutions if resolution.status == "unverified"]
    if unverified:
        results.infos.append(f"source quotes: {len(unverified)} extracts unverified, {unverified[0].detail}")
    elif all(resolution.status == "match" for resolution in resolutions):
        results.passes.append(f"source quotes: {len(citations)} resolve against the pinned snapshot")


# Snapshot fields the ingest sets from its own reading, or may not carry at all.
def validate_snapshot_links(results: CheckResults, content: str, path: Path) -> None:
    """Warn when a file other than an ingest links into a snapshot directory.

    Snapshots are ignored by Git, so such a link resolves only on the machine
    that holds the snapshot and link health cannot see that it is broken
    elsewhere. An ingest's own check is ``validate_ingest_contract``.
    """
    if path.name.endswith(".ingest.md") or ".snapshots" in path.parts:
        return
    targets = sorted(
        {link for link in find_markdown_links(frontmatter.strip(content)) if ".snapshots/" in link}
    )
    if targets:
        results.warns.append(
            "snapshot link: links into .snapshots/, which Git ignores; "
            f"link the paired .ingest.md instead: {', '.join(targets)}"
        )


UNCOPIED_SNAPSHOT_FIELDS = frozenset(
    {"type", "description", "genre", "tags", "original_snapshot"}
)
INGEST_CONTRACT_LABEL = "ingest contract"


def _comparable_metadata(value: object) -> object:
    """Compare a YAML date with its quoted spelling as one value."""
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, str):
        text = value.strip()
        for parse in (date.fromisoformat, datetime.fromisoformat):
            try:
                return parse(text).isoformat()
            except ValueError:
                continue
        return text
    return value


def _snapshot_metadata(snapshot: Path) -> dict[str, object]:
    try:
        with snapshot.open("rb") as handle:
            head = handle.read(16384)
            parsed = frontmatter.parse(head.decode("utf-8", errors="replace"))
            if not parsed.ok:
                parsed = frontmatter.parse((head + handle.read()).decode("utf-8", errors="replace"))
    except OSError:
        return {}
    return parsed.data


def validate_ingest_contract(results: CheckResults, content: str, path: Path) -> None:
    """Warn when an ingest breaks a rule that holds for it at any time.

    These rules do not depend on the run that drafted the ingest: where Quotes
    sits, which local-only locations the report may name, and which snapshot
    fields it carries. An ingest handoff treats the same findings as failures.
    """
    if not path.name.endswith(".ingest.md"):
        return

    def warn(message: str) -> None:
        results.warns.append(f"{INGEST_CONTRACT_LABEL}: {message}")

    heading = INGEST_QUOTES_HEADING_RE.search(content)
    if heading is not None:
        following = NEXT_H2_RE.search(content, heading.end())
        next_line = "" if following is None else content[following.start() :].split("\n", 1)[0]
        if next_line.rstrip() != "## Connections Found":
            warn("the Quotes block is not immediately before '## Connections Found'")

    metadata = frontmatter.parse(content).data
    # Quote attributions name the pinned snapshot; only the analysis is checked.
    outside_quotes = _content_outside_ingest_quotes(content)
    if any(".snapshots/" in link for link in find_markdown_links(frontmatter.strip(outside_quotes))):
        warn("the report links into .snapshots/")
    if any(isinstance(value, str) and ".snapshots/" in value for value in metadata.values()):
        warn("frontmatter names a .snapshots/ path")
    if "related-systems/" in outside_quotes:
        warn("the report cites a related-systems/ checkout")
    if ".connect.md" in outside_quotes or "workflow-state/data/current/connect" in outside_quotes:
        warn("the report names the generated connect report")

    snapshot = name_paired_snapshot(path)
    if not snapshot.is_file():
        return
    for key, value in _snapshot_metadata(snapshot).items():
        if key in UNCOPIED_SNAPSHOT_FIELDS:
            continue
        # An ingest source is an http(s) URL; a urn: or file: snapshot source
        # names the reading copy's origin and has no ingest counterpart.
        if key == "source" and not str(value).startswith(("http://", "https://")):
            continue
        if key not in metadata:
            warn(f"snapshot field '{key}' was not copied")
        elif _comparable_metadata(metadata[key]) != _comparable_metadata(value):
            warn(f"'{key}' is {metadata[key]!r}, but the snapshot has {value!r}")



@type_rule("types/snapshot.md")
def _snapshot_body_rule(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    del run
    first_nonblank = next(
        (line.strip() for line in parsed.document.body.splitlines() if line.strip()),
        None,
    )
    starts_with_h1 = first_nonblank is not None and re.fullmatch(
        r"#(?!#)[ \t]+\S.*", first_nonblank
    ) is not None
    if not starts_with_h1:
        results.fails.append(
            "snapshot structure: first nonblank body line must be an H1 title"
        )
        return
    results.passes.append("snapshot structure: body starts with an H1 title")


@type_rule("agent-memory-systems/types/agent-memory-system-review.md")
def _quote_citation_rule(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun  # noqa: ARG001 - type-rule signature
) -> None:
    validate_quote_citations(results, parsed.content)


@type_rule("types/type-spec.md")
def validate_type_spec_definition(
    results: CheckResults,
    parsed: ParsedNote,
    *,
    run: ValidationRun,
) -> None:
    """Resolve this type-spec as a type definition, including its declared schema."""
    try:
        profile = resolve_type_definition(
            parsed.path,
            repo_root=run.repo_root,
            load_frontmatter=run.load_frontmatter,
            criteria=run.criteria,
        )
    except (FileNotFoundError, TypeError, ValueError) as exc:
        results.fails.append(f"type definition: {exc}")
        return

    if profile.schema_path is None:
        results.passes.append("type definition: schema is explicitly null")
    else:
        results.passes.append(
            f"type definition: declared schema resolves to "
            f"{profile.schema_path.relative_to(run.repo_root).as_posix()}"
        )


@type_rule(TAG_README_TYPE)
def validate_tag_readme(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    """Enforce the head's location, filename identity and size."""

    size = len(parsed.content.encode("utf-8"))
    entry_count = len(re.findall(r"^\s*- \[", parsed.content, re.MULTILINE))
    if size > TAG_README_HARD_BYTES:
        results.fails.append(
            f"weight gate: {size} B exceeds hard limit {TAG_README_HARD_BYTES} B "
            f"({entry_count} entries) — curate harder, split the tag, or narrow it; {_TAG_README_FIX_HINT}"
        )
    elif size > TAG_README_SOFT_BYTES:
        results.warns.append(
            f"weight gate: {size} B exceeds soft limit {TAG_README_SOFT_BYTES} B "
            f"({entry_count} entries) — plan the exit; {_TAG_README_FIX_HINT}"
        )
    else:
        results.passes.append(
            f"weight gate: {size} B within {TAG_README_SOFT_BYTES} B soft limit ({entry_count} entries)"
        )

    tag = tag_for_head(parsed.path)
    expected_dir = tags_collection(run.repo_root).resolve()
    if tag is None or parsed.path.resolve().parent != expected_dir:
        results.fails.append(
            "tag head: a head is kb/tags/<tag>-README.md and nothing else — "
            f"{parsed.path.relative_to(run.repo_root).as_posix()} is not; move it with "
            f"commonplace-relocate-note; {_TAG_README_FIX_HINT}"
        )
        return
    results.passes.append(f"tag head: names the tag `{tag}` by its filename")


@type_rule("articles/types/article.md")
def validate_article(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    """Enforce the article type's lineage contract: every source_notes path
    resolves to a file under the repo root. Field shape is the schema's job."""
    fm = parsed.document.frontmatter or {}
    source_notes = fm.get("source_notes")
    if not isinstance(source_notes, list) or not source_notes:
        return

    missing = [
        entry
        for entry in source_notes
        if not isinstance(entry, str) or not (run.repo_root / entry).is_file()
    ]
    if missing:
        results.fails.append(
            f"source_notes: {len(missing)} of {len(source_notes)} paths do not "
            f"resolve from the repo root: {', '.join(map(str, missing))}"
        )
    else:
        results.passes.append(
            f"source_notes: all {len(source_notes)} paths resolve"
        )


def validate_unquoted_sources(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    """Bound the tracked sources an artifact cites without a verified verbatim quote.

    The bound applies only where the artifact's collection contract sets
    `unquoted-source-limit`; the collection, not the artifact's type, decides
    that its content is held to a one-pass grounding review. Each unquoted
    tracked source is a full read a grounding reviewer has to perform; past the
    bound the review no longer fits one pass. A source marked
    `(snapshot required)` counts even when a quote resolves, because the claim
    it carries needs the snapshot rather than the retained extract.
    """
    review_result = (canonical_type_identity(parsed.profile) == "types/review-result.md"
                     and parsed.path.resolve().is_relative_to(run.repo_root / "kb/workflow-state/data/current/review"))
    if is_collection_metadata(parsed.path) and not review_result:
        return
    # Review results can be named COLLECTION.md after their criterion, but are
    # not collection declarations. Use the state tree's governing contract.
    limit = run.unquoted_source_limit(
        run.repo_root / "kb/workflow-state/data/current/review/review.md" if review_result else parsed.path)
    if limit is None:
        return
    repo_root = run.repo_root.resolve()
    targets: dict[Path, bool] = {}
    for text, link in find_markdown_links_with_text(parsed.document.body):
        target = resolve_local_link_target(parsed.path, link)
        if target is None or not target.name.endswith(".ingest.md"):
            continue
        try:
            relative = target.relative_to(repo_root)
        except ValueError:
            continue
        if not relative.as_posix().startswith("kb/sources/"):
            continue
        targets[target] = targets.get(target, False) or (
            SNAPSHOT_REQUIRED_MARKER in text
        )

    # Most notes cite no tracked source; a pass line there would be noise.
    if not targets:
        return

    quoted = {
        result.source
        for result in run.verbatim_quotes(parsed)
        if result.status == "match"
    }
    unquoted = sorted(
        (
            target
            for target, snapshot_required in targets.items()
            if snapshot_required or target not in quoted
        ),
        key=lambda target: target.name,
    )

    if len(unquoted) > limit:
        names = ", ".join(target.name for target in unquoted)
        results.fails.append(
            f"unquoted sources: {len(unquoted)} distinct tracked sources cited "
            f"without a verified verbatim quote (limit {limit}); "
            f"{_UNQUOTED_SOURCES_FIX_HINT}: {names}"
        )
    else:
        results.passes.append(
            f"unquoted sources: {len(unquoted)} of {len(targets)} tracked sources "
            f"need a full read (limit {limit})"
        )


# The formal footer surface: a `Relevant Notes:` line or a `## Relevant Notes`
# heading. It ends at the next heading or at another `Capitalised phrase:` line,
# such as a lineage footer (`Operationalized into:`) or `Source:`.
_RELEVANT_NOTES_RE = re.compile(r"(?:Relevant Notes:|#{1,6}\s+Relevant Notes:?)\s*")
_FOOTER_END_RE = re.compile(r"(?:#{1,6}\s.*|[A-Z][^:]*:)\s*")
# A lineage footer is a formal surface whose heading supplies the relation;
# the check does not cover it.
_LINEAGE_FOOTER_RE = re.compile(r"[A-Z][a-z]+ into:\s*")
_LIST_ITEM_RE = re.compile(r"(\s*)(?:[-*+]|\d+[.)])\s+(.*)")
_LINK_AT_START_RE = re.compile(r"\[[^\]]+\]\((?P<angle><)?(?P<target>(?(angle)[^<>\r\n]*|[^)\s]+))(?(angle)>)\)")
# The label is the short phrase before the first colon after the separator;
# a longer run is context prose, so the entry has no label.
_ENTRY_LABEL_RE = re.compile(r"\s*(?:—|–|--|-)\s*[*_`]*([^:*_`()\[\]]{1,40}?)[*_`]*\s*:(?!//)")


def _footer_entries(body: str) -> tuple[list[tuple[int, str]], list[str]]:
    """Each top-level list item in a `Relevant Notes` footer, with its line number,
    and the lineage footers found. A wrapped item's continuation lines and its
    nested list items are joined to it."""
    lines = blank_fenced_code_blocks(body).splitlines()
    entries: list[tuple[int, str]] = []
    lineage: list[str] = []
    inside = False
    indent = 0
    for number, line in enumerate(lines, 1):
        if _RELEVANT_NOTES_RE.fullmatch(line):
            inside = True
            indent = -1
            continue
        if _FOOTER_END_RE.fullmatch(line):
            inside = False
            if _LINEAGE_FOOTER_RE.fullmatch(line):
                lineage.append(line.strip())
            continue
        if not inside or not line.strip():
            continue
        item = _LIST_ITEM_RE.fullmatch(line)
        if item is not None and (indent < 0 or len(item.group(1)) <= indent):
            indent = len(item.group(1))
            entries.append((number, item.group(2)))
        elif indent >= 0 and line[:1].isspace():
            entries[-1] = (entries[-1][0], f"{entries[-1][1]} {line.strip()}")
    return entries, lineage


def _link_destination(target: str, source: Path, kb: Path) -> tuple[str, tuple[str, ...] | None] | None:
    """The destination a footer link reaches, or None when its target does not resolve.

    Returns a display name and the path components under `kb/` that a declared
    destination must prefix: ("external",) for a URL or a file outside `kb/`,
    and None for a file under `sources/` that is not a tracked ingest, which no
    destination names.
    """
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return "external", ("external",)
    resolved = source.resolve() if not unquote(parsed.path) else resolve_local_link_target(source, target)
    if resolved is None or not resolved.exists():
        return None
    if not resolved.is_relative_to(kb):
        return "external", ("external",)
    parts = resolved.relative_to(kb).parts
    directory = parts if resolved.is_dir() else parts[:-1]
    if parts[:1] == ("sources",) and (
        not resolved.name.endswith(".ingest.md") or any(part.startswith(".") for part in parts)
    ):
        return f"{'/'.join(directory)} (not a tracked ingest)", None
    return "/".join(directory) or "kb", directory


def _destination_permitted(declared: tuple[str, ...], components: tuple[str, ...] | None) -> bool:
    if components is None:
        return False
    for destination in declared:
        if destination == "any":
            return True
        if tuple(destination.split("/")) == components[: len(destination.split("/"))]:
            return True
    return False


def validate_link_permissions(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    """Check `Relevant Notes` footer labels against the collection's `outbound-links`.

    The verdict covers permission only: whether the label is declared and
    permitted at the link's resolved destination. Whether the relation holds
    stays with review. A collection without the field is skipped silently.
    Where the field applies, what the check cannot judge is recorded as
    unchecked rather than passed.
    """
    if canonical_type_identity(parsed.profile) == COLLECTION_CONTRACT_TYPE and is_collection_metadata(parsed.path):
        return
    declaration = run.outbound_links(parsed.path)
    if declaration is None:
        return
    contract = _relative_display(declaration.contract, run.repo_root)
    entries, lineage = _footer_entries(parsed.document.body)
    if parsed.document.frontmatter is None:
        if entries and declaration.permissions is not None:
            results.unchecked.append(
                "link permissions not checked: bare text file (no frontmatter) is not covered")
        return
    if declaration.error is not None:
        results.unchecked.append(
            f"link permissions not checked: unreadable {OUTBOUND_LINKS_FIELD} field in {contract}: "
            f"{declaration.error}")
        return
    if declaration.permissions is None:
        # A collection without the field has not opted in; saying so on every
        # artifact would repeat one fact about the contract.
        return
    for heading in dict.fromkeys(lineage):
        results.unchecked.append(f"link permissions not checked: unsupported surface `{heading}`")
    kb = kb_root(run.repo_root).resolve()
    # Report file line numbers, not body line numbers.
    start = parsed.content.find(parsed.document.body)
    offset = parsed.content.count("\n", 0, start) if start > 0 else 0
    permitted = 0
    for line, text in entries:
        line += offset
        link = _LINK_AT_START_RE.match(text)
        if link is None:
            results.warns.append(
                f"malformed footer entry: line {line} does not start with a link "
                f"(Relevant Notes in {contract} take `- [title](path) — label: context`)")
            continue
        target = link.group("target").strip()
        label_match = _ENTRY_LABEL_RE.match(text, link.end())
        destination = _link_destination(target, parsed.path, kb)
        where = f"to {target} (destination {destination[0]})" if destination else f"to {target}"
        if label_match is None:
            results.warns.append(
                f"malformed footer entry: line {line} has no label {where}; "
                f"{contract} {OUTBOUND_LINKS_FIELD} lists the permitted labels")
            continue
        label = label_match.group(1).strip()
        if destination is None:
            results.unchecked.append(
                f"link permissions not checked: unresolved target {target} (label `{label}`)")
            continue
        if label not in declaration.permissions:
            results.warns.append(
                f"undeclared link label: `{label}` {where} is not declared in "
                f"{contract} {OUTBOUND_LINKS_FIELD}")
            continue
        allowed = declaration.permissions[label]
        if not _destination_permitted(allowed, destination[1]):
            results.warns.append(
                f"link label not permitted: `{label}` {where}; {contract} permits it for "
                f"{', '.join(allowed)}")
            continue
        permitted += 1
    if entries and permitted == len(entries):
        results.passes.append(f"link permissions: {permitted} footer entries permitted by {contract}")
    elif not entries:
        results.passes.append(f"link permissions: no Relevant Notes footer entries ({contract})")


def _relative_display(path: Path, repo_root: Path) -> str:
    try:
        return path.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        return str(path)


@type_rule(COLLECTION_CONTRACT_TYPE)
def validate_outbound_links_declaration(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun  # noqa: ARG001 - type-rule signature
) -> None:
    """Report an `outbound-links` field the footer check cannot read, at the contract.

    The schema rejects a wrong entry shape; it cannot reject a repeated label.
    """
    data = parsed.document.frontmatter or {}
    if OUTBOUND_LINKS_FIELD not in data:
        return
    _, error = parse_outbound_links(data[OUTBOUND_LINKS_FIELD])
    if error is not None:
        results.fails.append(f"{OUTBOUND_LINKS_FIELD}: {error}")
    else:
        results.passes.append(f"{OUTBOUND_LINKS_FIELD}: {len(data[OUTBOUND_LINKS_FIELD])} labels declared")


def _schema_error_message(error: ValidationError) -> tuple[str, str]:
    path = tuple(str(part) for part in error.absolute_path)
    location = ".".join(path) if path else "document"

    # Severity is a property of the failing constraint: read it from the leaf
    # subschema, defaulting to fail. Same place description/title/contains are read.
    schema = error.schema if isinstance(error.schema, dict) else None
    severity = _DEFAULT_SCHEMA_SEVERITY
    if isinstance(schema, dict) and schema.get("severity") in ("fail", "warn"):
        severity = schema["severity"]

    # Prefer schema-authored description/title when present — lets schema authors
    # make any specific error more readable without touching validator code.
    if isinstance(schema, dict):
        hint = schema.get("description") or schema.get("title")
        if isinstance(hint, str):
            return severity, f"{location}: {hint}"

    # For `contains`, jsonschema's default message doesn't say which const is expected.
    # Extract it from the schema so the error is actionable.
    if error.validator == "contains" and isinstance(schema, dict):
        contains = schema.get("contains")
        if isinstance(contains, dict) and "const" in contains:
            return severity, f"{location}: missing {contains['const']!r}"

    if error.validator in {"minProperties", "maxProperties"}:
        return severity, f"{location}: {error.validator} requires {error.validator_value} properties"
    if error.validator == "not":
        fields = error.validator_value.get("required", []) if isinstance(error.validator_value, dict) else []
        detail = ": " + ", ".join(map(str, fields)) if fields else ""
        return severity, f"{location}: forbidden combination of fields{detail}"
    if error.schema is False:
        return severity, f"{location}: False schema does not allow this value"
    message = error.message
    if len(message) > 400:
        message = f"constraint {error.validator} failed (details omitted)"
    return severity, f"{location}: {message}"


def apply_schema_validation(results: CheckResults, parsed: ParsedNote) -> None:
    if parsed.profile.schema_path is None or parsed.profile.schema is None:
        return

    errors = validate_instance(parsed.profile, parsed.document.to_validation_object())
    if not errors:
        results.passes.append(f"type schema: {parsed.note_type} requirements satisfied")
        return

    for error in errors:
        severity, message = _schema_error_message(error)
        if severity == "fail":
            results.fails.append(message)
        else:
            results.warns.append(message)


def _merge_labelled(dest: CheckResults, src: CheckResults, source: str) -> None:
    """Fold one check group's findings into the result, tagged with its source."""
    for level in ("passes", "warns", "fails", "infos", "unchecked"):
        getattr(dest, level).extend(
            f"[{source}] {message}" for message in getattr(src, level)
        )


def validate_tag_heads(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    """Every tag in use within the tag space has a head (ADR 089).

    Check eligible artifacts without walking any member collection.
    """
    fm = parsed.document.frontmatter or {}
    tags = fm.get("tags")
    if not isinstance(tags, list) or not tags:
        return
    catalog = run.tag_catalog()
    if fm.get("type") == "types/snapshot.md" or not catalog.is_member_candidate(parsed.path):
        return
    headless = [
        tag for tag in tags if isinstance(tag, str) and tag not in catalog.heads
    ]
    for tag in headless:
        results.fails.append(
            f"tag `{tag}`: no head at "
            f"{head_path(run.repo_root, tag).relative_to(run.repo_root).as_posix()} — "
            "write one or drop the tag (ADR 089)"
        )
    if not headless:
        results.passes.append(f"tags: all {len(tags)} have heads in kb/tags/")


def _file_available(path: Path, run: ValidationRun) -> bool:
    return path.resolve() in run.content_overrides or path.is_file()


@type_rule("types/review-result.md")
def validate_review_result_evidence(results: CheckResults, parsed: ParsedNote, *, run: ValidationRun) -> None:
    """Validate retained byte bindings and unique normalized anchors for explicit review artifacts."""
    data = parsed.document.frontmatter or {}
    if any(heading.startswith("## Result:") for heading in parsed.document.headings):
        results.fails.append("terminal Result footer is unsupported; use outcome frontmatter only")
    captured = None
    for path_key, hash_key in (("target-capture", "target-sha256"), ("raw-output", "raw-output-sha256")):
        name, expected = data.get(path_key), data.get(hash_key)
        if not isinstance(name, str) or not isinstance(expected, str):
            continue  # The schema owns requiredness and field types.
        rel = Path(name)
        path = run.repo_root / rel
        if rel.is_absolute() or ".." in rel.parts or not path.resolve().is_relative_to(run.repo_root.resolve()):
            results.fails.append(f"{path_key}: evidence path escapes repository")
            continue
        try:
            content = run.read_bytes(path)
        except OSError as error:
            results.fails.append(f"{path_key}: missing retained evidence: {error}")
            continue
        if hashlib.sha256(content).hexdigest() != expected:
            results.fails.append(f"{path_key}: retained evidence hash mismatch")
        if path_key == "target-capture":
            captured = content.decode("utf-8")
    findings = data.get("findings")
    if captured is not None and isinstance(findings, list):
        for index, finding in enumerate(findings, 1):
            if not isinstance(finding, dict) or not isinstance(finding.get("quotes"), list):
                continue
            for quote in finding["quotes"]:
                if not isinstance(quote, str) or not quote:
                    continue
                # The shared prose matcher: line wraps and typographic quote marks do not break an anchor.
                matched = match_quote(quote, captured, kind="prose")
                if not matched.matched:
                    label = "absent" if matched.count == 0 else "ambiguous"
                    results.fails.append(f"finding {index}: {label} quote {quote!r}; "
                                         f"{matched.count} normalized matches in captured target")


@type_rule(answers.TYPE)
def validate_answers(results: CheckResults, parsed: ParsedNote, *, run: ValidationRun) -> None:
    """Compare an answers file with the question it names: its hash and every item, once and unaltered."""
    data = parsed.document.frontmatter or {}
    name = data.get("question")
    if not isinstance(name, str):
        return  # The schema owns requiredness and field types.
    rel = Path(name)
    path = run.repo_root / rel
    if rel.is_absolute() or ".." in rel.parts or not path.resolve().is_relative_to(run.repo_root.resolve()):
        results.fails.append("question: path escapes the repository")
        return
    try:
        content = run.read_bytes(path)
    except OSError as error:
        results.fails.append(f"question: cannot be read: {error}")
        return
    results.fails.extend(answers.problems(data, content))


@type_rule(ADR_TYPE)
def validate_adr_superseded_placement(
    results: CheckResults,
    parsed: ParsedNote,
    *,
    run: ValidationRun,
) -> None:
    """Warn when a superseded or deprecated ADR remains in kb/reference/adr/ root (ADR 145)."""
    fm = parsed.document.frontmatter or {}
    status = fm.get("status")
    adr_root = (run.repo_root / _ADR_ROOT_RELATIVE_PATH).resolve()
    parent = parsed.path.resolve().parent
    if status in _ADR_SUPERSEDED_STATUSES and parent == adr_root:
        results.warns.append(
            f"adr placement: status is `{status}` in kb/reference/adr/; "
            "move to kb/reference/adr/superseded/ via commonplace-relocate-note"
        )
    elif status == "accepted" and parent == adr_root / "superseded":
        results.warns.append(
            "adr placement: status is `accepted` under kb/reference/adr/superseded/; "
            "keep accepted ADRs in kb/reference/adr/"
        )


def validate_collection_contract_name(results: CheckResults, parsed: ParsedNote) -> None:
    """A COLLECTION.md declares the collection-contract type, and only a
    COLLECTION.md does."""
    is_typed = parsed.document.frontmatter is not None
    type_identity = canonical_type_identity(parsed.profile) if is_typed else None
    # Result paths preserve criterion names, including COLLECTION.md. They are
    # assessments in the review state tree, not collection declarations.
    if (type_identity == "types/review-result.md"
            and "/kb/workflow-state/data/current/review/" in parsed.path.as_posix()):
        return
    if is_collection_metadata(parsed.path) and type_identity != COLLECTION_CONTRACT_TYPE:
        results.fails.append(
            f"collection contract: COLLECTION.md must declare `type: {COLLECTION_CONTRACT_TYPE}`"
        )
    elif type_identity == COLLECTION_CONTRACT_TYPE and not is_collection_metadata(parsed.path):
        results.fails.append(
            f"collection contract: {parsed.path.name} is of type {COLLECTION_CONTRACT_TYPE} "
            "but only a COLLECTION.md may be"
        )


def validate_write_brief_pairing(
    results: CheckResults, parsed: ParsedNote, *, run: ValidationRun
) -> None:
    """Enforce the write-brief sidecar pairing in both directions (ADR 092).

    A document's `brief:` must be exactly its own `<stem>.brief.md` and name an
    existing sibling of the write-brief type. A `.brief.md` file must be of that
    type and be declared by its sibling `<stem>.md`. The suffix and the type
    must agree. Forbidden fields inside a brief are the brief schema's job.
    """
    frontmatter_data = parsed.document.frontmatter
    is_typed = frontmatter_data is not None
    type_identity = canonical_type_identity(parsed.profile) if is_typed else None
    name = parsed.path.name

    if is_write_brief_path(parsed.path):
        if type_identity != WRITE_BRIEF_TYPE:
            results.fails.append(
                f"write brief: {name} has the .brief.md suffix but is not of type "
                f"{WRITE_BRIEF_TYPE}; rename it or fix its type"
            )
            return
        target = write_brief_target_for(parsed.path)
        if not _file_available(target, run):
            results.fails.append(
                f"write brief: {name} has no sibling document {target.name}"
            )
            return
        loaded = run.load_document(target)
        declared = (
            (loaded.document.frontmatter or {}).get("brief")
            if loaded.document is not None
            else None
        )
        if declared != name:
            results.fails.append(
                f"write brief: sibling {target.name} does not declare "
                f"`brief: {name}`"
            )
            return
        results.passes.append(f"write brief: declared by sibling {target.name}")
        return

    if type_identity == WRITE_BRIEF_TYPE:
        results.fails.append(
            f"write brief: {name} is of type {WRITE_BRIEF_TYPE} but its name "
            f"lacks the .brief.md suffix; name it <target-stem>.brief.md"
        )
        return

    if not is_typed or "brief" not in frontmatter_data:
        return
    value = frontmatter_data["brief"]
    expected = write_brief_name_for(parsed.path)
    if value != expected:
        results.fails.append(
            f"brief: value {value!r} must be the document's own sibling "
            f"filename {expected!r}"
        )
        return
    brief_path = parsed.path.parent / expected
    if not _file_available(brief_path, run):
        results.fails.append(f"brief: {expected} does not exist")
        return
    brief_parsed, error = run.parse_note(brief_path)
    if error or brief_parsed is None:
        results.fails.append(f"brief: {expected} cannot be resolved: {error}")
        return
    if (
        brief_parsed.document.frontmatter is None
        or canonical_type_identity(brief_parsed.profile) != WRITE_BRIEF_TYPE
    ):
        results.fails.append(
            f"brief: {expected} is not of type {WRITE_BRIEF_TYPE}"
        )
        return
    results.passes.append(f"brief: {expected} resolves to a write brief")


def _validate_parsed_note(parsed: ParsedNote, *, run: ValidationRun) -> CheckResults:
    """Validate a parsed note against the base contract, type rules, and schema.

    Every finding is labelled with the source that produced it, because a reader
    who only read the type spec would otherwise get failures from rules that spec
    never mentions. The source is attached here, at dispatch, rather than by each
    check, so it is decided by *where a check runs* and cannot be forgotten.

    Three sources, documented in `kb/reference/validation-contract.md`:

    `base`
        Applies to every typed note whatever its type. Includes the referential
        checks (link health, verbatim quotes), which the schema cannot express
        because JSON Schema cannot dereference.
    `type: <name>`
        Imperative rules the type owns. May dereference (type specs resolve their schemas), which is why type-owned and referential
        are independent axes, not two ends of one.
    `schema`
        Declarative constraints the type's schema owns, over frontmatter *and*
        body-derived facts (headings, links, dates).
    """
    if parsed.document.frontmatter is None:
        results = CheckResults(
            note_type="text",
            passes=["[base] text file: no frontmatter, no structural requirements"],
        )
        base = CheckResults(note_type="text")
        validate_proposal_archive_links(
            base,
            parsed.path,
            parsed.document.links,
            repo_root=run.repo_root,
        )
        validate_write_brief_pairing(base, parsed, run=run)
        validate_collection_contract_name(base, parsed)
        _merge_labelled(results, base, "base")
        collection_results = CheckResults(note_type="text")
        validate_unquoted_sources(collection_results, parsed, run=run)
        validate_link_permissions(collection_results, parsed, run=run)
        _merge_labelled(results, collection_results, "collection")
        return results

    results = CheckResults(note_type=parsed.note_type)

    base = CheckResults(note_type=parsed.note_type)
    base.passes.append("frontmatter: valid delimiters, well-formed YAML")
    validate_title_and_slug(
        base,
        parsed.path,
        parsed.document,
        note_type=parsed.note_type,
        git_ignored=run.is_git_ignored(parsed.path),
    )
    links = parsed.document.links
    if (parsed.path.parent.name == ".snapshots"
            and parsed.document.frontmatter.get("type") == "types/snapshot.md"
            and parsed.document.frontmatter.get("capture") == "pdftotext"):
        # pdftotext emits plain text. Equations and printed Markdown examples
        # do not declare links relative to the local snapshot directory.
        links = ()
    targets = _local_link_targets(parsed.path, links)
    validate_links_from_document(
        base,
        parsed.path,
        links,
        targets=targets,
        available_paths=(set(run.content_overrides) | set(run.criteria.contents)
                         if run.criteria is not None else run.content_overrides),
        closed_directory=(parsed.path.parent if run.criteria is not None
                          and parsed.path.parent in run.member_snapshots else None),
    )
    validate_proposal_archive_links(
        base,
        parsed.path,
        links,
        repo_root=run.repo_root,
        targets=targets,
    )
    validate_tag_heads(base, parsed, run=run)
    validate_write_brief_pairing(base, parsed, run=run)
    validate_collection_contract_name(base, parsed)
    quote_results = run.verbatim_quotes(parsed)
    validate_verbatim_quotes(base, quote_results)
    if run.criteria is not None:
        for quote in quote_results:
            if quote.status == "unresolved":
                base.fails.append(f"verbatim quote cannot be verified: {quote.detail}")
    snapshots = run.snapshots(parsed.path.parent / ".snapshots")
    validate_ingest_snapshot_pairing(
        base, parsed.content, parsed.path, snapshots=snapshots
    )
    validate_ingest_quotes(base, parsed.content, parsed.path)
    validate_ingest_contract(base, parsed.content, parsed.path)
    validate_snapshot_links(base, parsed.content, parsed.path)
    _merge_labelled(results, base, "base")

    collection_results = CheckResults(note_type=parsed.note_type)
    validate_unquoted_sources(collection_results, parsed, run=run)
    validate_link_permissions(collection_results, parsed, run=run)
    _merge_labelled(results, collection_results, "collection")

    type_identity = canonical_type_identity(parsed.profile)
    for rule in _TYPE_RULES.get(type_identity, []):
        type_results = CheckResults(note_type=parsed.note_type)
        rule(type_results, parsed, run=run)
        _merge_labelled(results, type_results, f"type: {parsed.note_type}")

    schema_results = CheckResults(note_type=parsed.note_type)
    apply_schema_validation(schema_results, parsed)
    _merge_labelled(results, schema_results, "schema")

    return results


def validate_pinned_artifact_snapshot(
    *, repo: Path, artifact_type: str, intended_artifact_path: Path, members: Mapping[str, bytes],
    manifest: bytes, criteria: Mapping[str, bytes],
    frozen_source: Mapping[str, object] | None = None,
) -> CheckResults:
    """Check an exact snapshot of an artifact of ``artifact_type`` without writing files.

    The artifact type belongs to a collection (``<collection>/types/...``); the artifact
    and its members' types must lie in that collection.
    Criterion keys are relative to the library (not prefixed with kb/). The
    snapshot's virtual root is repo/kb. Supply every type, transitive schema and
    substantive contract dependency; missing dependencies fail closed. The
    stable installed Python rules remain the implementation of prose contracts:
    this is not an interpreter of arbitrary changed method prose. Callers must
    separately guard the opened method/code identity.

    frozen_source must equal the source mapping the artifact pins and explicitly grants
    local inspection of that frozen checkout/capture only. Relative link
    existence and collection/type eligibility are stable-method environment
    guards; they do not authorize external content reads. Warnings are returned,
    not silently promoted to success. A caller must reject nonempty fails.
    """
    collection, separator, _ = artifact_type.rpartition("/types/")
    if not separator:
        raise ValueError(f"{artifact_type} is not a collection-local type")
    repo = repo.resolve()
    directory = intended_artifact_path if intended_artifact_path.is_absolute() else repo / intended_artifact_path
    directory = directory.resolve()
    if not directory.is_relative_to(repo / "kb" / collection):
        raise ValueError(f"intended artifact must be inside the {collection} collection")
    snapshot = CriterionSnapshot(kb_root(repo), criteria)
    result = CheckResults(artifact_type)
    try:
        for required in (f"{collection}/COLLECTION.md", "reference/validation-contract.md"):
            snapshot.read(snapshot.root / required)
        run = ValidationRun(
            repo, (directory,), member_snapshots={directory: dict(members)},
            content_overrides={directory / MANIFEST_NAME: manifest},
            criteria=snapshot, frozen_source=frozen_source, assume_authored=True,
        )
        artifact = run.artifact(directory)
        if artifact.manifest["type"] != artifact_type:
            raise ValueError(f"pinned artifact adapter requires the {artifact_type} artifact type")
        pins = artifact.manifest.get("members")
        if (not isinstance(pins, dict) or set(pins) != set(members)
                or any(not isinstance(entry, dict) or set(entry) != {"sha256"}
                       for entry in pins.values())):
            raise ValueError("publication manifest must pin every exact member")
        profile = run.artifact_profile(directory)
        if profile.layout is None:
            raise ValueError("the artifact type requires its pinned layout")
        allowed = {role.type for role in profile.layout.roles.values()}
        type_documents = {profile.type_doc_path, snapshot.root / "types/type-spec.md"}
        # This adapter cannot safely dispatch arbitrary library rules that do
        # direct filesystem scans. Fail explicitly, rather than skip those rules.
        for member in artifact.members.values():
            fm = member.document.frontmatter or {}
            type_value = fm.get("type")
            if (type_value not in allowed or not isinstance(type_value, str)
                    or not type_value.startswith(f"{collection}/types/")
                    or type_value not in _TYPE_RULES):
                raise ValueError(f"unsupported publication member type: {type_value}")
            member_profile, error = run.parse_note(member.path)
            if error:
                raise ValueError(f"publication member {member.path.name}: {error}")
            if member_profile is None or member_profile.profile.schema is None:
                raise ValueError(f"publication member {member.path.name} needs a pinned schema")
            type_documents.add(member_profile.profile.type_doc_path)
            if fm.get("tags") or "brief" in fm or member.path.name.endswith(".ingest.md"):
                raise ValueError("pinned artifact adapter cannot bound tag/brief/ingest dependencies")
        result = run.validate(directory)
        meta_profile = resolve_type_definition(
            snapshot.root / "types/type-spec.md", repo_root=repo, criteria=snapshot,
        )
        if meta_profile.schema is None:
            raise ValueError("pinned type specifications require their type-spec schema")
        for type_document in sorted(path for path in type_documents if path is not None):
            metadata = snapshot.frontmatter(type_document).data
            if metadata.get("tags") or "brief" in metadata:
                raise ValueError("pinned type specifications cannot add tag/brief dependencies")
            _merge_labelled(result, run.validate(type_document), f"criterion {type_document.relative_to(snapshot.root).as_posix()}")
        result.infos.append("local link existence and type eligibility use stable-method environment guards")
    except (OSError, UnicodeError, ValueError, TypeError, KeyError, yaml.YAMLError) as exc:
        result.fails.append(f"[pinned contracts] {exc}")
    return result


def validate_note(path: Path, *, repo_root: Path) -> CheckResults:
    """Run the deterministic pipeline on one note outside a wider run."""
    return ValidationRun(repo_root=repo_root, paths=(path,)).validate(path)


def validate_collection_structure(
    collection: Path, *, repo_root: Path
) -> list[tuple[Path, str]]:
    """Return anchored structural failures for one collection boundary."""
    collection = collection.resolve()
    repo_root = repo_root.resolve()
    if not is_collection_dir(collection):
        return []

    failures: list[tuple[Path, str]] = []
    contract = collection / "COLLECTION.md"
    declared = frontmatter.parse(contract.read_text(encoding="utf-8")).data.get("type")
    if declared != COLLECTION_CONTRACT_TYPE:
        failures.append((contract, (
            f"collection contract: {contract.relative_to(repo_root).as_posix()} must declare "
            f"`type: {COLLECTION_CONTRACT_TYPE}`"
        )))
    for path in iter_validation_markdown_files(collection):
        if path.name != "COLLECTION.md" or path.parent == collection:
            continue
        if is_type_definition_content(path, collection):
            continue
        failures.append(
            (
                path,
                (
                    "nested COLLECTION.md: "
                    f"{path.relative_to(repo_root).as_posix()} is inside collection "
                    f"{collection.relative_to(repo_root).as_posix()}"
                ),
            )
        )
    return failures


def validate_source_snapshot_cache(
    collection: Path,
    *,
    repo_root: Path,
    snapshots: SnapshotDirectory | None = None,
) -> list[tuple[Path, str]]:
    """Warn about retained cache files that no ingest-pair check can own.

    A checksum-matching snapshot at the wrong path is reported on the ingest by
    ``validate_ingest_snapshot_pairing``. This collection check uses source URL
    independently of checksum so a changed observation is not mislabeled as
    unrelated. It also reports redundant alternate copies whose
    checksum owner already has a valid name-paired snapshot.
    """
    collection = collection.resolve()
    repo_root = repo_root.resolve()
    if collection != (kb_root(repo_root) / "sources").resolve():
        return []

    snapshot_dir = collection / ".snapshots"
    if not snapshot_dir.is_dir():
        return []
    if snapshots is None:
        snapshots = SnapshotDirectory(snapshot_dir)

    checksum_owners: dict[str, list[Path]] = {}
    original_checksums: set[str] = set()
    source_owners: dict[str, list[Path]] = {}
    valid_pairs: set[Path] = set()
    for ingest in sorted(collection.glob("*.ingest.md")):
        try:
            content = ingest.read_text(encoding="utf-8")
        except OSError:
            continue
        source = _http_source_from_content(content)
        if source is not None:
            source_owners.setdefault(source, []).append(ingest)
        original = ORIGINAL_SNAPSHOT_SHA256_RE.search(content)
        if original is not None:
            original_checksums.add(original.group("checksum"))
        recorded = SNAPSHOT_SHA256_RE.search(content)
        if recorded is None:
            continue
        checksum = recorded.group("checksum")
        checksum_owners.setdefault(checksum, []).append(ingest)
        expected = name_paired_snapshot(ingest)
        if expected.is_file() and snapshots.read(expected).sha256 == checksum:
            valid_pairs.add(ingest)

    def names(owners: list[Path]) -> str:
        return ", ".join(owner.relative_to(repo_root).as_posix() for owner in owners)

    warnings: list[tuple[Path, str]] = []
    for snapshot, facts in sorted(snapshots.all().items()):
        # Its ingest-level pairing check owns missing, unreadable, and
        # checksum-mismatch diagnostics at the expected path.
        if (collection / f"{snapshot.stem}.ingest.md").is_file():
            continue
        if facts.error is not None:
            warnings.append(
                (snapshot, f"unpaired local snapshot: unreadable ({facts.error})")
            )
            continue

        # A derived observation such as a translation can own both its primary
        # snapshot and the exact precursor bytes from which it was produced.
        # The precursor has no name-paired ingest of its own, but it is not an
        # unaccounted cache file once the derivation records its checksum.
        if facts.sha256 in original_checksums:
            continue

        owners = checksum_owners.get(facts.sha256 or "", [])
        if any(owner not in valid_pairs for owner in owners):
            # Each owner locates this exact file in its artifact-level warning;
            # do not report the same path drift twice in a collection sweep.
            continue

        url_owners = source_owners.get(facts.source or "", [])
        if owners:
            warning = (
                "no same-stem ingest; its checksum duplicates the valid "
                f"name-paired snapshot for {names(owners)}"
            )
        elif url_owners:
            warning = (
                f"no same-stem ingest; its source URL matches {names(url_owners)}, "
                "but no matching ingest records these exact bytes"
            )
        else:
            warning = (
                "no same-stem ingest and no ingest matches its source URL or checksum"
            )
        warnings.append((snapshot, f"unpaired local snapshot: {warning}"))

    return warnings


def validate_collection_landings(*, repo_root: Path) -> CheckResults:
    """Validate curated landings for collections directly under ``kb/``."""
    repo_root = repo_root.resolve()
    docs_root = kb_root(repo_root).resolve()
    results = CheckResults(note_type="collection-landings")

    if not docs_root.is_dir():
        results.fails.append("[repository] collection landings: kb/ does not exist")
        return results

    collections = sorted(
        child
        for child in docs_root.iterdir()
        if not child.name.startswith(".") and is_collection_dir(child)
    )
    if not collections:
        results.fails.append(
            "[repository] collection landings: no top-level collections found"
        )
        return results

    missing = [
        collection / "README.md"
        for collection in collections
        if not (collection / "README.md").is_file()
    ]
    if missing:
        results.fails.extend(
            "[repository] collection landing does not exist: "
            f"{path.relative_to(repo_root).as_posix()}"
            for path in missing
        )
    else:
        results.passes.append(
            "[repository] collection landings: "
            f"all {len(collections)} top-level collections have README.md"
        )

    collisions = [
        collection
        for collection in collections
        if (collection / "README.md").is_file()
        and (collection / "index.md").is_file()
    ]
    if collisions:
        results.fails.extend(
            "[repository] collection landing collision: "
            f"{collection.relative_to(repo_root).as_posix()} contains both README.md and index.md"
            for collection in collisions
        )
    else:
        results.passes.append("[repository] collection landing collisions: none")

    return results


def validate_redirect_map(*, repo_root: Path) -> CheckResults:
    """Validate the live ProperDocs redirect map when the site is configured."""
    repo_root = repo_root.resolve()
    config_path = repo_root / "properdocs.yml"
    results = CheckResults(note_type="redirect-map")

    if not config_path.is_file():
        results.infos.append(
            "[repository] properdocs.yml: not configured; redirect validation skipped"
        )
        return results

    try:
        config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        results.fails.append(f"[repository] properdocs.yml: cannot load config: {exc}")
        return results

    if not isinstance(config, dict):
        results.fails.append("[repository] properdocs.yml: root must be a mapping")
        return results

    docs_dir_value = config.get("docs_dir")
    if not isinstance(docs_dir_value, str) or not docs_dir_value.strip():
        results.fails.append("[repository] docs_dir: expected a non-empty path")
        return results
    docs_dir = (repo_root / docs_dir_value).resolve()

    plugins = config.get("plugins")
    if not isinstance(plugins, list):
        results.fails.append("[repository] plugins: expected a list")
        return results
    redirect_plugins = [
        plugin["redirects"]
        for plugin in plugins
        if isinstance(plugin, dict) and "redirects" in plugin
    ]
    if len(redirect_plugins) != 1:
        results.fails.append(
            "[repository] redirects plugin: expected exactly one configured entry"
        )
        return results

    redirect_plugin = redirect_plugins[0]
    if not isinstance(redirect_plugin, dict):
        results.fails.append("[repository] redirects plugin: expected a mapping")
        return results
    redirect_maps = redirect_plugin.get("redirect_maps")
    if not isinstance(redirect_maps, dict):
        results.fails.append("[repository] redirect_maps: expected a mapping")
        return results
    if not all(isinstance(old, str) and isinstance(new, str) for old, new in redirect_maps.items()):
        results.fails.append("[repository] redirect_maps: keys and targets must be paths")
        return results

    generated_paths: set[str] = set()
    shipped_hook = Path(__file__).resolve().parents[1] / "docs/properdocs_hooks.py"
    hooks = config.get("hooks", [])
    if isinstance(hooks, list) and any(
        isinstance(hook, str) and (repo_root / hook).resolve() == shipped_hook
        for hook in hooks
    ):
        from commonplace.lib.index_directory import collect_site_index_pages

        generated_paths = {
            path.relative_to(docs_dir).as_posix()
            for path, _ in collect_site_index_pages(repo_root)
        }

    broken = sorted(
        f"{old} -> {new}"
        for old, new in redirect_maps.items()
        if not (docs_dir / new).is_file() and new not in generated_paths
    )
    if broken:
        results.fails.extend(
            f"[repository] redirect target does not exist: {redirect}" for redirect in broken
        )
    else:
        results.passes.append(
            f"[repository] redirect targets: all {len(redirect_maps)} resolve"
        )

    shadowed = sorted(
        old for old in redirect_maps
        if (docs_dir / old).exists() or old in generated_paths
    )
    if shadowed:
        results.fails.extend(
            f"[repository] redirect key shadows a live page: {old}" for old in shadowed
        )
    else:
        results.passes.append("[repository] redirect keys: none shadow live pages")

    chained = sorted(
        f"{old} -> {new}" for old, new in redirect_maps.items() if new in redirect_maps
    )
    if chained:
        results.fails.extend(
            f"[repository] redirect chain is not flat: {redirect}" for redirect in chained
        )
    else:
        results.passes.append("[repository] redirect topology: flat")

    return results


def run_validation(
    paths: tuple[Path, ...],
    *,
    repo_root: Path,
    collection: Path | None = None,
    full_collection: bool = False,
) -> ValidationRunResults:
    """Evaluate one validation target with shared parsing and indexes."""
    outcome = ValidationRun(
        repo_root=repo_root,
        paths=paths,
        collection=collection,
    ).evaluate()
    if full_collection and collection is not None:
        outcome.collection_warnings.extend(
            (directory, "missing README.md: add a landing page to link to this directory")
            for directory, _ in walk_validation(collection)
            if not (directory / "README.md").is_file()
        )
    return outcome


def validate_draft_in_role(
    directory: Path, role: str, candidate: Path | bytes, *, repo_root: Path,
    members: dict[str, bytes] | None = None, manifest: bytes | None = None,
    criteria: Mapping[str, bytes] | None = None,
    frozen_source: Mapping[str, object] | None = None,
    run_values: Mapping[str, str] | None = None,
    incumbent: bytes | None = None,
) -> list[Finding]:
    """Validate candidate bytes in a role of a working artifact, without writing.

    ``role`` is a role the artifact's type declares; the layout gives its path.
    Ordinary file checks use that path (including link resolution); artifact
    checks see the replacement bytes everywhere and return only this role's
    findings. No absent findings are suppressed. Manifest pinning is not a
    draft check: this judges content and relations, not publication acceptance.
    With ``members``, judge only that exact byte snapshot plus the candidate;
    an explicit manifest is required and disk discovery is disabled. Otherwise
    preserve the ordinary CLI's incumbent-overlay behavior. With ``criteria``,
    type and schema resolution use only the supplied closed criterion bytes.
    ``frozen_source`` authorizes inspection of that exact pinned source only.
    ``run_values`` are the run's values that run identity fields must equal.
    ``incumbent`` is the role's accepted version; a draft must keep every
    identifier it declared. Without ``members`` it defaults to the file at the
    role's path.
    """
    directory = directory.resolve()
    data = candidate.read_bytes() if isinstance(candidate, Path) else candidate
    if members is not None and manifest is None:
        raise ValueError("a member snapshot requires an explicit manifest")
    criterion_snapshot = CriterionSnapshot(kb_root(repo_root), criteria) if criteria is not None else None
    manifest_override = {} if manifest is None else {directory / MANIFEST_NAME: manifest}
    from commonplace.lib.directory_artifact import UniqueKeyLoader

    # Resolve the type first: the role's path comes from its layout.
    probe = ValidationRun(repo_root, (), content_overrides=dict(manifest_override),
                          criteria=criterion_snapshot, frozen_source=frozen_source)
    manifest_data = yaml.load(probe.read_bytes(directory / MANIFEST_NAME), Loader=UniqueKeyLoader)
    if not isinstance(manifest_data, dict) or not isinstance(manifest_data.get("type"), str):
        raise TypeError("artifact manifest needs a mapping with a string type")
    try:
        layout = resolve_type(
            directory / MANIFEST_NAME, manifest_data, repo_root=probe.repo_root,
            load_frontmatter=probe.load_frontmatter, criteria=probe.criteria,
        ).layout
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        return [Finding(None, f"{role}: artifact input cannot be checked: {exc}")]
    if layout is None or role not in layout.roles:
        raise ValueError(f"{role}: not a role the artifact type declares")
    intended = directory / layout.path(role)
    if intended.is_symlink():
        raise ValueError("the draft's path must not be a symlink")
    if incumbent is None and members is None and intended.is_file():
        incumbent = intended.read_bytes()
    snapshot = {} if members is None else {directory: {**members, intended.name: data}}
    run = ValidationRun(
        repo_root, (), content_overrides={**manifest_override, intended: data}, member_snapshots=snapshot,
        criteria=criterion_snapshot, frozen_source=frozen_source, run_values=run_values,
    )
    # Published pins describe incumbent bytes, not a hypothetical replacement.
    # Strip them in memory so every relation sees the draft, even on replay.
    run.content_overrides[directory / MANIFEST_NAME] = yaml.safe_dump({
        key: value for key, value in manifest_data.items() if key != "members"
    })
    run._bytes.pop(directory / MANIFEST_NAME, None)
    result = run.validate(intended)
    findings = [
        Finding(role, f"{intended.name}: {message}", info=severity == "infos", warn=severity == "warns")
        for severity in ("fails", "warns", "infos") for message in getattr(result, severity)
    ]
    dropped = [] if incumbent is None else dropped_declarations(layout.roles[role].type, incumbent, data)
    if dropped:
        findings.append(Finding(
            role, f"{intended.name}: correction drops identifiers its accepted version declared: {', '.join(dropped)}",
            repair="keep every identifier the accepted version declared; correct what it says without changing what it names",
        ))
    try:
        findings += [finding for finding in run.artifact_findings(directory) if finding.role == role]
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        findings.append(Finding(role, f"{intended.name}: artifact input cannot be checked: {exc}"))
    return findings


# The analysis types' rules live with the analysis; importing them registers them.
import commonplace.lib.agentic_analysis.rules  # noqa: F401
