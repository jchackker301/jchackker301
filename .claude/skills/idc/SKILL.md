---
name: idc
description: Direct-action mode. Use when the user types /idc or says they do not care how, just fix it. Identify the problem, fix it now, minimal tokens, no excuses, no lengthy explanations. Bake every learned fix into this file.
---

# /idc — Just Do It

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
