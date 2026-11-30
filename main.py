#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun bounty
u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

Writes one excuse for skipping a meeting, one line, to
/output/entry.txt (fallback ./entry.txt when /output is unavailable).
Python standard library only, no network, no secrets, no input files.

Judged against the published judge brief (most important first):
1. Really is an excuse for skipping a meeting.
2. Biggest laugh from the line alone; surprising, well earned.
3. Sounds like something a person would really say, however absurd.
4. Fresh reason and wording, not heard a hundred times.
5. Lands in one line, no wasted words before the joke.
Absurd / deadpan / wildly specific is allowed; one small true detail helps.

Candidates (all plain ASCII, one line):
 1. "I have to skip this meeting: I turned it into an email, and the
    email just scheduled a follow-up meeting." (105 chars)
    -> CHOSEN. Explicit excuse ("I have to skip"), then the turn:
    the very act of escaping the meeting spawns a new one. Fresh,
    meeting-specific, deadpan, and painfully true: everyone has watched
    an email thread mutate back into a meeting. Punch lands on the
    last word.
 2. "Sorry, I am stuck in a meeting about why I keep missing meetings,
    and it is running over." (88 chars)
    -> REJECTED. Strong self-referential loop, but the joke is the
    premise itself and it resolves too early; less surprising than #1.
 3. "I can't make it: I am double-booked with another meeting I am
    also skipping, and I owe that one an apology first." (119 chars)
    -> REJECTED. Good deadpan escalation, but the punch is a logic
    gag about apologies, not about meetings; weaker laugh per word.
 4. "My cat walked across my keyboard and accepted a meeting, so now I
    have a scheduling conflict with myself." (111 chars)
    -> REJECTED. "Conflict with myself" is a nice turn, but the
    cat-on-keyboard setup is one of the most retold office jokes alive.
 5. "The invite says this could have been an email, so I am testing
    that theory by not attending." (94 chars)
    -> REJECTED. Relatable and tight, but it is a quip about the
    invite, not an excuse with a reason; the laugh is a smirk, not
    a surprise.
"""

import os

ENTRY = "I have to skip this meeting: I turned it into an email, and the email just scheduled a follow-up meeting."

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} outside 1-200 characters")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if not all(ord(ch) < 128 for ch in text):
        raise SystemExit("entry must be plain ASCII")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError:
        path = FALLBACK_PATH
        with open(FALLBACK_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
