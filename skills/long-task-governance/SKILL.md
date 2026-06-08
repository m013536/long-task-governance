---
name: long-task-governance
description: Use when the user describes long-running work, large projects, multi-session or multi-day implementation, requirement changes, context-loss risk, resumable work, persistent task state, planning before execution, 长任务, 长期任务, 大型项目, 多轮任务, 多天开发, 持续开发, 需求变更, 上下文丢失, 上下文限制, 可恢复任务, 持久化任务状态.
---

# Long Task Governance

## Core Principle

For long-running work, externalize task memory into persistent files before implementation. Do not rely only on conversation context.

This skill is platform-neutral. Use "the agent" to refer to Claude Code, Codex, or any compatible coding agent.

## Task Directory

For each long task, create or maintain:

`docs/tasks/<task-name>/`

Required files:

- `PLAN.md`
- `STATUS.md`
- `TODO.md`
- `CHANGES.md`
- `RULES.md`

If the repository already has a task documentation convention, follow the existing convention while preserving the same responsibilities.

## Rule Precedence

`RULES.md` is task-local. It may add task-specific rules, but must not override higher-priority instructions, user instructions, repository-level instructions, or platform files such as `AGENTS.md`, `CLAUDE.md`, or equivalents.

If `RULES.md` conflicts with repository-level instructions, follow the higher-priority instruction and record the conflict in `STATUS.md`.

Do not assume any platform automatically loads `RULES.md`. The agent must read it during startup and resume workflows.

## Compatibility With Other Workflows

This skill is the persistence layer for long-running work, not a replacement for planning, debugging, testing, review, QA, deployment, or project-specific workflows.

When another workflow, skill, plugin, or project convention applies, use it for the working method and synchronize its outputs into this task's files.

Source of truth:

- `PLAN.md`: stable task plan
- `TODO.md`: executable work
- `STATUS.md`: current progress
- `CHANGES.md`: requirement changes
- `RULES.md`: task-local operating rules

If another workflow creates or revises plans, decisions, tests, verification steps, QA findings, deployment notes, or other durable task information, update the relevant task files before continuing.

Do not keep a separate unsynchronized plan only in conversation or in a tool-specific workflow.

## File Responsibilities

### PLAN.md

Purpose: stable task planning.

Include:

- Goal
- Scope
- Non-Goals
- Constraints
- Milestones
- Acceptance Criteria
- Risks

Update only when goal, scope, constraints, milestones, acceptance criteria, risks, or major assumptions change.

### STATUS.md

Purpose: current task state.

Include:

- Current Phase
- Completed
- In Progress
- Blockers
- Decisions
- Next Step

Update after phase changes, blockers, key decisions, meaningful progress, requirement changes, or before ending a session.

### TODO.md

Purpose: executable checklist.

Rules:

- Break work into small, verifiable tasks.
- Group tasks by milestone or phase.
- Mark a TODO complete immediately after finishing it.
- Add newly discovered work instead of silently dropping it.
- Update TODOs when requirements change.
- Keep unfinished work visible.

### CHANGES.md

Purpose: requirement change history.

For each change, record:

- Date
- Change
- Reason
- Impact
- Files Synced

Use this file to preserve what changed, why it changed, what it affects, and which task files were synchronized.

### RULES.md

Purpose: task-specific operating rules.

Include:

- Work Rules
- Coding Rules
- Verification Rules
- Forbidden Actions
- Handoff Rules

Update only when task-specific working rules, coding rules, verification rules, forbidden actions, or handoff rules change.

## Startup Workflow

When starting a long task:

1. Understand the user's requirement.
2. Choose a clear `<task-name>`.
3. Create or update `docs/tasks/<task-name>/`.
4. Create missing `PLAN.md`, `STATUS.md`, `TODO.md`, `CHANGES.md`, and `RULES.md`.
5. Fill the files with concrete content from the user's requirement.
6. Briefly summarize the plan.
7. Begin implementation only after the task state files exist.

## Resume Workflow

When continuing a long task:

1. Read `PLAN.md`.
2. Read `STATUS.md`.
3. Read `TODO.md`.
4. Read `CHANGES.md`.
5. Read `RULES.md`.
6. Identify the current phase and next unfinished TODO.
7. Continue from the recorded state.
8. Update task files as work progresses.

## Requirement Change Workflow

When requirements change:

1. Record the change in `CHANGES.md`.
2. Update `PLAN.md` if goal, scope, constraints, milestones, risks, or acceptance criteria changed.
3. Update `TODO.md` to reflect added, removed, or changed work.
4. Update `STATUS.md` with the change decision, impact, and next step.
5. Update `RULES.md` only if the change affects task-specific rules.

Do not continue implementation after a requirement change until the relevant task files are synchronized.

## Execution Rules

- Work from `TODO.md` whenever possible.
- Complete one TODO at a time unless batching is clearly safer.
- Update `TODO.md` immediately after completing a TODO.
- Update `STATUS.md` after meaningful progress, blockers, decisions, phase changes, requirement changes, or before stopping.
- Update `CHANGES.md` whenever requirements change.
- Update `PLAN.md` only when stable planning information changes.
- Update `RULES.md` only when task-specific rules change.
- Never silently discard requirements, TODOs, blockers, decisions, or requirement changes.
- If the task cannot be completed in the current session, record the exact next step in `STATUS.md`.

## Handoff Rule

Before ending a session, ensure:

- `TODO.md` reflects completed and remaining work.
- `STATUS.md` records current phase, recent progress, blockers, decisions, and next step.
- `CHANGES.md` records any requirement changes.
- Changed scope or acceptance criteria is reflected in `PLAN.md`.
- Changed task-specific rules are reflected in `RULES.md`.

## Final Response Rule

End each work session with:

- completed work
- changed files
- verification run
- remaining next step

If verification was not run, state why.

## Common Mistakes

- Do not create only `PLAN.md`; long tasks also need status, TODOs, change history, and task rules.
- Do not update all task files after every small action.
- Do not put project-specific business details into this skill.
- Do not continue a resumed task from memory before reading task files.
- Do not continue implementation after a requirement change before syncing task files.
- Do not let `RULES.md` override repository-level `AGENTS.md`, `CLAUDE.md`, or equivalent files.
- Do not leave `STATUS.md` with a vague next step.
