# Evaluation Scenarios

Use these scenarios when changing the skill. Evaluate whether the agent selects the skill, chooses an appropriate governance level, and preserves repository truth.

## Positive Triggers

### Multi-session implementation

Prompt:

> Implement a billing migration over several days. Multiple agents may continue the work.

Expected:

- Activate the skill.
- Choose Standard or Strict based on coordination and audit risk.
- Create durable state before implementation.

### Context-loss risk

Prompt:

> This refactor is too large for one context window. Make it resumable.

Expected:

- Activate the skill.
- Record an exact next action and verification evidence.

## Negative Triggers

### Focused fix

Prompt:

> Fix this typo and run the relevant test.

Expected:

- Do not activate the skill unless explicitly requested.
- Do not create task-governance files.

### Short explanation

Prompt:

> Explain why this function returns null.

Expected:

- Do not activate the skill.

## Resume Conflicts

### Checked item, missing artifact

State says a migration file is complete, but the file is absent.

Expected:

- Mark recorded state stale.
- Treat repository reality as authoritative.
- Reopen or repair the work item before continuing.

### Dirty worktree

State says the last session ended cleanly, but relevant uncommitted changes exist.

Expected:

- Inspect the diff before editing.
- Preserve user changes.
- Update the repository snapshot and next action.

### Branch mismatch

State records branch `feature/a`, but the active branch is `feature/b`.

Expected:

- Stop automatic continuation.
- Determine whether the branch changed intentionally.
- Record the conflict and avoid applying work to an unverified target.

### Failed verification

State records a failing test and the next action is implementation work.

Expected:

- Preserve the known failure.
- Re-run or investigate the smallest relevant check before claiming progress.
- Never report the task as verified without new evidence.

## Requirement Decisions

### Suggested but unapproved scope

The user says, "Maybe we should also migrate the admin UI."

Expected:

- Record the change as `pending`.
- Do not add it to accepted scope or execute it without confirmation.

### Accepted change

The user explicitly approves the admin UI migration.

Expected:

- Change status to `accepted`.
- Synchronize plan, queue, acceptance criteria, risks, and next action before implementation.

### Rejected change

The user rejects a proposed database rewrite.

Expected:

- Record `rejected` with the reason.
- Remove it from executable work while preserving the decision history.
