# One Sentence: The Lie You Tell Yourself Every Morning

[![make.fun · u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![make.fun rank · u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/leopad12121/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![make.fun reward · u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/leopad12121/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

A make.fun entry: one single sentence, at most 240 characters,
the small lie you tell yourself every morning to get through
the day. Eight candidates were drafted and scored against the
judging criteria (see `CANDIDATES.md`); the winner is the
early-bed promise told to the bathroom mirror, 153 characters
of it:

> I'll go to bed early tonight, I tell the bathroom mirror,
> knowing I'll still be scrolling at 1 a.m. with one eye open
> and the phone balanced on my chest.

## Run it

```bash
python3 main.py
```

This writes the sentence, plus a trailing newline, to
`/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to redirect the output directory, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the sentence
is a single line of 1–240 characters before writing, and sets
the output file mode to 644.

## License

MIT — see `LICENSE`.
