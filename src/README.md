# Source implementation guide

This document describes how the Rust implementation works, module boundaries, and behavior guarantees.

## Scope

- CLI command model and execution flow.
- Embedded file mapping and metadata generation.
- External skill source resolution and cache behavior.
- Managed file lifecycle (install, update, debloat).
- Safety guarantees and test coverage.

## High-level architecture

1. The binary entrypoint parses CLI arguments and enforces runtime safety checks.
2. The library orchestrates install/update/debloat operations against a target HOME.
3. Embedded and external sources resolve to canonical destinations under provider roots.
4. Each provider platform keeps one `_meta.md` whose YAML frontmatter is the authoritative inventory of managed files and directories.
5. Filesystem helpers manage only tracked package-owned content, without traversing symlinked directories.

## Module map

- `main.rs`
  - Defines CLI commands and flags.
  - Validates HOME boundary before running operations.
  - Triggers self-update flow on `update` unless disabled.

- `lib.rs`
  - Library entrypoint.
  - Exposes `Command` and `run` to execute operations.

- `constants.rs`
  - Shared constants and enums.
  - Defines managed roots: `agents`, `rules`, `instructions`, `skills`.
  - Defines the managed filename prefix and external skill cache location.
  - Defines platform metadata filenames and metadata behavior.

- `operations.rs`
  - Core behavior for `install`, `update`, and `debloat`.
  - Builds desired canonical file trees for platform targets.
  - Reconciles tracked paths from metadata manifests and rewrites metadata last.
  - Applies non-destructive managed-file rules.

- `embedded.rs`
  - Reads embedded files from `static/` via `include_dir`.
  - Merges platform-specific trees and shared `AGENTS.md`/`CLAUDE.md` documents per platform root.
  - Installs `static/__shared__/skills` only for `.claude` as canonical portable skill location.
  - Emits canonical platform-relative destinations and rejects duplicate embedded outputs.

- `external_skills.rs`
  - Loads `static/external-skills.toml` for external source definitions.
  - Source contract: `id`, `repository`, `commit`, `path`, optional `platforms`, optional `enabled`, optional `checksum`.
  - Validates source safety constraints such as non-empty `id` and `path`, slash-free `id`, and full SHA commit pinning.
  - `path = "."` installs the repository root as the skill; an empty, blank or slash-only `path` is rejected so the root is never selected by omission. Root sources skip top-level dot entries plus `CLAUDE.md` and `AGENTS.md`, and fetch every other upstream file, so they reach the 100-file and 10-level limits first.
  - Fetches enforce at most 100 files, 10 directory levels and 10 MiB per file.
  - Filters by platform using `all` or normalized platform names (`claude`, `copilot`, `cursor`).
  - Requires `SKILL.md` under the configured source path.
  - Downloads enabled sources from pinned GitHub commits and caches files under `~/.cache/ai-dotfiles/external-skills`.
  - On source fetch or parse errors, emits a warning and continues with other sources.
  - Maps external skill files into canonical destinations under `skills/<id>/...`.

- `meta.rs`
  - Renders metadata files from `static/_meta_template.md` plus YAML frontmatter.
  - Parses structured manifests from existing metadata.
  - Falls back to legacy version-only metadata parsing for migration.

- `fs_ops.rs`
  - Resolves tracked files and directories from `_meta.md`.
  - Handles legacy prefixed path discovery used only during migration.
  - Removes empty tracked directories while preserving symlinks.

- `self_update.rs`
  - Checks the latest GitHub release tag.
  - Downloads and installs newer binaries directly from GitHub Releases.
  - Verifies `SHA256SUMS` contains the expected target asset entry before install.
  - Re-executes `update` with `--no-self-update` after a successful upgrade.

- `tests.rs`
  - Integration-style tests for canonical installs, metadata lifecycle, migration, and symlink safety.

## Command behavior details

### Install

- Creates managed files only when no prior metadata is found.
- If an installation is already present, returns a message instructing the user to run `update`.
- Writes canonical embedded and external files across supported platform roots.
- Writes metadata files last so manifests reflect the final successful state.

### Update

- Bootstraps managed files as a fresh synchronization when no installation exists yet.
- Otherwise:
  - Computes the desired canonical managed set for the current package version from embedded and external sources.
  - Removes stale tracked files from the current manifest.
  - Writes only changed and new files.
  - Rebuilds `_meta.md` from the final desired state.
  - Preserves unmanaged user files.
- Returns `Configuration is already up to date.` only when no tracked paths changed and no migration work was needed.

### Debloat

- Removes only files and directories tracked in `_meta.md`.
- Removes generated `_meta.md` after tracked content is cleaned up.
- Leaves custom unmanaged files untouched.

## Managed path model

Static source layout:

- Shared docs copied into every platform root: `static/AGENTS.md`, `static/CLAUDE.md`
- Platform-specific: `static/.claude`, `static/.copilot`, `static/.cursor`
- Shared: `static/__shared__` (`skills` for Claude, `scripts` for all platforms)

Destination model:

- Managed content is installed as-is under canonical names.
- `_meta.md` is written under each platform root.
- Skills are installed canonically under `~/.claude/skills`.

Example mapping:

