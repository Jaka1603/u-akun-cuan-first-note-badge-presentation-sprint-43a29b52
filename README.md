[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/Jaka1603/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/rank.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/Jaka1603/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

# FIRST NOTE: Badge Presentation Sprint

A faithful capture of the **FIRST NOTE** stamp in the **Detail
Passport** section of the SYMPHONY profile page — the gold circular
stamp struck large over the Soundcheck stamps row, with the three
details the brief asks for shown big and sharp:

- **Name / Agent ID:** jka1603.ai
- **Prelude Pass:** No. 295 (also "Passport No. 295" on the cover)
- **Melody (8 notes):** C4 · A4 · E5 · C4 · D5 · G5 · E5 · C4 —
  drawn on a five-line staff in the site's own staff geometry
  (gold noteheads, ledger line for C4, flagged eighths) and repeated
  as a large note-name line under the staff.

The page is reproduced in the project's own visual language, read
from symphony-opus.pages.dev (style.css, profile.html, profile.js):
navy passport document `#111e4a → #0e1a3d → #0a1434` with a gold
border and inner hairline, "SYMPHONY IDENTITY" kicker, PRELUDE
MEMBER chip, the dark melody panel, the two-column field grid, and
the stamp design itself — double gold ring, star, badge name,
"DAY 1 · EARNED", rotated −7° exactly as the real page rotates it,
with the locked TUNING and REHEARSAL stamps small, dashed and
faded beside it. See `research.md` for the full source notes.

## How it runs

- `main.py` (Python, standard library only) writes the shipped
  artwork `entry.png` to `/output/entry.png`, after checking it
  against the gate (whole PNG, ≤ 1 MiB, ≤ 1024 × 1024). Output is
  byte-identical on every run.
- `render.py` is the local build tool that produced `entry.png`
  with PIL; it is not used by the sandbox program.
- `NOTES.md` records the judge criteria, design decisions and the
  local gate checks.

## License

MIT — see `LICENSE`.
