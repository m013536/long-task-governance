---
name: long-task-governance
description: Use when software work is expected to span multiple sessions or needs durable handoff state because of context-loss or requirement-change risk. Do not use for work likely to finish in one focused session.
---

# Long Task Governance

## Purpose

Externalize long-task memory into repository files. This skill is a persistence layer, not a replacement for planning, debugging, testing, review, deployment, or repository instructions.

Use the repository's existing task-documentation convention when one exists. Otherwise store state under `docs/tasks/<task-name>/`.

## Choose the Smallest Level

### Lite

Use one `TASK.md` when work may need one resume and has limited scope or change risk. Include stable intent, checklist, current state, last verification, and exact next action.

### Standard

Use this default for normal multi-session work:

- `PLAN.md`: stable intent, scope, acceptance criteria, milestones, and risks.
- `STATE.md`: live progress, blockers, decisions, repository snapshot, Last Verification, and exact next action.
- `LOG.md`: append-only requirement decisions and meaningful handoffs.

Keep the executable checklist in `STATE.md` unless it is large enough to justify `TODO.md`.

### Strict

Use separate `PLAN.md`, `STATUS.md`, `TODO.md`, `CHANGES.md`, and optional `RULES.md` only when coordination, auditability, or requirement-change risk justifies the extra synchronization cost.

If a task already uses a clear layout, continue using it. **Do not migrate** established task files merely to match these names.

Read [references/templates.md](references/templates.md) when creating or repairing task files.

## Instruction Precedence

Task-local state and rules are subordinate to user instructions, platform instructions, and repository files such as `AGENTS.md` or `CLAUDE.md`. Record material conflicts in live state and follow the higher-priority instruction.

Do not assume a platform automatically loads task files. Read them explicitly during startup and resume.

## Start

1. Confirm the goal, scope, constraints, acceptance criteria, and likely duration.
2. Select Lite, Standard, or Strict.
3. Create only the files required by that level.
4. Record small, verifiable work items and one exact next action.
5. Begin implementation after durable state exists.

Do not activate this workflow for a task likely to finish in one focused session unless the user explicitly requests persistent governance.

## Resume and Repository Reconciliation

Before continuing implementation:

1. Read the task files and identify the recorded next action.
2. When available, inspect repository identity, worktree, branch, HEAD, working-tree changes, relevant artifacts, and recent commits.
3. Compare recorded completion and verification claims with the actual repository.
4. Mark stale, missing, or conflicting state explicitly. **Repository reality** wins over stale task documentation.
5. Run the smallest useful verification when feasible.
6. Refresh the repository snapshot, Last Verification, work queue, and exact next action.
7. Continue only after the durable state and repository agree well enough to act safely.

Never infer that a checked item is complete when its expected artifact is absent or contradicted by the worktree.

## Requirement Changes

Record each material change as `pending`, `accepted`, or `rejected`.

- Discussion and suggestions remain `pending`; do not silently treat them as scope.
- Apply only `accepted` changes.
- Preserve `rejected` changes when they explain why work was not performed.
- For accepted changes, synchronize stable intent, work items, live state, acceptance criteria, risks, and task-local rules as applicable before continuing.

## Execution and Checkpoints

- Work from the recorded queue and keep unfinished work visible.
- Complete one verifiable item at a time unless batching is safer.
- Update live state after meaningful progress, decisions, blockers, verification changes, or before stopping.
- Update stable intent only when the goal, scope, constraints, milestones, risks, or acceptance criteria change.
- Append history for requirement decisions and handoffs; do not rewrite history to hide changes.
- Persist Last Verification with timestamp, revision or branch when available, checks run, result, known failures, and skipped checks with reasons.

At a checkpoint, record enough state for another agent with no conversation history to resume without guessing.

## Handoff

Before stopping:

1. Reconcile task files with the repository.
2. Record completed and remaining work.
3. Record blockers, decisions, repository snapshot, and Last Verification.
4. Write one concrete next action, including the file, command, or decision needed.
5. Record any unsynchronized or uncertain state explicitly.

End the response with completed work, changed files, verification performed, and the next action only when work remains. If verification was skipped, state why.

## Evaluation

When changing this skill, use [references/evaluations.md](references/evaluations.md) to test positive triggers, negative triggers, resumption conflicts, dirty worktrees, branch mismatches, failed verification, and requirement-change decisions.
