"""Deterministic validator for KB artifacts and repository invariants."""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import sys
import tempfile
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from commonplace.lib.ingest_handoff import (
    HandoffError,
    check_handoff,
    load_record,
    print_handoff_result,
)
from commonplace.lib.library import checks_library
from commonplace.lib.lifecycle_validation import validate_lifecycle
from commonplace.lib.project_paths import (
    is_collection_dir,
    kb_root,
    list_collection_validation_paths,
    list_directory_validation_paths,
    list_type_spec_paths,
    resolve_collection,
    resolve_note,
    validation_ignored_dirs,
)
from commonplace.lib.validation import (
    CheckResults,
    ValidationRunResults,
    run_validation,
    validate_collection_landings,
    validate_draft_in_role,
    validate_redirect_map,
)

_TOO_BROAD_MESSAGE = (
    "Validation scope must be a specific directory or file. "
    "Pass a collection name or path, types, landings, redirects, or a note path."
)


@dataclass(frozen=True)
class ResolvedValidationTarget:
    paths: tuple[Path, ...]
    collection: Path | None = None
    ignored_dirs: tuple[Path, ...] = ()
    full_collection: bool = False


@dataclass(frozen=True)
class ValidationDiagnostic:
    diagnostic_id: str
    severity: str
    subject: str
    reason: str


@dataclass(frozen=True)
class UncheckedItem:
    """One reason a check could not judge, with every subject it applies to."""

    diagnostic_id: str
    reason: str
    subjects: tuple[str, ...]


@dataclass(frozen=True)
class AnalysedArtifact:
    path: str
    note_type: str
    warnings: int
    failures: int


@dataclass(frozen=True)
class ValidationReport:
    target: str
    scope: str
    files_analysed: int
    text_files: int
    warning_subjects: int
    failing_subjects: int
    diagnostics: tuple[ValidationDiagnostic, ...]
    analysed_artifacts: tuple[AnalysedArtifact, ...] = ()
    excluded_subtrees: tuple[str, ...] = ()
    requested_targets: tuple[str, ...] = ()
    unchecked: tuple[UncheckedItem, ...] = ()

    @property
    def details_command(self) -> str:
        if self.requested_targets:
            return shlex.join(["commonplace-validate", "--full", "--", *self.requested_targets])
        args = ["commonplace-validate", "--full", self.target]
        if self.target in {"today", "recent"}:
            args.extend(["--collection", self.scope])
        return shlex.join(args)

    @property
    def warning_count(self) -> int:
        return sum(item.severity == "warning" for item in self.diagnostics)

    @property
    def failure_count(self) -> int:
        return sum(item.severity == "failure" for item in self.diagnostics)

    @property
    def status(self) -> str:
        if self.failure_count:
            return "failed"
        if self.warning_count:
            return "warning"
        return "success"


def _collection_target(collection: Path) -> ResolvedValidationTarget:
    resolved = collection.resolve()
    full_collection = is_collection_dir(resolved)
    return ResolvedValidationTarget(
        full_collection=full_collection,
        paths=tuple(
            list_collection_validation_paths(resolved) if full_collection
            else list_directory_validation_paths(resolved)
        ),
        collection=resolved,
        ignored_dirs=tuple(validation_ignored_dirs(resolved)),
    )


def resolve_validation_target(
    arg: str, *, repo_root: Path, collection: str | None = None
) -> ResolvedValidationTarget:
    if collection is not None and arg not in {"recent", "today"}:
        raise ValueError("--collection is only valid with today/recent")
    if arg == "all":
        raise ValueError(_TOO_BROAD_MESSAGE)
    if arg == "types":
        return ResolvedValidationTarget(paths=tuple(list_type_spec_paths(repo_root)))

    if arg in {"recent", "today"}:
        if collection is None:
            raise ValueError("today/recent requires --collection NAME_OR_PATH")
        scope = _collection_target(resolve_collection(collection, repo_root))
        today = datetime.now(UTC).astimezone().date()
        return ResolvedValidationTarget(
            collection=scope.collection,
            ignored_dirs=scope.ignored_dirs,
            paths=tuple(
                sorted(
                    path
                    for path in scope.paths
                    if datetime.fromtimestamp(path.stat().st_mtime, tz=UTC)
                    .astimezone()
                    .date()
                    == today
                )
            )
        )

    kb = kb_root(repo_root).resolve()

    candidate = Path(arg)
    if candidate.is_absolute() and candidate.is_file():
        return ResolvedValidationTarget(paths=(candidate.resolve(),))
    if candidate.is_absolute() and candidate.is_dir():
        resolved = candidate.resolve()
        if resolved == kb:
            raise ValueError(_TOO_BROAD_MESSAGE)
        return _collection_target(resolved)

    repo_candidate = (repo_root / arg).resolve()
    if repo_candidate.is_file():
        return ResolvedValidationTarget(paths=(repo_candidate,))
    if repo_candidate.is_dir():
        if repo_candidate == kb:
            raise ValueError(_TOO_BROAD_MESSAGE)
        return _collection_target(repo_candidate)

    collection_candidate = (kb_root(repo_root) / arg).resolve()
    if collection_candidate.is_dir():
        if collection_candidate == kb:
            raise ValueError(_TOO_BROAD_MESSAGE)
        return _collection_target(collection_candidate)

    return ResolvedValidationTarget(paths=(resolve_note(arg, repo_root),))