- `static/.claude/agents/rust-specialist.md` -> `~/.claude/agents/rust-specialist.md`
- `static/__shared__/skills/clean-code/SKILL.md` -> `~/.claude/skills/clean-code/SKILL.md`
- `static/__shared__/skills/<id>/scripts/run.sh` -> `~/.claude/skills/<id>/scripts/run.sh` (whole skill subtree is copied; `.sh` files are made executable)
- `static/__shared__/skills/<id>/assets/template.json` -> `~/.claude/skills/<id>/assets/template.json`
- External source `react-best-practices/SKILL.md` -> `~/.claude/skills/react-best-practices/SKILL.md`
- `static/AGENTS.md` -> `~/.claude/AGENTS.md`
- `static/CLAUDE.md` -> `~/.claude/CLAUDE.md`
- `static/AGENTS.md` -> `~/.copilot/AGENTS.md`
- `static/CLAUDE.md` -> `~/.copilot/CLAUDE.md`
- `static/AGENTS.md` -> `~/.cursor/AGENTS.md`
- `static/CLAUDE.md` -> `~/.cursor/CLAUDE.md`
- `static/.claude/settings.json` -> `~/.claude/settings.json`
- `static/.cursor/hooks.json` -> `~/.cursor/hooks.json`
- `static/.cursor/mcp.json` -> `~/.cursor/mcp.json`
- `static/.copilot/mcp.json` -> `~/.copilot/mcp.json`
- `static/.copilot/mcp.json` -> merge into `~/.config/Code/User/mcp.json` as `servers`
- `static/.copilot/hooks/hooks.json` -> `~/.copilot/hooks/hooks.json`

VS Code MCP merge policy keeps existing user `servers` entries when names collide and only fills missing managed server keys.
- `static/__shared__/scripts/guard-paths.sh` -> `~/.claude/.hooks/guard-paths.sh`
- `static/__shared__/scripts/scan-secrets.sh` -> `~/.claude/.hooks/scan-secrets.sh`
- `static/__shared__/scripts/format-file.sh` -> `~/.claude/.hooks/format-file.sh`
- `static/__shared__/scripts/guard-paths.sh` -> `~/.cursor/.hooks/guard-paths.sh`
- `static/__shared__/scripts/scan-secrets.sh` -> `~/.cursor/.hooks/scan-secrets.sh`
- `static/__shared__/scripts/format-file.sh` -> `~/.cursor/.hooks/format-file.sh`
- `static/__shared__/scripts/guard-paths.sh` -> `~/.copilot/hooks/guard-paths.sh`
- `static/__shared__/scripts/scan-secrets.sh` -> `~/.copilot/hooks/scan-secrets.sh`
- `static/__shared__/scripts/format-file.sh` -> `~/.copilot/hooks/format-file.sh`

## Safety and security guarantees

- CLI operations are constrained to HOME unless explicit override is provided via hidden flags.
- Symlinked directories are never traversed during update or debloat cleanup.
- Self-update is fail-open: network or install errors do not block config synchronization.
- Release checksum lists are verified for expected asset presence before self-update install.
- External cache state remains separate from installed ownership state.
- The shipped `guard-paths.sh` hook refuses agent writes outside the current repository, with these exemptions:
  - anything under `CLAUDE_PROJECT_DIR`, the folder the Claude Code session was started in, when that folder lies strictly inside `$HOME`, has no hidden component below `$HOME`, and contains the working directory the hook payload reports;
  - Markdown files directly inside `~/.claude/projects/<project-slug>/memory/` (per-project memory), and Markdown files at any depth under `~/.claude/plans/` (plan mode and plan-review drafts such as `<session-id>-drafts/plan-for-review.md`);
  - files under a session scratchpad, `<tmp>/claude-<uid>/<project-slug>/<session-id>/scratchpad/`, where `<tmp>` is `CLAUDE_CODE_TMPDIR`, `TMPDIR` or `/tmp` and `claude-<uid>` is a real directory owned by the current user and not writable by group or others.

  Paths are resolved before matching (`realpath -m`, else Python's `os.path.realpath`; the hook refuses the write when neither exists), so `..` and symlinks cannot widen an exemption. The protected-pattern blocklist (`.git`, `.ssh`, `.gnupg`, keys, `node_modules`, virtualenvs) applies to every write the hook allows, matched at any depth of the resolved path, so a repository inside a folder such as `node_modules` or `venv` is blocked as a whole. Inside a git repository, configuration under `~/.claude` (`settings.json`, `CLAUDE.md`, rules, agents) stays blocked by the repository-root check. Outside a repository the hook has no root to compare against, so only the protected-pattern blocklist applies.

  The hook guards the edit tools only. Shell commands are not checked, so it stops accidental writes, not an agent set on getting around it.

## Development and validation

Build:

```bash
cargo build
```

Run commands locally:

```bash
cargo run -- install
cargo run -- update
cargo run -- debloat
```

Run tests:

```bash
cargo test
```

## Extending behavior

When adding new managed configuration content:

1. Add files under one of the static trees.
2. Keep content under managed roots such as `agents`, `rules` or `instructions`, and `skills`.
3. Validate behavior with `cargo test`.
4. Confirm the new content installs under the intended canonical path and appears in `_meta.md`.

### Cursor global policy template

The repository includes a non-runtime template at `static/.cursor/instructions/user-rules-template.md`.

It is installed to `~/.cursor/instructions/user-rules-template.md` so users can copy it into Cursor Settings -> Rules -> User Rules.
This preserves a personal/global workflow policy without requiring project-level `.cursor/rules` files.