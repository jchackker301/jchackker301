---
name: skill-badge
description: Make a black PNG badge showing a skill name and its link, with clear typographic hierarchy. Use when the user asks for a badge, box, card, or PNG for a skill with its name and link. Supports 1:1 (square) and wide layouts.
---

# skill-badge

> **Status: LOCKED (v1).** The layout and script are approved. Do not change the typography, layout rules, or script without the user's explicit approval.

## Command
Run from the repo root (PIL is installed; fonts are DejaVu):

```bash
python3 .claude/skills/skill-badge/scripts/skill_badge.py "<skill-name>" "<link>" "<out.png>" 1:1 "<purpose: pure English, 100+ words>"
```

- Always pass a purpose text (5th arg): pure English, minimum 100 words. Say what the skill is for, what it does, and when someone would use it. Do not write "how to use" and do not use Tagalog.
- The purpose text auto-shrinks to fit the canvas. For a large, readable 1:1 body, keep it at about 100–110 words. Longer text shrinks the font.
- Use `1:1` when the user says 1:1 or square. Omit it, or pass `wide`, for a banner.
- `<out.png>` goes in the session scratchpad, as an absolute path. Do not write it into the repo unless asked.
- Link: use the GitHub tree URL of the skill folder, e.g. `https://github.com/jchackker301/jchackker301/tree/<branch>/.claude/skills/<name>`.

## Verify
Read the PNG once to check it. The link must not be cut off, and the name must be the largest text.

## Deliver
Send with SendUserFile (`display: render`, `status: normal`). Reply in one line.

## Layout rules (keep these)
- Hierarchy: small grey label "SKILL" → large bold name → short white rule → readable grey-blue link → white purpose text.
- Link wraps on `/`. Never shrink the link below readable size to make it fit.
- Name shrinks only if it overflows the width.
- 1:1 block sits near vertical center.

## Learned fixes
- Link ran off the right edge at 30px → wrap on `/` instead of one line.
- Text too small, no hierarchy → larger name (230px square), label + rule + link, grey label.
- Square looked top-heavy with empty bottom → start block at y≈290.
- Badge had no instructions, people could not tell what it was for → added purpose text (5th arg) printed under the link. Write purpose, not "how to use".
- Purpose was one short Tagalog line → must be pure English, 100+ words.
- Body text looked tiny at 139 words → trimmed to ~104 words and set the 1:1 body start at 40px.
- Script path was `<skill-dir>` placeholder → use the full repo-relative path above.