def _display_path(path: Path, *, repo_root: Path) -> str:
    try:
        return path.relative_to(repo_root).as_posix()
    except ValueError:
        return str(path)


def format_block(path: Path, results: CheckResults) -> str:
    lines = [f"=== VALIDATION: {path.name} ===", "", f"Type: {results.note_type}", ""]

    for label, items in (
        ("PASS", results.passes),
        ("WARN", results.warns),
        ("FAIL", results.fails),
        ("INFO", results.infos),
        *((("UNCHECKED", results.unchecked),) if results.unchecked else ()),
    ):
        lines.append(f"{label}:")
        if items:
            lines.extend(f"- {item}" for item in items)
        else:
            lines.append("- (none)")
        lines.append("")

    if results.fails:
        overall = f"FAIL ({len(results.fails)} fails"
        if results.warns:
            overall += f", {len(results.warns)} warnings"
        overall += ")"
    else:
        overall = "PASS"
        if results.warns:
            overall += f" ({len(results.warns)} warnings)"
        else:
            overall += " (clean)"

    lines.append(f"Overall: {overall}")
    lines.append("===")
    return "\n".join(lines)


def _diagnostic_id(message: str, *, family: str = "artifact") -> str:
    body = message.strip()
    prefix = re.match(r"^\[([a-zA-Z0-9_-]+)\]\s*", body)
    if prefix:
        family = prefix.group(1)
        body = body[prefix.end() :]

    label, separator, _detail = body.partition(":")
    if not separator:
        label = family
    slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
    family_slug = re.sub(r"[^a-z0-9]+", "-", family.lower()).strip("-")
    if slug == family_slug:
        return f"validation.{family_slug}"
    return f"validation.{family_slug}.{slug}"


def _diagnostic(
    *,
    severity: str,
    subject: Path,
    reason: str,
    repo_root: Path,
    family: str = "artifact",
) -> ValidationDiagnostic:
    member = re.match(r"^\[member ([^/]+\.md)\]\s*", reason)
    if member is not None:
        subject = subject / member[1]
        reason = reason[member.end():]
    return ValidationDiagnostic(
        diagnostic_id=_diagnostic_id(reason, family=family),
        severity=severity,
        subject=_display_path(subject, repo_root=repo_root),
        reason=reason,
    )


def _unchecked_items(
    items: list[tuple[Path, list[str]]], *, repo_root: Path
) -> tuple[UncheckedItem, ...]:
    """Group identical unchecked reasons so a collection-wide gap prints once."""
    grouped: dict[str, list[str]] = {}
    for path, reasons in items:
        for reason in reasons:
            subjects = grouped.setdefault(reason, [])
            subject = _display_path(path, repo_root=repo_root)
            if subject not in subjects:
                subjects.append(subject)
    return tuple(
        UncheckedItem(_diagnostic_id(reason), reason, tuple(subjects))
        for reason, subjects in grouped.items()
    )


