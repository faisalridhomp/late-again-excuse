"""Late Again: Funniest One-Line Excuse — make.fun entry, ROUND 3 (FINAL) REBUILD
(Python 3.13, stdlib only).

Writes one fixed line to /output/entry.txt. Deterministic: every run
writes the same bytes. No network, no input, no randomness.

ROUND 3 LINE (110 chars, no trailing newline):
My shoelace snapped, so I tied it to the other one, and I've been walking to work in small circles ever since.

Why this line (diagnosis-driven rebuild, see r3 handoff):
- Round 2 (car park charged me for yesterday, disputing 40p with a machine
  that kept thanking me) ranked 192/3069, score 631592 — OUTSIDE the top-80
  finalist zone. Diagnosis: the closing image is a polite machine, not a
  physical image; the laugh is subtle politeness (personified-object humour,
  the same move that sank round 1's kettle); "car park / 40p" is UK-coded;
  reviewers split 2-2-2 on whether it beat the fingerprint-scanner bar, all
  on the payoff. The field is extremely dense (neighbours within ~1,200
  points), so round 3 needs a bigger swing on the closing image, not polish.
- Round 3 rebuilds on the opposite virtues: a hard PHYSICAL closing image
  ("walking to work in small circles") in the fingerprint entry's own
  register ("escorting myself to my own desk"), a genuinely fresh premise
  (shoelace — no visible field entry uses it, not an avoided lane), and a
  deadpan tall tale a boss would actually hear. Deepseek's tweak ("to work")
  converts the observation into an explicit lateness excuse (criterion 1)
  and is the only reviewer-verified beat of the fingerprint bar this round.
- Reviews (3 of 7 returned; Gemini 503 + CLI timeout, Superbot daily limit,
  Hermes + Codex OpenRouter free daily 429 — all recorded, none blocked the
  build): C5 wins 2 of 3 first-place votes (Deepseek 39/50, 41 tweaked;
  Copilot 34/50) vs C1's 1 (Groq 39/50). Aggregate: C1 109, C5 107
  (109 with the tweak). Head-to-head vs the fingerprint-scanner entry:
  Deepseek says C5+tweak beats it narrowly on freshness, tightness and the
  physical closing image; Groq and Copilot say none of the five beats it,
  with C5 the best image of the five.
- Playbook shape: two clauses + reversal in the second (tie your shoes
  together -> walk in circles to work) + concrete object (shoelace). No
  alarm/traffic/dog/elevator/car/biometrics/payment-machine lane.

Written with no trailing newline: the gate counts every character, and the
judge reads exactly the bytes in the file.
"""

import os

# Physical closing image in the fingerprint entry's register: you don't
# describe being late, you are SEEN walking to work in small circles.
# "to work" (Deepseek's tweak) makes the lateness explicit — criterion 1 —
# without bolting anything on.
LINE = "My shoelace snapped, so I tied it to the other one, and I've been walking to work in small circles ever since."

assert 1 <= len(LINE) <= 159

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR")
if not OUTPUT_DIR:
    raise SystemExit("MAKEFUN_OUTPUT_DIR is not set — refusing to write entry.txt to a default location")


def main():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError as exc:
        raise SystemExit(f"cannot create output dir {OUTPUT_DIR!r}: {exc}") from exc
    if not os.access(OUTPUT_DIR, os.W_OK):
        raise SystemExit(f"output dir {OUTPUT_DIR!r} is not writable")
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt bytes differ from LINE"
    assert len(data) == len(LINE), "entry.txt byte length changed"
    assert not data.endswith((b"\n", b"\r", b" ", b"\t")), "entry.txt has trailing newline/whitespace"
    assert 1 <= len(data) <= 159, "gate: entry must be 1-159 chars"


if __name__ == "__main__":
    main()
