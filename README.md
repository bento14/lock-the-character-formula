# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/bento14/lock-the-character-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/bento14/lock-the-character-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3-yellow.svg)](https://www.python.org)

Writes one reusable AI video formula (997 chars, v3) that keeps an original
animated character recognizable in every shot, with one steady voice,
clean sound and a polished finish: turnaround/expression/pose reference
sheet + verbatim identity anchor with palette hex codes, shot prompt
template with expanded negative prompt, continuity rules (seed/ref/LoRA,
wardrobe/props/background, shot length, transitions), voice-first sound
and lip-sync defaults with audio levels, QC reject gate, finish/export
settings, and a troubleshooting fix table with numeric thresholds.

Run: `python3 main.py` writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR`
(default `/output`).

Verify: `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && wc -c /tmp/out/entry.txt`
prints 997, inside the 1-1000 character gate. The formula is ordered the
way a first-timer uses it: reference sheet and verbatim anchor first, then
the per-shot swap template, continuity, sound, finish, and a FIX table with
numeric thresholds (drift, swap, flicker, lips, colour). Candidate
angles, editing passes, and the sliced head-to-head gate against v1/v2 are
recorded in `CANDIDATES.md`.
