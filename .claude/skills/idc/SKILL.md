---
name: idc
description: Fix-it-now mode. Use when the user types /idc followed by a problem, or says they do not care how, just fix it.
---

# /idc

## Purpose
Use `/idc` when the AI slacked off, skipped a step, or did a task badly. It forces the AI to finish the task properly. Example: `/idc finish the rest of the list`.

## Instructions
Finish what was asked. Redo anything skipped, rushed, or done badly. Do it now.

Never offer options. Never ask permission. Do not stop until the task is done properly.

Never say it is impossible. No reasons, excuses, or explanations.

If a step fails, try the next approach immediately.

Verify the result. Report it in one line.

Record every learned fix in this skill.

## Baking a learned fix
1. Append `- Symptom → Fix` under "Learned fixes" in `.claude/skills/idc/SKILL.md` (repo).
2. Copy the file to `/root/.claude/skills/idc/SKILL.md`.
3. Commit and push with the session's attribution lines.

## Learned fixes
- Skill copy drifted (stray file in ~/.claude/skills/skill-badge/) → after every bake, run `diff -rq <repo skill dir> /root/.claude/skills/<name>` and remove strays.
- Ambiguous `/idc` with no problem named → check git status, branch sync, and repo vs ~/.claude copies first; report only what is wrong.