def build_validation_report(
    *,
    target_arg: str,
    target: ResolvedValidationTarget,
    outcome: ValidationRunResults,
    repo_root: Path,
    requested_targets: tuple[str, ...] = (),
) -> ValidationReport:
    diagnostics: list[ValidationDiagnostic] = []
    warning_subjects: set[Path] = set()
    failing_subjects: set[Path] = set()
    text_files = 0

    for path in outcome.paths:
        results = outcome.results[path]
        if results.note_type == "text":
            text_files += 1
        if results.warns:
            warning_subjects.add(path)
        if results.fails:
            failing_subjects.add(path)
        diagnostics.extend(
            _diagnostic(
                severity="warning",
                subject=path,
                reason=reason,
                repo_root=repo_root,
            )
            for reason in results.warns
        )
        diagnostics.extend(
            _diagnostic(
                severity="failure",
                subject=path,
                reason=reason,
                repo_root=repo_root,
            )
            for reason in results.fails
        )
        diagnostics.extend(
            _diagnostic(
                severity="info",
                subject=path,
                reason=reason,
                repo_root=repo_root,
            )
            for reason in results.infos
        )

    for path, reason in outcome.collection_warnings:
        warning_subjects.add(path)
        diagnostics.append(
            _diagnostic(
                severity="warning",
                subject=path,
                reason=reason,
                repo_root=repo_root,
                family="collection-warning",
            )
        )
    for path, reason in outcome.collection_structure:
        failing_subjects.add(path)
        diagnostics.append(
            _diagnostic(
                severity="failure",
                subject=path,
                reason=reason,
                repo_root=repo_root,
                family="collection-structure",
            )
        )

    scope = (
        _display_path(target.collection, repo_root=repo_root)
        if target.collection is not None
        else target_arg
    )
    return ValidationReport(
        target=target_arg,
        requested_targets=requested_targets,
        scope=scope,
        files_analysed=len(outcome.paths),
        text_files=text_files,
        warning_subjects=len(warning_subjects),
        failing_subjects=len(failing_subjects),
        diagnostics=tuple(diagnostics),
        analysed_artifacts=tuple(
            AnalysedArtifact(
                path=_display_path(path, repo_root=repo_root),
                note_type=outcome.results[path].note_type,
                warnings=len(outcome.results[path].warns),
                failures=len(outcome.results[path].fails),
            )
            for path in outcome.paths
        ),
        excluded_subtrees=tuple(
            _display_path(path, repo_root=repo_root) for path in target.ignored_dirs
        ),
        unchecked=_unchecked_items(
            [(path, outcome.results[path].unchecked) for path in outcome.paths],
            repo_root=repo_root,
        ),
    )


def build_single_validation_report(
    *,
    target_arg: str,
    path: Path,
    results: CheckResults,
    repo_root: Path,
) -> ValidationReport:
    diagnostics = (
        *(
            _diagnostic(
                severity="warning",
                subject=path,
                reason=reason,
                repo_root=repo_root,
            )
            for reason in results.warns
        ),
        *(
            _diagnostic(
                severity="failure",
                subject=path,
                reason=reason,
                repo_root=repo_root,
            )
            for reason in results.fails
        ),
        *(
            _diagnostic(
                severity="info",
                subject=path,
                reason=reason,
                repo_root=repo_root,
            )
            for reason in results.infos
        ),
    )
    return ValidationReport(
        target=target_arg,
        scope=target_arg,
        files_analysed=1,
        text_files=int(results.note_type == "text"),
        warning_subjects=int(bool(results.warns)),
        failing_subjects=int(bool(results.fails)),
        diagnostics=diagnostics,
        analysed_artifacts=(
            AnalysedArtifact(
                path=_display_path(path, repo_root=repo_root),
                note_type=results.note_type,
                warnings=len(results.warns),
                failures=len(results.fails),
            ),
        ),
        unchecked=_unchecked_items([(path, results.unchecked)], repo_root=repo_root),
    )


def build_lifecycle_report(*, repo_root: Path) -> ValidationReport:
    results = validate_lifecycle(repo_root=repo_root)
    diagnostics = tuple(
        ValidationDiagnostic(
            diagnostic_id=item.diagnostic_id,
            severity=item.severity,
            subject=_display_path(item.subject, repo_root=repo_root),
            reason=item.reason,
        )
        for item in results.diagnostics
    )
    return ValidationReport(
        target="lifecycle",
        scope="kb/work and kb/tasks",
        files_analysed=results.subjects_inspected,
        text_files=results.subjects_inspected,
        warning_subjects=len(
            {item.subject for item in diagnostics if item.severity == "warning"}
        ),
        failing_subjects=len(
            {item.subject for item in diagnostics if item.severity == "failure"}
        ),
        diagnostics=diagnostics,
    )


