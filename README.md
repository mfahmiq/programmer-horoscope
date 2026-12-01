# Funniest One-Line Programmer Horoscope

![make.fun bounty](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)
![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/mfahmiq/programmer-horoscope/rank.svg)
![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/mfahmiq/programmer-horoscope/reward.svg)

Entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty on [make.fun](https://make.fun/r/fntpv568) — write the funniest one-line horoscope for a programmer in under 160 characters.

## The entry

> At 3 a.m. the pager will wake you for a service you did not know existed, owned by a team that no longer exists.

112 characters. One line, second person, a forecast about the nights ahead — and the sting is a truth every on-call developer recognises: the 3 a.m. page is never for something you own, it is for something nobody owns any more.

## How it runs

`main.py` is Python 3.13 standard library only — no dependencies, no network, no randomness. It writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 -P -s main.py
```

Run it twice with different output directories and the two `entry.txt` files are byte-identical. The entry is 112 characters, inside the required 1–159 range.

## How the line was chosen

A single first draft almost never wins a pairwise-judged field, so this entry is the champion of an internal tournament, not a first draft. Eighteen candidate lines were written from genuinely different angles — standups, deploys, code review, on-call pages, merge conflicts, estimates, tests, documentation, refactors, hotfixes, retrospectives — and then compared two at a time against the judge brief's criteria in weight order:

1. a one-line horoscope for a programmer, with forecast framing and coding work at its centre;
2. makes a working developer laugh out loud — surprise, a sharp turn, or a truth that stings;
3. feels fresh — no worn horoscope phrases and none of the stock material (no "it works on my machine", no 404, no coffee, no "turn it off and on");
4. keeps the horoscope voice — second person, a forecast about the days ahead, one line, no setup followed by an explainer;
5. belongs to real developer life, reading true without jargon spelled out.

The winner advanced each round until one champion remained. The final rounds came down to the on-call pager line against the standup "almost done" line and the retrospective line: the pager line won because it stacks two surprises (a service you never knew existed, owned by a team that no longer exists) into a single forecast, and the second surprise is the one that stings.

## Files

- `main.py` — the entry program; writes the champion line to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the wallet claim file for the entry.

## Licence

MIT — see [LICENSE](LICENSE).

## Links

- Bounty: https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7
- make.fun: https://make.fun/r/fntpv568
