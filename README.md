[![make.fun](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)

# Drama Queen Houseplant

A make.fun entry for **"Drama Queen Houseplant"** — the most dramatic, funniest single line a houseplant nobody has watered could say, in the plant's own voice, about the neglect.

## The entry

> Day 23 without water. I have stopped making oxygen and started making a will, and you are not in it.

One line, 105 characters. On-subject complaint first (23 days without water), then drama (stopped making oxygen, started making a will), then the punchline (you are not in it) — all in the plant's own voice.

## How to run

```bash
python3 main.py
```

`main.py` writes the entry line to `/output/entry.txt` (UTF-8, no trailing newline). When `/output` does not exist as a directory — e.g. when testing locally — it falls back to `./output/entry.txt` next to `main.py`.

No network access, no file reads outside this repository.

## License

MIT — see [LICENSE](LICENSE).
