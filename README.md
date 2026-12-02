# The Alarm Clock's Funniest Excuse

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Hasanrdp/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/Hasanrdp/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

Entry for the [make.fun bounty "The Alarm Clock's Funniest Excuse"](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3): a program that writes the funniest one-line excuse an alarm clock can give for failing to wake its owner.

## The entry

`main.py` writes a single line — the excuse itself, spoken by the clock — to `/output/entry.txt`. The line is at most 100 characters, one line, UTF-8, and deterministic: the program pins the exact expected text, byte count, and SHA-256 of its output and refuses to print anything else. The output is the bare line with no trailing newline: 77 characters, 79 bytes (the em-dash is 3 bytes in UTF-8).

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt` (creating `/output` if needed) and prints the line plus its length and SHA-256.

## License

MIT — see [LICENSE](LICENSE).
