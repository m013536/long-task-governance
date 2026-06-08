# Long Task Governance Optimization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the long-task-governance skill concise, correctly discoverable, safer to resume, and easier to validate across Agent Skills-compatible platforms.

**Architecture:** Keep the main `SKILL.md` as a compact platform-neutral workflow. Move detailed state templates and evaluation scenarios into one-level `references/`, add optional Codex metadata, and use a deterministic repository validator to enforce structural requirements.

**Tech Stack:** Markdown, YAML, Python standard library, Git.

---

### Task 1: Add Failing Structural Validation

**Files:**
- Create: `tests/validate_skill.py`

- [x] **Step 1: Write a validator for the intended structure**

The validator must check:

- frontmatter contains matching `name` and a bounded `description`
- description includes a multi-session trigger and a single-session exclusion
- `SKILL.md` contains governance-level selection, repository reconciliation, verification persistence, and requirement decision states
- `references/templates.md`, `references/evaluations.md`, and `agents/openai.yaml` exist
- README documents current Codex `.agents/skills` locations

- [x] **Step 2: Run the validator against the current skill**

Run:

```powershell
python tests/validate_skill.py
```

Expected: FAIL with missing governance levels, reconciliation fields, references, metadata, and current Codex installation paths.

- [x] **Step 3: Commit the failing validator**

```powershell
git add tests/validate_skill.py
git commit -m "test: define optimized skill requirements"
```

### Task 2: Rewrite the Core Skill

**Files:**
- Modify: `skills/long-task-governance/SKILL.md`

- [x] **Step 1: Tighten frontmatter**

Use a concise trigger-only description that covers multi-session work, durable handoff, context loss, and requirement-change risk while excluding work expected to finish in one focused session.

- [x] **Step 2: Replace the fixed five-file requirement**

Add Lite, Standard, and Strict governance levels. Require the smallest sufficient level and preserve established task layouts.

- [x] **Step 3: Add resume reconciliation**

Require comparison of recorded state with repository, worktree, branch, HEAD, dirty changes, relevant artifacts, and last verification when available. Repository reality wins over stale documentation.

- [x] **Step 4: Add durable verification and requirement decisions**

Persist timestamp, revision, checks, result, known failures, and skipped checks. Mark requirement changes as pending, accepted, or rejected.

- [x] **Step 5: Remove duplicate instructions**

Keep the core workflow under roughly 1,000 words and link detailed templates and evaluations instead of repeating field lists.

### Task 3: Add Progressive-Disclosure Resources

**Files:**
- Create: `skills/long-task-governance/references/templates.md`
- Create: `skills/long-task-governance/references/evaluations.md`

- [x] **Step 1: Add state templates**

Provide concrete Lite, Standard, and Strict templates. Include repository snapshot, last verification, exact next action, and requirement decision status.

- [x] **Step 2: Add evaluation scenarios**

Document positive triggers, negative triggers, stale-state recovery, dirty-worktree recovery, branch mismatch, failed verification, and pending requirement-change scenarios with expected behavior.

### Task 4: Add Codex Metadata and Update Documentation

**Files:**
- Create: `skills/long-task-governance/agents/openai.yaml`
- Modify: `README.md`
- Modify: `examples/sample-task/PLAN.md`
- Modify: `examples/sample-task/STATUS.md`
- Modify: `examples/sample-task/TODO.md`
- Modify: `examples/sample-task/CHANGES.md`
- Modify: `examples/sample-task/RULES.md`

- [x] **Step 1: Generate Codex metadata**

Add display name, concise description, a default prompt explicitly naming `$long-task-governance`, and implicit invocation policy.

- [x] **Step 2: Correct installation guidance**

Document Codex user scope at `$HOME/.agents/skills/` and repository scope at `$REPO_ROOT/.agents/skills/`. Keep platform-neutral and Claude Code guidance.

- [x] **Step 3: Update the sample**

Show compatibility with the Strict layout while adding repository snapshot, last verification, exact next action, and accepted requirement-change status.

### Task 5: Verify and Review

**Files:**
- Modify as needed based on validation findings.

- [x] **Step 1: Run deterministic validation**

```powershell
python tests/validate_skill.py
```

Expected: PASS.

- [x] **Step 2: Run the official skill validator**

```powershell
python C:\Users\Administrator\.codex\skills\.system\skill-creator\scripts\quick_validate.py skills\long-task-governance
```

Expected: valid skill output.

- [x] **Step 3: Check formatting and size**

```powershell
git diff --check
python -c "from pathlib import Path; print(len(Path('skills/long-task-governance/SKILL.md').read_text(encoding='utf-8').split()))"
```

Expected: no whitespace errors and a concise core skill.

- [x] **Step 4: Review the complete diff**

Confirm the implementation matches the design, contains no placeholders, preserves platform neutrality, and does not force migration of existing task layouts.

- [x] **Step 5: Commit the implementation**

```powershell
git add README.md skills examples tests docs/superpowers/plans
git commit -m "feat: strengthen long task governance skill"
```
