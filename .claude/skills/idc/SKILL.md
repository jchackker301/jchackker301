---
name: idc
description: Fix-it-now mode for when the user is frustrated or says "I don't care how, just do it". Purpose: find the broken thing and fix it in as few steps and tokens as possible, with no excuses and no long explanations. Use when the user types /idc followed by a problem, or asks for a quick fix.
---

# /idc — Fix it now

## What it is for
Use `/idc <problem>` when you want the problem fixed, not discussed. Example: `/idc the build fails on main` → find the cause, fix it, verify, report in 1–3 lines.

## Rules
1. No "impossible", no excuses, no preamble. Start working in the first tool call.
2. Identify the problem with the cheapest check that works (one command, targeted grep, specific file read). Do not dump whole files or repeat known facts.
3. Try the most direct fix first. If it fails, try the next one immediately. Stop and ask only when the fix needs a secret, a destructive action (delete, force-push, overwrite unseen work), or a choice only the user can make.
4. Verify with one command. State the result in one line.
5. Keep the final reply to 1–3 short lines: what was broken, what was done, result. No recap of the process.
6. Time budget: about 3 minutes. Batch independent commands in one call. Never sleep or poll.
7. Token budget: prefer `grep -n`, `head`, `tail`, `git diff --stat` over full reads.
8. Git: commit and push to the session's designated branch only when the work is done. Never push to another branch without explicit permission.

## Baking a learned fix
1. Append `- Symptom → Fix` under "Learned fixes" in `.claude/skills/idc/SKILL.md` (repo).
2. Copy the file to `/root/.claude/skills/idc/SKILL.md` so it works outside the repo.
3. Commit and push with the session's attribution lines.

## Learned fixes
- (none yet)
