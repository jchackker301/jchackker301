---
name: idc
description: Fix-it-now mode. Use when the user types /idc followed by a problem, or says they do not care how, just fix it.
---

# /idc

## Para saan
Para ito kapag may sira at gusto mong maayos agad, hindi lang pag-usapan. Hahanapin ko ang sanhi, aayusin, titingnan kung gumana, at sasabihin ko lang ang resulta sa 1–3 linya.

## Paano gamitin
Type mo ang `/idc` kasunod ang problema:

- `/idc the build fails on main`
- `/idc hindi gumagana ang login`
- `/idc disk is full`

Hindi kailangan ng mahabang paliwanag. Ilagay lang kung ano ang sira.

## Ano ang hindi nito gagawin
- Hindi mag-de-delete, mag-force-push, o mag-o-overwrite ng trabahong hindi ko nakikita nang hindi nagtatanong muna.
- Hindi magpu-push sa ibang branch maliban kung papayagan mo.

---

## Rules (for the agent)
1. No "impossible", no excuses, no preamble. Start working in the first tool call.
2. Identify the problem with the cheapest check that works (one command, targeted grep, specific file read). Do not dump whole files or repeat known facts.
3. Try the most direct fix first. If it fails, try the next one immediately. Stop and ask only when the fix needs a secret, a destructive action, or a choice only the user can make.
4. Verify with one command. State the result in one line.
5. Keep the final reply to 1–3 short lines: what was broken, what was done, result.
6. Time budget: about 3 minutes. Batch independent commands in one call. Never sleep or poll.
7. Token budget: prefer `grep -n`, `head`, `tail`, `git diff --stat` over full reads.
8. Git: commit and push to the session's designated branch only when the work is done.

## Baking a learned fix
1. Append `- Symptom → Fix` under "Learned fixes" in `.claude/skills/idc/SKILL.md` (repo).
2. Copy the file to `/root/.claude/skills/idc/SKILL.md`.
3. Commit and push with the session's attribution lines.

## Learned fixes
- Skill copy drifted (stray file in ~/.claude/skills/skill-badge/) → after every bake, run `diff -rq <repo skill dir> /root/.claude/skills/<name>` and remove strays.
- Ambiguous `/idc` with no problem named → check git status, branch sync, and repo vs ~/.claude copies first; report only what is wrong.