def format_compact_report(report: ValidationReport) -> str:
    lines = [
        f"VALIDATION {report.status.upper()}",
        f"Target: {report.target}",
        f"Scope: {report.scope}",
        f"Files analysed: {report.files_analysed}",
        f"Text files: {report.text_files}",
        (
            "Diagnostics: "
            f"{report.failure_count} failures across {report.failing_subjects} subjects; "
            f"{report.warning_count} warnings across {report.warning_subjects} subjects"
        ),
    ]
    if report.excluded_subtrees:
        lines.append(
            "Excluded subtrees: " + ", ".join(report.excluded_subtrees)
        )

    for severity, heading in (
        ("failure", "FAILURES"),
        ("warning", "WARNINGS"),
        ("info", "NOTICES"),
    ):
        selected = [
            diagnostic
            for diagnostic in report.diagnostics
            if diagnostic.severity == severity
        ]
        if not selected:
            continue
        lines.extend(("", f"{heading}:"))
        lines.extend(
            f"- {item.diagnostic_id} | {item.subject} | {item.reason}"
            for item in selected
        )

    if report.unchecked:
        lines.extend(("", "NOT CHECKED:"))
        lines.extend(
            f"- {item.diagnostic_id} | "
            f"{item.subjects[0] if len(item.subjects) == 1 else f'{len(item.subjects)} subjects'}"
            f" | {item.reason}"
            for item in report.unchecked
        )

    lines.extend(("", f"Details: {report.details_command}"))
    return "\n".join(lines)


def format_json_report(report: ValidationReport) -> str:
    payload = {
        "schema": "commonplace.validation.v1",
        "status": report.status,
        "target": report.target,
        "scope": report.scope,
        "summary": {
            "files_analysed": report.files_analysed,
            "text_files": report.text_files,
            "warning_subjects": report.warning_subjects,
            "failing_subjects": report.failing_subjects,
            "warnings": report.warning_count,
            "failures": report.failure_count,
        },
        "diagnostics": [
            {
                "id": item.diagnostic_id,
                "severity": item.severity,
                "subject": item.subject,
                "reason": item.reason,
            }
            for item in report.diagnostics
        ],
        "analysed_artifacts": [
            {
                "path": item.path,
                "type": item.note_type,
                "warnings": item.warnings,
                "failures": item.failures,
            }
            for item in report.analysed_artifacts
        ],
        "excluded_subtrees": list(report.excluded_subtrees),
        "unchecked": [
            {"id": item.diagnostic_id, "reason": item.reason, "subjects": list(item.subjects)}
            for item in report.unchecked
        ],
        "details_command": report.details_command,
    }
    if report.requested_targets:
        payload["schema"] = "commonplace.validation.batch.v1"
        del payload["target"]
        payload["targets"] = list(report.requested_targets)
    return json.dumps(payload, indent=2, sort_keys=True)


def emit_json_report(report: ValidationReport, *, output_path: Path | None) -> None:
    """Emit one JSON receipt and optionally persist those exact bytes atomically."""
    payload = (format_json_report(report) + "\n").encode("utf-8")
    if output_path is not None:
        destination = output_path.resolve()
        if not destination.parent.is_dir():
            raise OSError(
                f"validation output parent does not exist: {destination.parent}"
            )
        file_descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{destination.name}.",
            dir=destination.parent,
        )
        temporary = Path(temporary_name)
        try:
            with os.fdopen(file_descriptor, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, destination)
        finally:
            temporary.unlink(missing_ok=True)
    sys.stdout.buffer.write(payload)


def _print_full_collection_report(
    *,
    target: ResolvedValidationTarget,
    outcome: ValidationRunResults,
    repo_root: Path,
) -> None:
    warning_items: list[tuple[Path, str]] = []
    failure_items: list[tuple[Path, str]] = []
    text_count = 0
    warning_count = 0
    failure_count = 0

    for path in outcome.paths:
        results = outcome.results[path]
        if results.note_type == "text":
            text_count += 1
        print(format_block(path, results))
        if results.warns:
            warning_count += 1
            warning_items.extend((path, warning) for warning in results.warns)
        if results.fails:
            failure_count += 1
            failure_items.extend((path, failure) for failure in results.fails)

    if target.collection is None:
        return

    warning_items.extend(outcome.collection_warnings)
    print("\n=== BATCH INFO ===\n")
    print(f"Files analysed: {len(outcome.paths)}")
    print(f"Text files: {text_count}")
    print(f"Notes with warnings: {warning_count}")
    print(f"Collection warnings: {len(outcome.collection_warnings)}")
    print(f"Failing notes: {failure_count}")
    print("\nValidation-excluded subtrees:")
    if target.ignored_dirs:
        for path in target.ignored_dirs:
            print(f"- {_display_path(path, repo_root=repo_root)}")
    else:
        print("- (none)")
    print("\nCollection structure:")
    if outcome.collection_structure:
        for _path, failure in outcome.collection_structure:
            print(f"- FAIL: {failure}")
    else:
        print("- PASS: no nested COLLECTION.md files")
    print("\nWarnings:")
    if warning_items:
        for path, warning in warning_items:
            print(f"- {_display_path(path, repo_root=repo_root)}: {warning}")
    else:
        print("- (none)")
    print("\nFailures:")
    if failure_items:
        for path, failure in failure_items:
            print(f"- {_display_path(path, repo_root=repo_root)}: {failure}")
    else:
        print("- (none)")
    print("\n===")


