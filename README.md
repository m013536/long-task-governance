# Long Task Governance Skill

A platform-neutral agent skill for long-running software work.

It helps coding agents preserve task state across long sessions, context limits, requirement changes, and resumable implementation work.

## What It Does

For each long-running task, the agent creates and maintains task-state files under:

```txt
docs/tasks/<task-name>/
```

Required files:

- `PLAN.md`: stable task plan
- `STATUS.md`: current progress and next step
- `TODO.md`: executable checklist
- `CHANGES.md`: requirement change history
- `RULES.md`: task-local operating rules

The skill is designed to work with Claude Code, Codex, Cursor, OpenCode, and other agents that support `SKILL.md`-style skills or reusable agent instructions.

## Install

### Claude Code

Copy the skill folder:

```txt
skills/long-task-governance/
```

to:

```txt
~/.claude/skills/long-task-governance/
```

### Codex

Copy the skill folder:

```txt
skills/long-task-governance/
```

to your Codex skills directory, commonly:

```txt
~/.codex/skills/long-task-governance/
```

or the skills directory configured by your Codex environment.

## Trigger Examples

```txt
Use long-task-governance. This is a long-running project.
```

```txt
This task may span multiple sessions and requirements may change.
```

```txt
这是一个长任务项目，使用 long-task-governance。
```

```txt
这个任务会持续很多天，先建立任务状态文件。
```

## Platform Notes

This skill uses task-local `RULES.md` for portability. It does not assume that every platform automatically loads this file.

Repository-level instructions such as `AGENTS.md`, `CLAUDE.md`, or equivalent platform files remain higher-priority. `RULES.md` may add task-specific constraints, but must not override repository-level rules.

## Examples

See `examples/sample-task/` for a minimal example of the five task-state files.
