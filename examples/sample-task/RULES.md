# Sample Task Rules

## Work Rules

- Read all task-state files before resuming work.
- Reconcile recorded state with repository reality before continuing.
- Keep plans created by other workflows synchronized into task files.

## Coding Rules

- Follow the repository's existing coding conventions.

## Verification Rules

- Persist verification time, revision, checks, result, and known failures in `STATUS.md`.
- Record verification performed in the final response.
- If verification is not run, explain why.

## Forbidden Actions

- Do not let task-local rules override repository-level instructions.
- Do not silently drop unfinished TODOs or requirement changes.

## Handoff Rules

- Before stopping, update `STATUS.md` with an exact next action.
- Ensure `TODO.md` reflects completed and remaining work.