def check_role_draft(
    candidate: Path, *, directory: Path, role: str, repo_root: Path,
    json_output: bool = False,
) -> int:
    """Print the shared findings for the draft in its role, not an acceptance verdict."""
    if not role or "/" in role or role in {".", ".."}:
        raise ValueError("--role must name a role the artifact type declares")
    # A run's working artifact binds identity fields to the run's values: the parameters the
    # analysis run pinned at start.
    run_dir = directory.resolve().parent
    values = None
    if directory.resolve().name == "artifact" and (run_dir / "parameters.json").is_file():
        values = {**json.loads((run_dir / "parameters.json").read_text(encoding="utf-8")), "run-id": run_dir.name}
    findings = [
        finding for finding in validate_draft_in_role(
            directory, role, candidate, repo_root=repo_root, run_values=values,
        ) if not finding.absent
    ]
    # Match acceptance: warnings do not refuse, but unverified evidence does.
    refused = any(not finding.warn for finding in findings)
    if json_output:
        print(json.dumps({
            "schema": "commonplace.validation.role-draft.v1",
            "status": "failed" if refused else "success",
            "draft": str(candidate.resolve()),
            "artifact": str(directory.resolve()),
            "role": role,
            "scope": "content in the role; invocation residue not checked",
            "diagnostics": [
                {
                    "role": finding.role,
                    "severity": "warning" if finding.warn else "info" if finding.info else "failure",
                    "reason": finding.message,
                    "repair": finding.repair,
                    "text": "[artifact] " + finding.render(),
                } for finding in findings
            ],
        }, indent=2, sort_keys=True))
    else:
        for finding in findings:
            print(("WARN: " if finding.warn else "") + "[artifact] " + finding.render())
        if not refused:
            print("Member content check passes; invocation residue not checked. "
                  "This is not job acceptance or claim support.")
    return int(refused)


def check_ingest_handoff(target: Path, *, record_path: Path, repo_root: Path) -> int:
    """Print the acceptance verdict for an ingest candidate against its handoff record."""
    record = load_record(record_path, repo_root=repo_root)
    if target.resolve() != record.candidate.resolve():
        raise HandoffError(f"the record's candidate is {record.candidate}, not {target.resolve()}")
    result = check_handoff(record, repo_root=repo_root)
    print_handoff_result(record, result, repo_root=repo_root)
    return 1 if result.failures else 0


