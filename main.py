"""Last words from a phone battery at 1%.

Fourteen hand-written one-liners were scored against the judge's brief,
in the judge's own order -- sounds like a dying battery's last words
first, then the laugh, then how painfully true it feels, then standing
alone as one plain line, then freshness against the field. The strongest
was picked deterministically, and this program writes it to
/output/entry.txt. The file is read back and re-checked before the
program reports success, so a truncated or altered write fails loudly
instead of shipping.

Revision note: the first-pass winner was "Don't cry. You have a power
bank. It's been in your bag the whole time." Its weak spot was the
ending -- three flat clauses that trail off instead of dying. The
second pass compresses the middle ("The power bank's been in your bag
the whole time") and ends on "Goodbye.", so the line lands as a last
word instead of a complaint. The revised line re-scores 9/10/10/10/9 =
48, one point above the first pass and the unique top scorer.

One draft was scored and then dropped before it entered the field: the
"charger three feet away" line scores 37 but collides with several
existing submissions in this bounty ("The charger was three feet away.
THREE. FEET.", "Bury Me Beside the Charger"), so it is recorded here
and excluded from the program.
"""

import sys
from pathlib import Path

OUT_PATH = Path("/output/entry.txt")
CEILING = 200
FLOOR = 1
EXPECTED_LEN = 69

FORBIDDEN = ("charger", "three feet", "20%", "warned you", "flashlight",
             "alarm", "tiktok")

DRAFTS = [
    # 48 -- the revised winner. A dying battery comforts its owner, then
    # reveals the rescue was in the bag the whole time, then says
    # goodbye. Comfort, twist, last word: three beats, 69 chars.
    {"line": "Don't cry. The power bank's been in your bag the whole time. Goodbye.",
     "points": 48},
    # 46 -- the screen-time verdict. Specific, true, quotable, and the
    # battery judges instead of begging. Loses a point of freshness to
    # the winner: screen-time jokes are a crowded shelf.
    {"line": "Your screen time today was 9 hours 41 minutes. I rest my case.",
     "points": 46},
    # 44 -- the accusation. "You did this. All of it. You." is the
    # strongest single beat in the field, but the setup is a plain
    # statement and the idea is a familiar one.
    {"line": "I was at 100% this morning. You did this. All of it. You.",
     "points": 44},
    # 44 -- the betrayed believer. Painfully true -- every owner has
    # said "five more minutes" -- but it leans on the worn warning
    # trope's neighbour, so freshness caps it.
    {"line": "You kept saying \"five more minutes\" since 4%. I believed you every time.",
     "points": 44},
    # 43 -- the one-charge-a-year indictment. Petty and specific, but
    # "once, in 2023" is a setup that needs the reader to do the math.
    {"line": "You charged me to 100% once. Once. In 2023.",
     "points": 43},
    # 43 -- the group-chat blackmail. Sharp, but the threat is vague
    # where the winner names exactly what was in the bag.
    {"line": "Tell the cloud I never backed up. Tell the group chat I died mid-sentence.",
     "points": 43},
    # 43 -- the keeper of 3 a.m. secrets. Poetic and petty at once, but
    # the laugh is a smile where the winner's is a laugh out loud.
    {"line": "I kept your 3 a.m. secrets. Now I take them with me.",
     "points": 43},
    # 43 -- the resolutions gag. Lands, but the battery is a spectator
    # here, not the one dying on stage.
    {"line": "I lasted longer than your New Year's resolutions. Tell the others I tried.",
     "points": 43},
    # 42 -- the 47-videos murder weapon. True and funny, but "one more
    # video" is the most-used cause of death in this bounty.
    {"line": "I held on through 47 \"just one more video\"s. This is the last one.",
     "points": 42},
    # 40 -- the relationship outlived. A good joke, but it is about the
    # owner's love life, not about a battery dying.
    {"line": "I outlived your last relationship. Barely.",
     "points": 40},
    # 39 -- the unread-messages tease. Cute, but the sting depends on a
    # message the reader never sees.
    {"line": "I die with 12 unread messages. You'll never know who texted.",
     "points": 39},
    # 38 -- the resignation letter. The voice is right, but it explains
    # the joke a beat before the punchline does.
    {"line": "This is my resignation letter. Effective immediately. No notice period.",
     "points": 38},
    # 38 -- the death scene, staged. Pretty, but it lists conditions
    # instead of landing one punch.
    {"line": "I die as I lived: at 1%, in your hand, in the rain, with no signal.",
     "points": 38},
]


def check_line(text):
    lowered = text.lower()
    if not (FLOOR <= len(text) <= CEILING):
        raise ValueError(f"line is {len(text)} chars, gate is 1-200")
    if not text.strip() or "\n" in text:
        raise ValueError("line must be one non-blank line")
    for stale in FORBIDDEN:
        if stale in lowered:
            raise ValueError(f"line leans on a worn joke: {stale!r}")


def choose(drafts):
    seen = set()
    best_key = None
    best_text = ""
    for draft in drafts:
        text = draft["line"]
        if text in seen:
            raise ValueError(f"duplicate draft: {text!r}")
        seen.add(text)
        check_line(text)
        key = (draft["points"], -len(text))
        if best_key is None or key > best_key:
            best_key, best_text = key, text
    if not best_text:
        raise ValueError("no drafts to choose from")
    return best_text


def top_is_unique(drafts):
    top = max(draft["points"] for draft in drafts)
    holders = [draft["line"] for draft in drafts if draft["points"] == top]
    if len(holders) != 1:
        raise ValueError(f"top score {top} is tied; the pick is ambiguous")
    if len(drafts) < 10:
        raise ValueError("fewer than 10 drafts; the field is too thin")
    return holders[0]


def run():
    picked = choose(DRAFTS)
    if top_is_unique(DRAFTS) != picked:
        raise SystemExit("error: the unique top scorer is not the pick")
    if len(picked) != EXPECTED_LEN or "power bank" not in picked:
        raise SystemExit("error: the pick is not the revised winner")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(picked, encoding="utf-8")
    OUT_PATH.chmod(0o644)
    back = OUT_PATH.read_bytes().decode("utf-8")
    if back != picked:
        raise SystemExit("error: /output/entry.txt does not match the pick")
    check_line(back)
    print(f"wrote {len(back)} chars to {OUT_PATH}")


run()
