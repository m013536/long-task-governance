# Task State Templates

Use these templates as starting points. Remove fields that do not help the task, and follow an existing repository convention when present.

## Lite: TASK.md

```md
# <Task Name>

## Intent
- Goal:
- Scope:
- Non-goals:
- Acceptance criteria:
- Constraints and risks:

## Work Queue
- [ ] <small verifiable item>

## Current State
- Phase:
- Completed:
- In progress:
- Blockers:
- Decisions:

## Repository Snapshot
- Repository/worktree:
- Branch:
- HEAD:
- Dirty changes:
- Relevant artifacts:

## Last Verification
- Time:
- Revision:
- Checks:
- Result:
- Known failures:
- Skipped checks and reasons:

## Exact Next Action
<One concrete action with a file, command, or decision.>

## Change Decisions
- <date> | pending/accepted/rejected | <change> | <reason and impact>
```

## Standard

### PLAN.md

```md
# <Task Name> Plan

## Goal
## Scope
## Non-Goals
## Constraints
## Milestones
## Acceptance Criteria
## Risks and Assumptions
```

### STATE.md

```md
# <Task Name> State

## Current Phase
## Completed
## Work Queue
- [ ] <small verifiable item>

## In Progress
## Blockers
## Decisions

## Repository Snapshot
- Repository/worktree:
- Branch:
- HEAD:
- Dirty changes:
- Relevant artifacts:

## Last Verification
- Time:
- Revision:
- Checks:
- Result:
- Known failures:
- Skipped checks and reasons:

## Exact Next Action
<One concrete action with a file, command, or decision.>
```

### LOG.md

```md
# <Task Name> Log

## <date> - Requirement Decision
- Status: pending | accepted | rejected
- Change:
- Reason:
- Impact:
- Files synchronized:

## <date> - Handoff
- Progress:
- Verification:
- Uncertain or unsynchronized state:
- Next action:
```

## Strict

Use the same fields, split by responsibility:

- `PLAN.md`: stable intent.
- `STATUS.md`: live state, repository snapshot, Last Verification, and exact next action.
- `TODO.md`: executable work queue.
- `CHANGES.md`: append-only requirement decisions and handoffs.
- `RULES.md`: optional task-specific rules that remain subordinate to higher-priority instructions.

Do not create an empty `RULES.md`. Create it only when task-specific work, coding, verification, forbidden-action, or handoff rules exist.
