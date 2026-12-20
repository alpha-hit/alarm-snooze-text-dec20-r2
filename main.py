#!/usr/bin/env python3
"""One-line text from an alarm clock after the fifth snooze (round 2 polish).

Brief: one line, 1-139 characters, written to entry.txt in the output dir.
Judge prizes concrete morning detail, relatability, and a convincingly
alarm-clock voice over generic wake-up jokes.

Round 1 scored 644224 (rank 262/4711) with: exact time + snooze count,
the clock quitting, an escalating lie to the 9:00 meeting, and a concrete
blanket image. This polish keeps that winning structure and only sharpens
the wording and twist.

Three original candidates drafted this session:
  A. "7:45, snooze #5: I quit. I'll text your 9:00 standup 'parking now'
     while you spoon the duvet like it pays rent." (111 chars)
     Rejected: "like it pays rent" is a familiar simile shape; the image
     lands softer than the winner's.
  B. "7:45, snooze #5: I quit. I'm telling your 9:00 meeting you're
     'in the lift' -- you're still hugging the blanket like a hostage
     negotiator." (137 chars)
     Rejected: near the 139 cap, two clauses compete, and "hostage
     negotiator" muddles who is holding whom.
  C. "7:45, snooze #5: I quit. I'll text your 9:00 standup 'parking now'
     from the duvet you've promoted to emergency contact." (119 chars)
     CHOSEN: keeps every winning element (7:45, snooze #5, I quit, the
     meeting lie, the blanket), tightens the lie to the very specific
     "parking now" (a text sent from bed), and swaps the life-raft simile
     for a fresher twist: the duvet promoted to emergency contact.
"""

import os

LINE = (
    "7:45, snooze #5: I quit. I'll text your 9:00 standup 'parking now' "
    "from the duvet you've promoted to emergency contact."
)


def main() -> None:
    # Gate: UTF-8 text of 1-139 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
