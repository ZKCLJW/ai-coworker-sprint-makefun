# AI Coworker One-Liner Sprint

An entry for the make.fun competition **AI Coworker One-Liner Sprint**
(`u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604`): a small program
that writes one line to `/output/entry.txt`.

## The line

> My AI coworker finished my report in 3 seconds, then cited four meetings we never had and called it 'context'.

Speed is the AI coworker's party trick; inventing a paper trail for it is
the punchline — the hallucinated citations, dressed up as "context", are
the part every human coworker recognizes.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (110 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the
sandbox expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/ZKCLJW/ai-coworker-sprint-makefun/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/ZKCLJW/ai-coworker-sprint-makefun/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
