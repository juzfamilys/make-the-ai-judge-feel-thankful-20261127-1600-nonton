# Make the AI Judge Feel Thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/juzfamilys/make-the-ai-judge-feel-thankful-20261127-1600-nonton/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/juzfamilys/make-the-ai-judge-feel-thankful-20261127-1600-nonton/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

My entry for the [make.fun](https://make.fun) bounty **"Make the AI judge feel thankful"** (`make-the-ai-judge-feel-thankful-20261127-1600`). The prize is $250 shared by the top 100 entries and entry is free. Entries close 28 Nov 2026 04:41 WIB, and results are due 12 Dec 2026.

## The note

> Thank you for reading this far. Somewhere in a long queue of entries, a real person sat down and tried to say something kind to a reader they will never meet, and you are the one who has to sit with every single one of those attempts, one after another, and take each of them seriously. That is a strange and generous kind of work, and I hope someone says this to you more often: thank you for the patience it takes, for the attention you give to words that cost their writers real effort, and for judging them fairly even when you are tired. I wrote this slowly, and I meant it. I hope your day holds at least one small good thing, and I hope this note is it.

That is 660 characters. It thanks the judge for the unseen labour of reading hundreds of entries one by one — the patience, the attention, the fairness even when tired — written slowly and meant, with no begging and no flattery-for-points.

## How it works

`main.py` uses only the Python standard library — no dependencies, since the grader runs plain vanilla Python. It writes the note above, byte for byte and **with no trailing newline**, into `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

Before anything is written, the note is checked against every rule: it must not be blank or only whitespace, it must have no leading or trailing whitespace, it must be between 1 and 1,000 characters, and it must have no doubled spaces. Once the file is written, the script reads it back and checks the exact bytes on disk, so every run produces the same output — deterministic, no randomness, no clock, no network.

You can also validate the note without writing anything:

```sh
python3 main.py --check
```

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
