# Name the Final Boss — make.fun entry

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Bradestudio/Bradestudio-u-shino-name-the-final-boss-bba81f6d/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/Bradestudio/Bradestudio-u-shino-name-the-final-boss-bba81f6d/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

## The entry (15 characters, three words)

> The Last Hunger

## Why it works

The boss is not a king, a dragon, or a shadow — it is hunger itself, the last one. "Last" ties the name to the final encounter, and "Hunger" makes the threat visceral and personal: the thing you face at the end is the appetite that devours everything, including the world you fought to save. Spoken aloud it lands in three hard beats — The / Last / Hunger — easy to remember days later, and it hints at scale and menace without explaining itself. No familiar fantasy parts (no king, queen, dragon, dark, void, doom, teeth, or choir), and it is not a blend of names already in the field.

Candidates considered and rejected: "Grave of Dawns" (fresh pairing, but "grave" is a well-worn fantasy word and "dawns" sounds slightly awkward spoken aloud) and "The Throat of Night" (vivid, but "night" leans on the same dark-and-shadow palette half the field already uses).

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the name to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the name before writing: 1–60 characters, one to three words, a single line, non-blank, no leading/trailing whitespace.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[Name the Final Boss](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d) — $2, top 7 paid ($0.70 / $0.40 / $0.30 / $0.20 / $0.10).
