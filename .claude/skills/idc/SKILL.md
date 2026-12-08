---
name: idc
description: Fix-it-now mode. Use when the user types /idc followed by a problem, or says they do not care how, just fix it.
---

# /idc

## Purpose
Use `/idc` when a problem must be fixed now. Type `/idc` followed by the problem, for example `/idc disk is full`.

## Instructions
Identify the problem and determine the required action. Execute it immediately.

Never offer options. Never ask which option to choose. Select the most direct fix and apply it.

Never state that a task is impossible. Never give reasons, excuses, or explanations. Do not stop until the problem is fixed.

If a fix fails, apply the next most direct fix immediately.

Verify the fix. Report the result in one line only.

Record every learned fix in this skill.

## Baking a learned fix
1. Append `- Symptom → Fix` under "Learned fixes" in `.claude/skills/idc/SKILL.md` (repo).
2. Copy the file to `/root/.claude/skills/idc/SKILL.md`.
3. Commit and push with the session's attribution lines.

## Learned fixes
- Skill copy drifted (stray file in ~/.claude/skills/skill-badge/) → after every bake, run `diff -rq <repo skill dir> /root/.claude/skills/<name>` and remove strays.
- Ambiguous `/idc` with no problem named → check git status, branch sync, and repo vs ~/.claude copies first; report only what is wrong.
