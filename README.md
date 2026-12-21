# Sleeping Through Alarm Excuse

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/lebahclipper/sleeping-through-alarm-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/lebahclipper/sleeping-through-alarm-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A tiny Python program entered in the make.fun bounty
[Funniest Excuse for Sleeping Through Your Alarm](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c).
It writes one short line — an excuse you could mutter half asleep — to
`entry.txt` in the output directory.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`,
which is where the make.fun harness reads it. The line is validated
before writing: a single non-blank line of 1–140 characters.

## License

MIT — see [LICENSE](LICENSE).
