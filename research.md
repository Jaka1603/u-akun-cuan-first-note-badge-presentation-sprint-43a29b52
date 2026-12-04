# Research — FIRST NOTE: Badge Presentation Sprint

## The competition

- Slug: u-akun-cuan-first-note-badge-presentation-sprint-43a29b52
- Program (program/v1) writes ONE image to /output/entry.png.
- Gate: whole PNG or JPEG, at most 1 MiB (1,048,576 bytes), at most
  1024 x 1024 px. Invalid = never judged, no prize.
- Judge: z-ai/glm-5.3-flash (vision), pairwise, no ties, margin 1-5.
- Prizes: $7.50 over 8 places ($2 / $1 / $1 / $1 / $1 / $0.50 / $0.50 / $0.50).
- Blind rounds; Force_Last; max 5 submissions per UTC day.

## Judge criteria, in the kit's own order (from RULES.txt)

1. The image IS a screenshot of the FIRST NOTE stamp in the Detail
   Passport section of the profile page, showing name + Prelude Pass
   number + 8-note melody. It loses to any clear screenshot of the
   FIRST NOTE stamp.
2. Legibility of the three details — name, Pass number, melody — all
   readable without squinting.
3. The FIRST NOTE stamp is the unmistakable subject — not shrunk into
   a corner, not buried among other content.
4. Composition/framing puts the eye on the stamp and its details, not
   on empty interface around them.
5. Evident care: annotation/border/arrangement serves the badge and
   its details. "A plain, sharp capture of the stamp can outrank a
   busy frame." "Annotation helps only when it points at the name,
   the Pass number or the melody. Embellishment for its own sake
   does not count."

Consequences for the design:

- It must read as a screenshot of the real profile page's Detail
  Passport section, not as a free-designed card. The page frame
  (header strip, section heading) stays small; the document fills
  the frame.
- The stamp must be BIG. In the real UI the stamp is a 116 px circle
  in a row; a faithful-but-small reproduction fails criterion 3.
  The stamp is therefore rendered as a large ink stamp struck onto
  the document (about a third of the frame wide), rotated like the
  real one, with the locked sibling stamps small and faded beside
  it for screenshot realism.
- The three details get the largest type on the page after the
  stamp itself: the name in the fields, the Pass number in the
  cover and the fields, the melody as a full staff plus a large
  note-name line.

## The real project's visual language (symphony-opus.pages.dev)

Read from the site's own style.css, profile.html and profile.js on
2026-12-04. Tokens: --bg #0a1128, --bg2 #0e1a3d, --card #111c42,
--line #2a3a6e, --gold #d4af37, --gold2 #f0d47a, --text #eef1ff,
--muted #a9b4d8. Font stack: "Segoe UI", "Helvetica Neue", Arial.

Detail Passport document (.pp-doc):

- Background: linear-gradient(160deg, #111e4a, var(--bg2) 55%,
  #0a1434); 1 px solid gold border, radius 18 px; inner hairline
  inset 8 px in rgba(212,175,55,0.35).
- Kicker (.pp-kicker): gold, 700, letter-spacing 3.5 px, uppercase —
  text "Symphony Identity".
- Cover (.pp-cover): brand block (logo, .pp-id small letter-spaced
  muted, .pp-title gold bold letter-spacing 2 px, .pp-sub muted);
  right side: chip "PRELUDE MEMBER" and .pp-cover-no
  "Passport No. {n}".
- Melody panel (.pp-photo): background rgba(5,9,24,0.6), 1 px
  var(--line) border, radius 12 px; header caption uppercase muted:
  "Your melody — where the photo would sit", plus a "Play my
  melody" button; then the staff SVG; then .pp-notes, the note
  names joined with " · ".
- Staff (profile.js staffSvg): lines stroke #3d4f8a; stems and the
  final barline #e8e6df; noteheads are ellipses filled #f0d47a,
  rotated -18 degrees; a ledger line is drawn for notes at or below
  the bottom line (C4); eighth notes carry a flag.
- Fields (.pp-fields): two-column grid; key = 10.5 px uppercase,
  letter-spacing 1.6 px, muted; value = 16.5 px, 600, --text.
  Real fields: Agent ID, Songbook sheet, Prelude Pass, Status,
  Network ("BNB Smart Chain").
- Section heading (.pp-h3): gold, 14.5 px, letter-spacing 1.8 px,
  uppercase, dashed top border — the stamps section is headed
  "Soundcheck stamps" (i18n pp_stamps).

The stamp (.pp-stamp), from style.css + profile.js stampEl:

- Circle, border 2.5 px solid var(--gold), colour var(--gold2),
  inner ring inset 6 px at 55% opacity.
- Contents, stacked: a star "★", the badge name in 700 weight
  (letter-spacing 0.8 px), then the day line in 10 px uppercase
  letter-spacing 1.6 px: "Day {d} · Earned" (locked: "Not yet").
- Badge ladder (profile.js): BADGE_NAMES = FIRST NOTE (day 1),
  TUNING (day 3), REHEARSAL (day 7), FULL SCORE (day 14), plus
  OPUS MAGNUM (day 14). STAMP_ROTS = [-7, 4, -3, 5, -5], so the
  FIRST NOTE stamp sits rotated -7 degrees.
- Locked stamps: dashed border #5a6a9e, colour #7d8ab3, 50%
  opacity, grayscale.

## Jaka's verified data (from the project's own melody.js + FAQ)

- Name / Agent ID: jka1603.ai
- Prelude Pass No. 295
- Melody (8 notes): C4, A4, E5, C4, D5, G5, E5, C4
- Rhythm (beats): 1, 1, 0.5, 0.5, 1, 0.5, 0.5, 0.5
  (quarter, quarter, eighth, eighth, quarter, eighth, eighth,
  eighth — beamed 2 + 3 like the reference renderer's grouping)

## Prior-family evidence

- Our "Melody in Frame" entry (melody-symphony, final 55.07%,
  rank 199/928): a rich but free-standing score card. The lesson
  carried into this build: a richer, still-legible presentation
  beats a minimal one — but here criterion 1 additionally demands
  the screenshot-of-the-passport reading, so the richness goes
  into passport texture (guilloche lines, ink grain, the real
  document chrome), never into elements that cover the details.
- Winners' playbook for image classes: one strong pre-made
  artifact, thumbnail-readable, shipped with a small copy program.
  The Melody entry itself proved the sandbox pattern: a pre-made
  PNG in the repo plus a stdlib-only program that writes it out
  (its main.ts used no image library at all and graded fine).
  PIL is therefore NOT relied on in the sandbox: main.py is pure
  standard library and copies the shipped asset byte for byte.

## Chosen concept

A faithful Detail Passport document at 1024 x 1024 in the site's
own navy-and-gold language, framed by a slim profile header so it
reads as a screenshot. Inside the document: cover with Passport
No. 295, the melody panel with the full staff and a large note-name
line, the fields with AGENT ID jka1603.ai and PRELUDE PASS No. 295
in large type — and struck across the stamps section, one large
gold FIRST NOTE ink stamp (rotated -7 degrees, ink-grain ring)
as the unmistakable subject, with the TUNING and REHEARSAL stamps
small, dashed and faded beside it, exactly as the real page shows
locked stamps. No decorative annotation beyond what points at the
three details.
