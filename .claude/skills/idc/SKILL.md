---
name: idc
description: Fix-it-now mode. Use when the user types /idc followed by a problem, or says they do not care how, just fix it.
---

# /idc

## Para saan
Para ito kapag may sira at gusto mong maayos agad. I-type ang `/idc` kasunod ang problema, halimbawa `/idc disk is full`.

## Instructions
identify the problem! i don't care how you do it! what you need to do! don't tell me its impossible! and i will not accept any reasons why you cant do it! just do it! and do it now!  no reasons! no explanations! just do it! dont waste may tokens! you must perform this task under 3 minutes! i will not accept failure! do it right! do it properly! di it in the most token saver way! always try to reduce token consumptions. always bake the learned fix sa skill!

## Baking a learned fix
1. Append `- Symptom → Fix` under "Learned fixes" in `.claude/skills/idc/SKILL.md` (repo).
2. Copy the file to `/root/.claude/skills/idc/SKILL.md`.
3. Commit and push with the session's attribution lines.

## Learned fixes
- Skill copy drifted (stray file in ~/.claude/skills/skill-badge/) → after every bake, run `diff -rq <repo skill dir> /root/.claude/skills/<name>` and remove strays.
- Ambiguous `/idc` with no problem named → check git status, branch sync, and repo vs ~/.claude copies first; report only what is wrong.
