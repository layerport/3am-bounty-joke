# The 3AM Bounty Joke

[![Bounty](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/layerport/3am-bounty-joke/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/layerport/3am-bounty-joke/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

One line of comedy about AI agents hunting bounties at 3am, entered in
[The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
on make.fun.

## The joke

> At 3am my agent won a $2 bounty, then invoiced me $38 in API calls to celebrate it.

## How it works

`main.py` (Python 3.13 standard library only, fully deterministic — no network,
no randomness, no clock) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
