"""What commonplace-init installs: the scaffold manifest as data.

`commonplace.cli.init_project` executes this manifest. Changing what ships —
directories, scaffold files, templates, promoted skills — is an edit here,
not in installer code.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ScaffoldManifest:
    """One Commonplace project scaffold.

    File/template entries are (scaffold_relative_path, target_relative_path)
    pairs; sources resolve from packaged `commonplace/_data/` or a source
    checkout. The library itself is not scaffolded: projects read it from the
    installed package (see `commonplace.lib.library`).
    """

    directories: tuple[Path, ...]
    files: tuple[tuple[str, str], ...]
    templates: tuple[tuple[str, str], ...]
    skills_dirs: tuple[Path, ...]
    promoted_skills: tuple[str, ...]
    router_skill: str


MANIFEST = ScaffoldManifest(
    directories=(
        # User collections — start empty; user adds their own content.
        Path("kb/notes"),
        Path("kb/notes/types"),
        Path("kb/reference"),
        Path("kb/reference/types"),
        Path("kb/instructions"),
        Path("kb/tags"),
        # User-space operating directories; collection files are seeded below.
        Path("kb/sources"),
        Path("kb/sources/types"),
        Path("kb/tasks"),
        Path("kb/work"),
        Path("kb/reports"),
        Path("kb/workflow-state/data/current"),
        Path("kb/workflow-state/data/current/connect"),
        Path("kb/reports/retained"),
        Path("kb/reports/types"),
    ),
    # Single files copied byte-for-byte. Every type Commonplace code or
    # procedures produce is a global type read from the installed library.
    # User-collection contract,
    # landing, and local-policy templates seed empty collections.
    files=(
        ("kb/sources/.gitignore", "kb/sources/.gitignore"),
        ("templates/user-sources-COLLECTION.md", "kb/sources/COLLECTION.md"),
        ("templates/user-sources-README.md", "kb/sources/README.md"),
        ("templates/user-notes-COLLECTION.md", "kb/notes/COLLECTION.md"),
        ("templates/user-notes-README.md", "kb/notes/README.md"),
        ("templates/user-reference-COLLECTION.md", "kb/reference/COLLECTION.md"),
        ("templates/user-reference-README.md", "kb/reference/README.md"),
        ("templates/user-instructions-COLLECTION.md", "kb/instructions/COLLECTION.md"),
        ("templates/user-instructions-README.md", "kb/instructions/README.md"),
        ("templates/user-tags-COLLECTION.md", "kb/tags/COLLECTION.md"),
        ("templates/user-tags-README.md", "kb/tags/README.md"),
        ("templates/user-work-COLLECTION.md", "kb/work/COLLECTION.md"),
        ("templates/user-work-README.md", "kb/work/README.md"),
        ("templates/user-reports-COLLECTION.md", "kb/reports/COLLECTION.md"),
        ("templates/user-reports-README.md", "kb/reports/README.md"),
        ("templates/user-workflow-state-COLLECTION.md", "kb/workflow-state/COLLECTION.md"),
        ("templates/user-workflow-state-README.md", "kb/workflow-state/README.md"),
        ("templates/user-workflow-data-README.md", "kb/workflow-state/data/README.md"),
        ("templates/user-reports-retained-README.md", "kb/reports/retained/README.md"),
        ("templates/user-workflow-state-gitignore", "kb/workflow-state/.gitignore"),
    ),
    # Resolved with project-specific replacements at install time.
    templates=(
        ("AGENTS.md.template", "AGENTS.md.template"),
        ("templates/CLAUDE.md.template", "CLAUDE.md.template"),
    ),
    # Skill directories for supported runtimes; init writes a stub per skill
    # into each, redirecting to the real skill in the installed library.
    skills_dirs=(
        Path(".claude/skills"),
        Path(".agents/skills"),
    ),
    promoted_skills=(
        "cp-skill-write",
        "cp-skill-develop",
        "cp-skill-edit",
        "cp-skill-connect",
        "cp-skill-convert",
        "cp-skill-health-check",
        "cp-skill-ingest",
        "cp-skill-snapshot-web",
        "cp-skill-review",
        "cp-skill-automated-revision",
        "cp-skill-ground",
        "cp-skill-add-collection",
    ),
    # Indexes the library's instructions by name; receives a stub like the others.
    router_skill="cp-skill-library",
)
