# BUILD-REPORT — u-motasimfuad-rename-the-planet-094b0369 ("Rename the Planet")

- Competition: u-motasimfuad-rename-the-planet-094b0369 — "Rename the Planet" — $3.10, 10 paid places
- Entry deadline: 2026-11-26T16:05:00Z (23:05 WIB)
- Entrant: @susay21 (GitHub shusay12)
- Built: 2026-11-26, in this session, from scratch (no file copied from another entry)

## Chosen line

> Earth is now 'Group Project' — the only planet where billions of species do the work and one of them takes all the credit.

- Characters: **122** (gate: 1–200)
- Bytes: 124 (UTF-8; the em-dash is 3 bytes)
- Lines: 1, no trailing newline
- entry.txt sha256: `2e0584d8e1aef9171402ba57356be0e24ed6153bef749d064ee52b4b2a577ef1`

## The 5 candidates drafted

1. **Earth — "Group Project" (122 chars, CHOSEN):** "Earth is now 'Group Project' — the only planet where billions of species do the work and one of them takes all the credit."
2. **Jupiter — "Grumpy Grandpa" (123 chars):** "Jupiter is now 'Grumpy Grandpa' — it has nursed the same storm, bigger than Earth, for 300 years and still won't let it go."
3. **Venus — "Overtime" (125 chars):** "Venus is now 'Overtime' — its day lasts longer than its year, the only planet whose workday outlasts its trip around the Sun."
4. **Neptune — "Bad Hair Day" (122 chars):** "Neptune is now 'Bad Hair Day' — its winds top 2,100 km/h, the fastest in the solar system, and it never once owned a comb."
5. **Mercury — "Mood Swing" (122 chars):** "Mercury is now 'Mood Swing' — it swings from −180°C at night to 430°C by day and still finishes its whole year in 88 days."

## Why the chosen line wins, per the judge brief

1. **On subject, name + why in one line.** It names a solar-system planet (Earth) and gives the why in the same breath. No ambiguity.
2. **Funny on first read, idea-driven.** The laugh comes from the idea — a planet as a group project — not from a pun on the planet's real name. "Earth" is never punned on; the joke is the situation. Every other candidate leans partly on a label gag; this one is a miniature story.
3. **The why earns the name, and fits no other planet.** Only Earth has life, let alone billions of species doing the work while one (humans) takes the credit. Move the line to any other planet and it collapses — exactly what criterion 3 rewards.
4. **Fresh.** No planet-name pun, no "Ur-anus" / "Mars bar" / ring joke — the angles a comedy editor has read a thousand times. A group-project framing of a whole planet is an angle the judge is unlikely to have met.
5. **Tight, punchline last.** 122 characters, every word doing work, no throat-clearing. The punchline ("one of them takes all the credit") is the last clause, so the line ends on the laugh.

## Verification

- `main.py` enforces the gate before writing (1–200 chars, single line, not whitespace-only, no leading/trailing whitespace, exact expected char count 122).
- Ran `main.py` three times total (once before a revision, twice after); the two post-revision runs produced byte-identical `/output/entry.txt` (sha256 `2e0584d8…77ef1`).
- Final gate check immediately before reporting: 122 characters, 1 line, no trailing newline, valid UTF-8, not whitespace-only — PASS.
- `main.py` was revised once after its first run (added leading/trailing-whitespace check and an expected-char-count self-check), so the session shows 2+ write messages for it.

## Files

- `main.py` — entry program, writes `/output/entry.txt`
- `README.md` — 3 make.fun badges + ref=susay21 footer
- `LICENSE` — MIT (with SPDX-License-Identifier: MIT)
- `.gitignore`
- `BUILD-REPORT.md` — this file

## Status

Built and verified locally. NOT yet submitted: no record/bundle/check/submit run, no GitHub repo created, `~/.makefun/credentials` untouched. Parent handles repo creation, transcript bundle, check, and submit.
