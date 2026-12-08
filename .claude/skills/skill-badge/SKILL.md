---
name: skill-badge
description: Make a black PNG badge showing a skill name and its link, with clear typographic hierarchy. Use when the user asks for a badge, box, card, or PNG for a skill with its name and link. Supports 1:1 (square) and wide layouts.
---

# skill-badge

## Command
Run from the repo root (PIL is installed; fonts are DejaVu):

```bash
python3 .claude/skills/skill-badge/scripts/skill_badge.py "<skill-name>" "<link>" "<out.png>" 1:1 "<how to use, one or two sentences>"
```

- Always pass a usage line (5th arg): how to invoke the skill and what it does, so people know how to use it from the badge alone. Max ~2 lines.
- Use `1:1` when the user says 1:1 or square. Omit it, or pass `wide`, for a banner.
- `<out.png>` goes in the session scratchpad, as an absolute path. Do not write it into the repo unless asked.
- Link: use the GitHub tree URL of the skill folder, e.g. `https://github.com/jchackker301/jchackker301/tree/<branch>/.claude/skills/<name>`.

## Verify
Read the PNG once to check it. The link must not be cut off, and the name must be the largest text.

## Deliver
Send with SendUserFile (`display: render`, `status: normal`). Reply in one line.

## Layout rules (keep these)
- Hierarchy: small grey label "SKILL" → large bold name → short white rule → readable grey-blue link → white usage text.
- Link wraps on `/`. Never shrink the link below readable size to make it fit.
- Name shrinks only if it overflows the width.
- 1:1 block sits near vertical center.

## Learned fixes
- Link ran off the right edge at 30px → wrap on `/` instead of one line.
- Text too small, no hierarchy → larger name (230px square), label + rule + link, grey label.
- Square looked top-heavy with empty bottom → start block at y≈290.
- Badge had no instructions, people could not tell how to use it → added usage line (5th arg) printed under the link.
- Script path was `<skill-dir>` placeholder → use the full repo-relative path above.
