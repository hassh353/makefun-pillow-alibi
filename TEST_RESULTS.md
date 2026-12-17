# Test Results — The Pillow's Alibi: One Funny Line

## Brief constraints

- One funny English line, maximum 160 characters.
- Spoken by the pillow defending itself for making its owner late.
- Judged pairwise on: unexpected punchline, distinct pillow voice, immediate clarity.
- The pillow needs a specific surprising motive or argument, not merely
  "I was too comfortable."

## Candidate lines considered

1. "In my defense, Your Honor, I tried to wake him — then he hugged me tighter and promoted me from pillow to accomplice."
   - Clear courtroom voice and a clean punchline, but "tried to wake him"
     is a claim the pillow cannot really back up, and the scene is generic.

2. "Your Honor, I'm not soft on crime — he pinned me down, drooled on the evidence, and made me hide him from his alarm."
   - "Soft on crime" is a nice pillow pun and the drool is specific, but
     three clauses compete and the ending lands softer than the middle.

3. "My alibi is simple: I was under his head when he chose, three snoozes in a row, to make me the getaway pillow."
   - "Getaway pillow" is a fun image, but a getaway implies the pillow
     helped him escape, which slightly muddies the defense.

4. "I object: he set three alarms, then used me as a snooze button with feathers and blamed the furniture."
   - Distinct voice, but "snooze button with feathers" describes the
     owner's behavior more than it gives the pillow an alibi.

5. "Your Honor, check the drool: I was pinned under his head while he snoozed three alarms and promoted me to accomplice."
   - Strongest: it opens with physical evidence only a pillow could offer,
     gives a concrete alibi (pinned under his head), names the owner's
     actual choices (three snoozes), and ends on the unexpected promotion
     to accomplice. One scene, instantly clear.

## Chosen line

Candidate 5, with one refinement pass: the colon became an em dash so the
evidence reads as a courtroom exhibit, and "while he snoozed three alarms"
tightened to "through three snoozes" to keep the rhythm brisk.

> Your Honor, check the drool — I was pinned under his head through three snoozes; he promoted me from pillow to accomplice.

## Local test

Run on 2026-12-17 with `python3 main.py` (exit code 0):

- Output: `Wrote 122-character line to /output/entry.txt`
- Character count (Python `len` of the line, trailing newline excluded):
  **122** — within the 1–160 limit.
- `/output/entry.txt` contains exactly the chosen line followed by one
  trailing newline (125 bytes on disk; the em dash is 3 bytes in UTF-8).
- Single-line check: no newline or carriage return inside the line —
  passed.
- `LINE` constant in `main.py` matches the file contents exactly, and
  the built-in `validate()` helper returns 122 without error.
