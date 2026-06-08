# Long Task Governance Optimization Design

## Goal

Improve the existing skill so it remains platform-neutral while matching current Agent Skills and Codex authoring guidance more closely. The revised skill should reduce false triggers and documentation overhead, and make resumed work verify repository reality before trusting recorded state.

## Scope

- Tighten the skill description and document non-trigger cases.
- Keep the skill focused on persistent state for multi-session work.
- Add lightweight and standard governance levels instead of requiring five files for every task.
- Add repository reconciliation to the resume workflow.
- Persist verification evidence and requirement-decision status.
- Move detailed templates and evaluation prompts out of `SKILL.md`.
- Add Codex UI metadata and correct Codex installation paths.
- Preserve compatibility with Claude Code and other `SKILL.md` consumers.

## Non-Goals

- Replace planning, debugging, testing, review, deployment, or repository instructions.
- Add platform-specific automation or hooks.
- Guarantee that every agent platform automatically loads task-local files.
- Publish, push, or package the repository as a plugin in this change.

## Design

### Triggering

The frontmatter description will describe only when to use the skill: work expected to span multiple sessions or work with substantial handoff, context-loss, or requirement-change risk. It will explicitly exclude work likely to finish in one focused session.

### Governance Levels

The skill will choose the smallest durable state that fits the task:

- **Lite:** one `TASK.md` for moderately long work that may need a single resume.
- **Standard:** `PLAN.md`, `STATE.md`, and `LOG.md` for normal multi-session work.
- **Strict:** the existing five responsibility areas when the task has high coordination, audit, or requirement-change risk.

Existing task directories remain valid. The agent must continue using their established files instead of migrating them without a clear benefit.

### State Responsibilities

- Stable intent: goal, scope, constraints, acceptance criteria, milestones, and risks.
- Live state: phase, completed work, current work, blockers, decisions, exact next action, repository snapshot, and last verification.
- Work queue: small verifiable tasks with unfinished work visible.
- Append-only history: accepted, rejected, or pending requirement changes and meaningful handoffs.
- Task-local rules: optional and subordinate to user, platform, and repository instructions.

Templates will live under `skills/long-task-governance/references/` so the main skill stays concise.

### Resume Reconciliation

Before continuing implementation, the agent will:

1. Read the recorded task state.
2. Inspect repository identity, worktree, branch, HEAD, working-tree changes, and relevant artifacts when Git is available.
3. Compare recorded completion and verification claims with repository reality.
4. Mark stale or conflicting state explicitly.
5. Run the smallest useful verification when feasible.
6. Record a concrete next action before continuing.

Repository reality wins over stale task documentation. Conflicts are recorded rather than silently overwritten.

### Requirement Changes

Changes will carry a status of `pending`, `accepted`, or `rejected`. Discussion or suggestions must not silently become accepted scope. Accepted changes synchronize stable intent, work queue, live state, and rules as applicable.

### Verification

Live state will persist:

- timestamp
- branch and commit when available
- commands or checks run
- result
- known failures or skipped checks

Final responses will summarize completed work, changed files, verification, and the next action only when work remains.

## Files

- Revise `skills/long-task-governance/SKILL.md`.
- Add `skills/long-task-governance/references/templates.md`.
- Add `skills/long-task-governance/references/evaluations.md`.
- Add `skills/long-task-governance/agents/openai.yaml`.
- Revise `README.md`.
- Update `examples/sample-task/` to demonstrate the standard model and reconciliation fields.

## Validation

- Validate YAML frontmatter and required metadata.
- Confirm the name matches the skill directory.
- Check that the description stays concise and contains trigger boundaries.
- Check required reference and metadata files exist.
- Run positive and negative trigger scenarios from the evaluation reference.
- Run resume scenarios covering stale state, dirty worktrees, branch changes, failed verification, and requirement changes.
- Review the final diff for duplicated instructions and platform-specific assumptions.

## Compatibility

The main workflow remains instruction-only and uses no Codex-only tools. Codex-specific installation and optional metadata are documented separately. Existing five-file tasks continue to work without forced migration.
