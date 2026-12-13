#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late (resubmit, v2).

Writes exactly one funny English line (<= 200 characters) to
$OUTPUT_PATH or /output/entry.txt, then reads it back and checks it
is exactly one non-blank line of 1-200 characters.

The line (61 chars):
  "I was on time, but my shadow got stuck in the revolving door."

Why this line, mock-judged against the kit's five judge criteria in
order (1 one funny excuse, 2 punchline lands in two seconds, 3
specific and absurd beats generic, 4 surprising and deadpan, 5
shorter wins ties), each scored out of 10:

Old line, v1 (61 chars, live round-1 result 44.41%, #2,708/3,700):
  "A goose stole my left shoe and I had to negotiate its return."
  C1 9, C2 7, C3 8, C4 7, C5 9 = 40/50.
  Weaknesses: it carries TWO beats (theft, then negotiation), so
  the reveal ("stole my left shoe") is followed by an explanation
  ("negotiate its return") that the punchline research says to cut;
  and goose-plus-shoe is a crowded concept in this field (a
  neighbour at #2,706 is literally a goose-shoe hostage line).

Candidate B, the new line (61 chars):
  "I was on time, but my shadow got stuck in the revolving door."
  C1 9, C2 9, C3 10, C4 10, C5 9 = 47/50.
  ONE concrete absurd detail (a shadow stuck in a revolving door),
  stated deadpan with no wink and no explanation; the reveal words
  ("revolving door") sit at the very end, so nothing is said after
  the laugh; the excuse is one nobody would dare say out loud; no
  confession and no mocking punchline (the shape the Last Words
  top 1-5 analysis says scores ~18 points below the paid zone).

Candidate C (63 chars):
  "I missed my stop because the driver and I were both new here."
  C1 10, C2 8, C3 8, C4 7, C5 9 = 42/50.
  A clean twist and an explicit reason, but "two rookies" is a
  familiar joke shape, less absurd and less visual than B, and its
  surprise is smaller.

Candidate D (60 chars):
  "The train was on time, which caught me completely off guard."
  C1 5, C2 8, C3 7, C4 8, C5 10 = 38/50.
  Rejected: the excuse logic is muddled (a train being on time is
  not, on its face, a reason for being late), so it fails the
  first criterion, which the judge applies before the rest.

Candidate E (71 chars):
  "My bus stopped for a duck crossing, and we all agreed it was
  worth it."
  C1 9, C2 7, C3 8, C4 6, C5 7 = 37/50.
  Rejected: two beats again, and "we all agreed it was worth it"
  justifies the joke after the reveal instead of letting it land.

Winner: candidate B. It beats the old line on C2, C3 and C4 and ties
it on C1 and C5 (both lines are 61 characters). The structural
improvement is the point: one beat, reveal last, fresher absurdity.
"""

import os
from pathlib import Path

LINE = "I was on time, but my shadow got stuck in the revolving door."


def write_entry() -> str:
    os.umask(0o022)
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return target.read_text(encoding="utf-8")


def main() -> None:
    content = write_entry()
    kept = [ln for ln in content.splitlines() if ln.strip()]
    assert len(kept) == 1, f"expected exactly 1 non-blank line, got {len(kept)}"
    line = kept[0]
    assert 1 <= len(line) <= 200, f"line length {len(line)} out of range"
    assert "\n" not in line and "\r" not in line, "line must not contain a newline"
    assert "http" not in line.lower() and "://" not in line, "line must not contain a link"
    assert line.endswith("."), "line must end with a period"
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
