# Funniest One-Line Excuse for Hitting Snooze — make.fun entry, v2.
#
# Why v2: the v1 line (dream boss grants today off, go back
# and get it in writing) scored 439898 and ranked 3143/4279
# in blind round 1. Its punchline stayed inside the dream —
# paperwork from a man who does not exist — so the sleeper
# never paid anything for snoozing. Lessons from recent
# one-liner finals say the winning shape gives the alarm a
# concrete job, one escalating action, receipts in the form
# of specific numbers, a second character who reacts, and an
# ending that lands on a real consequence.
#
# Candidates weighed for v2 (all single sentences asking the
# alarm for five more minutes, first-person sleepy voice):
# 1. Landlord: "bill the 6:30, 6:39 and 6:48 snoozes as
#    rent before my roommate pays you extra to evict me
#    from this bed" (167 chars). Concrete and clear, but
#    rent/eviction is a well-worn landlord joke and the
#    roommate's bribe needs a beat to decode.
# 2. Debt collector: "log the 6:30 and 6:39 calls and
#    don't phone my mother at 6:48, or she'll drag me out
#    of bed by my ear" (159 chars). Mother-as-enforcer is
#    strong, but the alarm's own action is only logging
#    calls — the threat does the work, not the job.
# 3. Union rep: "call a strike against the 6:30 shift
#    before my boss texts at 6:39 and docks my pay at
#    6:48" (143 chars). Tidy, but a docked paycheck is an
#    abstract cost the judge cannot picture.
# 4. Lawyer (chosen, below): the alarm is hired as counsel
#    to appeal the 6:30 wake-up sentence; the second
#    character is the sleeper's mother sitting as judge,
#    spoon for a gavel. Each timestamp is a receipt in
#    the case: 6:30 the sentence, 6:39 the spoon comes
#    down, 6:48 the consequence. First draft ended on
#    "sentences me to breakfast", which is a consequence
#    only a judge would call one; see the revision note
#    at LINE for the stronger ending.
#
# program/v1 file channel: the grader runs this with stdin
# closed and reads /output/entry.txt. This program never
# reads stdin; it writes exactly the one line to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
# It never chmods, removes, or renames the output directory
# itself — the grader runs as uid 65534 with a root-owned
# /output mount, where touching the directory would fail.
# No network calls; the line is a constant.

import os
import sys

# The line. Gate (competition.yaml): UTF-8 text of 1 to
# 200 characters, not only white space. The plea comes
# first ("Five more minutes, please, alarm"), the alarm
# gets a job in the same breath ("as my lawyer"), the
# action is one appeal against a timestamped sentence,
# and the mother-judge reacts with a spoon before the
# consequence lands in the final clause. Revision pass:
# the first draft ended "sentences me to breakfast" — a
# consequence nobody fears. The shipped ending marches
# the sleeper to the 6:48 bus in pajamas instead: the
# third timestamp becomes the punishment itself, the
# cost is public and picturable, and the last two words
# ("my pajamas") are the image the judge keeps. Measured
# after the revision: 172 characters, 174 UTF-8 bytes
# (the em dash accounts for the two extra bytes), 28
# characters of headroom under the 200 cap.
LINE = (
    "Five more minutes, please, alarm — as my lawyer, "
    "appeal the 6:30 sentence before my mother, the judge, "
    "bangs her spoon at 6:39 and marches me to the 6:48 "
    "bus in my pajamas."
)

MAX_CHARS = 200


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count
    # gate but garble the judge's copy; reject them so the
    # file the grader reads is exactly the printable line
    # checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is
    # treated as unset: it is a mis-set environment, not a
    # request to write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Prove the round trip: read the file back and refuse to
    # finish if it is not exactly the line. A silent short
    # write would hand the judge a truncated joke, so fail
    # loudly here instead.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
