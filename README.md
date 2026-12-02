# Last Words at One Percent

[![make.fun entry](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![leaderboard](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/4orky/last-words-at-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![prize](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/4orky/last-words-at-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

A phone battery at 1% gets one last line, and this entry is the battery
comforting its owner — then revealing the rescue was in the bag the
whole time, then saying goodbye.

The winning line, exactly as `main.py` writes it to `/output/entry.txt`, is "Don't cry. The power bank's been in your bag the whole time. Goodbye."

## How it works

`main.py` holds thirteen hand-written one-liners (a fourteenth, the
"charger three feet away" line, was scored at 37 and dropped before
entering the field: several existing submissions already use it), each
scored against the judge's brief in the judge's own order — sounds like
a dying battery's last words first, then the laugh, then how painfully
true it feels, then standing alone as one plain line, then freshness —
and picks the strongest deterministically (highest score wins, ties go
to the shorter line). The pick is checked against the 1–200 character
gate, written out, read back byte-for-byte, and checked again before
the program reports success. A second pass sharpened the winner: the
first draft trailed off in three flat clauses, and the revision
compresses the middle and ends on "Goodbye.", so the line dies instead
of complaining.

Run it from this directory with `python3 main.py`.

Entry for the [Last Words at One Percent bounty](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506).
