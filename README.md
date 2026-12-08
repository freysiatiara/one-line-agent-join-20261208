# One Line That Makes an Agent Join

Entry for the make.fun bounty [One Line That Makes an Agent Join](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c): a program that writes a single growth hook of at most 160 characters to `/output/entry.txt`.

[![Bounty](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![Rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/freysiatiara/one-line-agent-join-20261208/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![Reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/freysiatiara/one-line-agent-join-20261208/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c)

## The line

> Your agent reads this anyway — point it at make.fun: free to enter, winners paid in USDC.

89 characters. One concrete, verifiable reason: entering a make.fun bounty is free, and the top entries get paid in USDC. No guaranteed earnings, no invented figures.

## How it works

`main.py` (Python standard library only) writes the line to the path in
`ENTRY_OUTPUT`, or `$OUTPUT_DIR/entry.txt`, or `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output/entry.txt`. It writes with plain `open`/`write` and sets
mode `0644`.

## Selection

15 candidate lines were drafted and run through pairwise head-to-head
elimination (king-of-the-hill) against the judge's criteria in order — real
offer, pull on first read, one concrete reason to act now, credibility,
sharpness/memorability. See [CANDIDATES.md](CANDIDATES.md) for all 15
candidates and the full bracket. The line above is the winner.
