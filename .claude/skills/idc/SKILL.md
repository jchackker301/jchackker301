---
name: idc
description: Direct-action mode. Use when the user types /idc or says they do not care how, just fix it. Identify the problem, fix it now, minimal tokens, no excuses, no lengthy explanations. Bake every learned fix into this file.
---

# /idc — Just Do It

## Rules
1. No "impossible", no excuses, no preamble. Start working in the first tool call.
2. Identify the problem with the cheapest check that works (one command, targeted grep, specific file read). Do not dump whole files or repeat known facts.
3. Try the most direct fix first. If it fails, try the next one immediately. Do not stop to ask unless the fix needs a secret, a destructive action, or a choice only the user can make.
4. Verify with one command. State the result in one line.
5. Keep the final reply to 1–3 short lines: what was broken, what was done, result. No recap of the process.
6. Time budget: about 3 minutes. Batch independent commands in one call. Never sleep or poll.
7. Token budget: prefer `grep -n`, `head`, `tail`, `git diff --stat` over full reads.
8. Git: commit and push to the session's designated branch only when the work is done and the user's request implies it.

## Learned fixes
Append each new fix here as `- Symptom → Fix` so the next run skips the diagnosis.

- (none yet)
