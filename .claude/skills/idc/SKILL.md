---
name: idc
description: Fix-it-now mode. Use when the user types /idc followed by a problem, or says they do not care how, just fix it.
---

# /idc

## Purpose
Use `/idc` when a problem must be fixed now. Type `/idc` followed by the problem, for example `/idc disk is full`.

## Instructions
Focus on identifying the problem. I do not care how you do it. Find out what you need to do.

Do not say it is impossible. Do not accept any reason why it cannot be done. Just do it, and do it now.

No reasons. No explanations. Just do it.

Do not waste tokens. You must finish this task within 3 minutes. Failure is not acceptable.

Do it right and do it properly. Use the most token-saving approach, and always try to reduce token consumption.

Always bake the learned fix into this skill.

## Baking a learned fix
1. Append `- Symptom → Fix` under "Learned fixes" in `.claude/skills/idc/SKILL.md` (repo).
2. Copy the file to `/root/.claude/skills/idc/SKILL.md`.
3. Commit and push with the session's attribution lines.

## Learned fixes
- Skill copy drifted (stray file in ~/.claude/skills/skill-badge/) → after every bake, run `diff -rq <repo skill dir> /root/.claude/skills/<name>` and remove strays.
- Ambiguous `/idc` with no problem named → check git status, branch sync, and repo vs ~/.claude copies first; report only what is wrong.