@checks_library
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    output = parser.add_mutually_exclusive_group()
    output.add_argument(
        "--full",
        action="store_true",
        help="Print the complete per-artifact validation transcript.",
    )
    output.add_argument(
        "--json",
        action="store_true",
        help="Print a stable compact JSON result.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Atomically save the exact --json stdout bytes to this file path; its parent directory must exist.",
    )
    parser.add_argument(
        "--artifact", dest="artifact_directory", type=Path,
        help="Working artifact directory in which to check the positional draft (requires --role).",
    )
    parser.add_argument(
        "--role",
        help=(
            "Role the positional draft is intended for; its path comes from the type. "
            "Draft replaces the incumbent in memory, absent-member findings are omitted, "
            "writes nothing, refuses --output, and --json emits commonplace.validation.role-draft.v1 "
            "(requires --artifact)."
        ),
    )
    parser.add_argument(
        "--handoff", type=Path, metavar="RECORD",
        help=(
            "Ingest handoff record from commonplace-ingest-handoff prepare; validates the "
            "candidate at its ingest path, checks snapshot checksum and Quotes bytes, promotes "
            "ingest contract and dead-link warnings to failures, and appends the verdict to the record."
        ),
    )
    parser.add_argument(
        "targets", nargs="+", metavar="target",
        help=(
            "directory, note path or name, types, landings, redirects, "
            "lifecycle, or today/recent (requires --collection); alternatively, two or more "
            "explicit .md file paths (no directory or collection checks)"
        ),
    )
    parser.add_argument(
        "--collection",
        help="Collection name or path to scope today/recent validation.",
    )
    args = parser.parse_args(argv)
    batch = tuple(args.targets) if len(args.targets) > 1 else ()
    args.target = args.targets[0]
    if batch and any(x is not None for x in (
        args.collection, args.artifact_directory, args.role, args.handoff,
    )):
        parser.error("multiple targets take only explicit .md file paths, not single-target modes")
    if batch and any(Path(arg).suffix != ".md" for arg in batch):
        parser.error("multiple targets must be explicit .md file paths")
    if args.collection is not None and (args.target not in {"today", "recent"} or args.role):
        parser.error("--collection is only valid with today/recent")
    if (args.artifact_directory is None) != (args.role is None):
        parser.error("--artifact and --role must be supplied together")
    if args.role is not None and args.output is not None:
        parser.error("draft validation in a role writes nothing; --output is not allowed")
    if args.output is not None and not args.json:
        parser.error("--output requires --json")

    if args.handoff is not None and (args.role or args.json or args.full or args.collection):
        parser.error("--handoff takes only the candidate path")

    repo_root = Path.cwd().resolve()

    if args.handoff is not None:
        try:
            return check_ingest_handoff(Path(args.target), record_path=args.handoff, repo_root=repo_root)
        except HandoffError as exc:
            print(f"handoff validation: {exc}", file=sys.stderr)
            return 2

    if args.role is not None:
        try:
            return check_role_draft(
                Path(args.target), directory=args.artifact_directory, role=args.role,
                repo_root=repo_root, json_output=args.json,
            )
        except (OSError, UnicodeError, ValueError, TypeError) as exc:
            print(f"role validation: {exc}", file=sys.stderr)
            return 2

    if args.target == "lifecycle":
        report = build_lifecycle_report(repo_root=repo_root)
        if args.json:
            emit_json_report(report, output_path=args.output)
        else:
            print(format_compact_report(report))
        return 1 if report.failure_count else 0

    if args.target == "redirects":
        results = validate_redirect_map(repo_root=repo_root)
        if args.full:
            print(format_block(repo_root / "properdocs.yml", results))
        else:
            report = build_single_validation_report(
                target_arg=args.target,
                path=repo_root / "properdocs.yml",
                results=results,
                repo_root=repo_root,
            )
            if args.json:
                emit_json_report(report, output_path=args.output)
            else:
                print(format_compact_report(report))
        return 1 if results.fails else 0

    if args.target == "landings":
        results = validate_collection_landings(repo_root=repo_root)
        if args.full:
            print(format_block(repo_root / "kb", results))
        else:
            report = build_single_validation_report(
                target_arg=args.target,
                path=repo_root / "kb",
                results=results,
                repo_root=repo_root,
            )
            if args.json:
                emit_json_report(report, output_path=args.output)
            else:
                print(format_compact_report(report))
        return 1 if results.fails else 0

    try:
        if batch:
            paths = []
            for arg in batch:
                path = (repo_root / arg).resolve()
                if not path.is_file() or path.suffix != ".md":
                    raise ValueError(f"not a Markdown file: {arg}")
                paths.append(path)
            target = ResolvedValidationTarget(paths=tuple(dict.fromkeys(paths)))
        else:
            target = resolve_validation_target(
                args.target, repo_root=repo_root, collection=args.collection,
            )
    except (FileNotFoundError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if not target.paths and (not target.full_collection or target.collection in target.ignored_dirs):
        print("No notes matched target.", file=sys.stderr)
        return 1

    outcome = run_validation(
        target.paths,
        repo_root=repo_root,
        collection=target.collection,
        full_collection=target.full_collection,
    )
    report = build_validation_report(
        target_arg=f"explicit files ({len(target.paths)})" if batch else args.target,
        requested_targets=batch,
        target=target,
        outcome=outcome,
        repo_root=repo_root,
    )
    if args.full:
        _print_full_collection_report(
            target=target,
            outcome=outcome,
            repo_root=repo_root,
        )
    elif args.json:
        emit_json_report(report, output_path=args.output)
    else:
        print(format_compact_report(report))

    return 1 if report.failure_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
