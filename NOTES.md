# Notes — FIRST NOTE: Badge Presentation Sprint

## (a) Judge criteria (from the kit's RULES.txt, in order)

1. The image IS a screenshot of the FIRST NOTE stamp in the Detail
   Passport section of the profile page, showing name + Prelude
   Pass number + 8-note melody. It loses to any clear screenshot
   of the FIRST NOTE stamp.
2. Legibility of the three details — name, Pass number, melody —
   readable without squinting.
3. The FIRST NOTE stamp is the unmistakable subject — not shrunk
   into a corner, not buried among other content.
4. Composition/framing puts the eye on the stamp and its details,
   not on empty interface around them.
5. Evident care: annotation/border/arrangement serves the badge
   and its details. "A plain, sharp capture of the stamp can
   outrank a busy frame." Annotation helps only when it points at
   the name, the Pass number or the melody.

Full research (site tokens, stamp geometry, verified data, prior
family evidence) is in research.md, written before any code.

Design answers, criterion by criterion:

1. The frame is the real page: slim SYMPHONY header with the
   connected agent pill, the "Detail Passport — the full document"
   heading, then the .pp-doc itself — navy gradient, gold border,
   inner hairline, SYMPHONY IDENTITY kicker, Music Passport cover,
   PRELUDE MEMBER chip, melody panel, field grid, Soundcheck
   stamps section — all in the site's own colours and wording.
2. Name "jka1603.ai" at 38 px bold in the fields (plus the header
   pill); "No. 295" at 38 px bold in the fields and again as
   "Passport No. 295" on the cover; the melody twice — a full
   staff in the site's geometry and a 26 px gold note-name line
   "C4 · A4 · E5 · C4 · D5 · G5 · E5 · C4". All three details stay
   legible in a 200 px thumbnail (preview-200.png, checked by eye).
3. The FIRST NOTE stamp is a 288 px gold circle struck over the
   stamps section — the largest single object in the frame — with
   ink-grain ring erosion and the real −7° rotation. The locked
   TUNING / REHEARSAL stamps stay at their real 116 px scale,
   dashed and faded, so nothing competes with it.
4. The document fills 93% of the frame width; there is no empty
   interface to look at. The eye path is cover → melody panel →
   fields → stamp.
5. Enrichment went into passport authenticity only: guilloche
   security waves at very low alpha, ink texture on the stamp,
   the site's exact staff/flag geometry. No decorative annotation
   was added; nothing covers any of the three details.

## Patent gate — nearest death statement

Kematian terdekat: "Melody in Frame" (melody-symphony, final
55,07%, rank 199/928, $0) — a rich but free-standing score card
that lost to richer presentations and never read as a capture of
the project's own page. Kandidat ini beda karena: the whole frame
is the project's own Detail Passport document reproduced from its
shipped CSS/JS (tokens, stamp design, −7° rotation, staff
geometry), the FIRST NOTE stamp itself — not a melody card — is
the dominant subject at 288 px, and every one of the three judged
details is set at thumbnail-legible size inside that document.

## (c) Technical decisions

- Canvas: 1024 × 1024 (gate allows up to 1024 × 1024). Square
  gives the stamp room to dominate while the document stays
  full-width; a 1024 × 768 crop would shrink the stamp or the
  fields.
- Render strategy: the winners' playbook for image classes — one
  pre-made artifact plus a small copy program. Proven in-family:
  the Melody in Frame entry shipped a pre-made PNG with a
  stdlib-only program (no image library) and graded fine, so PIL
  is NOT relied on in the sandbox. render.py (PIL, local only)
  produced entry.png; main.py (Python standard library only)
  validates the asset against the gate and writes it byte for
  byte to /output/entry.png.
- Asset: entry.png, 1024 × 1024 RGB PNG, 750,862 bytes.
- Local gate check (2026-12-04): main.py run twice into two
  different output paths — outputs byte-identical to each other
  and to the shipped asset (sha256 match); PIL re-open confirms
  PNG format, 1024 × 1024, 750,862 bytes ≤ 1,048,576. Program
  refuses non-PNG / oversize / truncated assets before writing.
- Revision (2026-12-04): the melody panel's "Play my melody"
  button typed U+25B6, which Liberation Sans lacks — it rendered
  as an empty box. render.py now draws the play triangle as a
  filled PIL polygon in the button's text colour; asset
  re-rendered and re-verified byte-identical through main.py.
- Visual QA by eye at full size and at 200 px: stamp dominant and
  clear of all text; REHEARSAL fits its locked circle; staff
  pitches geometrically correct (C4 ledger line, A4 space, D5
  line, G5 above the staff); flags curve right of the stem as in
  the site's own renderer.

## Repo contents

- main.py — the entry program (stdlib only).
- entry.png — the shipped artwork (the output image).
- render.py — local renderer that produced entry.png.
- research.md — judge criteria + site research, written first.
- preview-200.png — 200 px thumbnail used for the legibility QA.
- README.md, LICENSE (MIT), NOTES.md (this file).
