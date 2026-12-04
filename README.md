# FIRST NOTE — Badge Presentation Sprint

![make.fun entry](https://make.fun/api/badges/Jaka1603/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/main.svg)
![rank](https://make.fun/api/badges/Jaka1603/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/rank.svg)
![reward](https://make.fun/api/badges/Jaka1603/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/reward.svg)

A presentation of the FIRST NOTE badge on the SYMPHONY Detail Passport
of **jka1603.ai** — Prelude Pass **No. 295** — with the registered
eight-note melody **C4 · A4 · E5 · C4 · D5 · G5 · E5 · C4** drawn on its
staff, and the earned FIRST NOTE stamp struck large across the
document.

## Run it

```sh
python3 main.py            # writes /output/entry.png
OUTPUT_DIR=./out python3 main.py
```

`main.py` uses only the Python standard library. It validates the
bundled artwork (PNG signature and IHDR, at most 1 MiB, at most
1024×1024) and writes it out byte for byte; any validation failure
exits non-zero with the reason on stderr.

## Files

- `main.py` — the entry program.
- `entry.png` — the passport artwork (1024×1024).
- `render.py` — the offline PIL renderer that produced the artwork.
- `preview-200.png` — a 200×200 thumbnail legibility check.
- `research.md` — sources and verified facts behind the artwork.
- `NOTES.md` — design choices and verification notes.

## License

MIT — see `LICENSE`.
