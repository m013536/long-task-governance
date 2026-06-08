# Sample Task Plan

## Goal

Deliver a resumable long-running task with clear state, progress, change history, and task-local rules.

## Scope

- Create task-state files.
- Keep the files synchronized during work.
- Preserve requirement changes and handoff state.

## Non-Goals

- Replace repository-level instructions.
- Replace planning, testing, QA, review, or deployment workflows.

## Constraints

- Task-local rules must not override repository-level instructions.
- Plans created by other workflows must be synchronized into task files.
- Recorded state must be reconciled with repository reality before resumed work continues.

## Milestones

- Initialize task files.
- Execute TODOs.
- Record progress and changes.
- Prepare handoff.

## Acceptance Criteria

- `PLAN.md`, `STATUS.md`, `TODO.md`, `CHANGES.md`, and `RULES.md` exist.
- `STATUS.md` contains a concrete next step.
- `STATUS.md` records the repository snapshot and last verification.
- `TODO.md` reflects remaining work.
- Requirement decisions are recorded as pending, accepted, or rejected in `CHANGES.md`.

## Risks

- A plan may exist only in conversation and become stale.
- Requirement changes may not be synchronized into task files.
- Checked work may disagree with the active branch, worktree, or actual artifacts.
