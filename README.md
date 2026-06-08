# Long Task Governance Skill

A platform-neutral Agent Skill for software work that spans multiple sessions or needs durable handoff state.

It helps an agent preserve intent, progress, requirement decisions, repository context, verification evidence, and an exact next action without relying only on conversation history.

## Governance Levels

- **Lite:** one `TASK.md` for limited work that may need a single resume.
- **Standard:** `PLAN.md`, `STATE.md`, and `LOG.md` for normal multi-session work.
- **Strict:** separate plan, status, TODO, change-history, and optional rule files when coordination or audit risk justifies them.

Existing task layouts remain valid and should not be migrated without a clear benefit.

## Install

Copy `skills/long-task-governance/` into a skill discovery directory.

### Codex

User scope:

```txt
$HOME/.agents/skills/long-task-governance/
```

Repository scope:

```txt
$REPO_ROOT/.agents/skills/long-task-governance/
```

Codex detects skill changes automatically. Restart Codex if an update does not appear.

### Claude Code

```txt
~/.claude/skills/long-task-governance/
```

### Other Agents

Use the platform's directory for `SKILL.md`-compatible Agent Skills or reusable instructions.

## Trigger Examples

```txt
Use long-task-governance. This implementation will span several sessions.
```

```txt
This refactor may exceed one context window. Keep durable handoff state.
```

```txt
这是一个跨多轮会话的长任务，使用 long-task-governance。
```

The skill should not trigger for ordinary focused fixes or explanations expected to finish in one session unless explicitly requested.

## Key Behavior

On resume, the agent compares recorded state with the actual repository, branch, revision, working-tree changes, artifacts, and verification evidence. Repository reality takes precedence over stale documentation.

Requirement changes are recorded as `pending`, `accepted`, or `rejected`, so suggestions do not silently become committed scope.

## Contents

- `skills/long-task-governance/SKILL.md`: core workflow.
- `skills/long-task-governance/references/templates.md`: Lite, Standard, and Strict state templates.
- `skills/long-task-governance/references/evaluations.md`: trigger and recovery scenarios.
- `skills/long-task-governance/agents/openai.yaml`: optional Codex UI metadata.
- `examples/sample-task/`: a Strict-layout compatibility example.

## Precedence

Task-local state and rules never override user instructions, platform instructions, or repository-level files such as `AGENTS.md` and `CLAUDE.md`.

## Validate

```powershell
python tests/validate_skill.py
```
