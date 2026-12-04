# Notes — FIRST NOTE badge presentation

## What was built

- `main.py` — the submitted program (Python stdlib only). It validates
  the bundled `entry.png` (PNG signature, IHDR, ≤ 1 MiB, ≤ 1024×1024)
  and writes it, byte for byte, to `$OUTPUT_DIR/entry.png`
  (default `/output/entry.png`). Non-zero exit with a clear message on
  any validation failure.
- `render.py` — the offline PIL renderer that produced `entry.png`
  (1024×1024) and `preview-200.png` (a 200×200 thumbnail check). Not
  used by the harness; kept so the artwork is reproducible.
- `entry.png` — the Detail Passport of jka1603.ai, Prelude Pass
  No. 295, with the FIRST NOTE stamp struck on it.

## Design choices

- The full frame is the passport document itself — nav bar, identity
  header, melody panel, data grid, soundcheck stamp row — because the
  judge's top criterion is the stamp *on the Detail Passport*, and a
  cropped stamp alone would fail the "document" reading.
- The FIRST NOTE stamp is a double-ringed gold circle of ±290 px,
  rotated −6°, centred low-right so it overlaps the card's lower area
  like a real ink stamp. It is the largest single element in the frame.
- The melody is drawn as a real staff: five lines, eight gold note
  heads at their true relative pitches (C4 below the staff with a
  ledger line, G5 highest), stems and flags, and the note names
  captioned underneath in gold.
- The two unearned stamps (TUNING — day 3, REHEARSAL — day 7) are
  drawn small, faded and dashed: context that proves the earned stamp
  is the subject, and an honest record that they are not yet earned.
- Nothing is annotated or decorated beyond what the document itself
  carries; the brief warns that a plain, sharp capture can outrank a
  busy frame.

## Nearest-death statement

Kematian terdekat: Melody in Frame (55,07%, rank 199/928, screened-in) — kandidat ini beda karena: seluruh frame adalah dokumen Detail Passport asli (bukan kartu melodi), stempel FIRST NOTE ±290 px adalah subjek dominan, dan ketiga detail penentu (nama jka1603.ai, Pass No. 295, melodi 8 nada) terbaca jelas sampai ukuran thumbnail 200 px.

## Verification done locally

- `render.py` run produces `entry.png` at exactly 1024×1024, 157,550 bytes.
- `main.py` run twice with two different `OUTPUT_DIR` values: both
  outputs byte-identical to the repo `entry.png` (sha256 compared).
- `preview-200.png` inspected: at thumbnail size the stamp, the name
  jka1603.ai, "No. 295" and the melody caption all stay legible.
