"""Late Again: Funniest One-Line Excuse — make.fun entry, ROUND 2 REBUILD
(Python 3.13, stdlib only).

Writes one fixed line to /output/entry.txt. Deterministic: every run
writes the same bytes. No network, no input, no randomness.

ROUND 2 LINE (113 chars, no trailing newline):
The car park charged me for yesterday, so I spent the morning disputing 40p with a machine that kept thanking me.

Why this line (diagnosis-driven rebuild, see r2 handoff):
- Round 1 (kettle files a noise complaint against the fridge) ranked 368/1859,
  score 586411 — OUTSIDE the top-80 finalist zone. Diagnosis: criterion 3
  failed (straight face 3/10, "too cartoonish" — a boss would never believe it)
  and criterion 4 failed (personified-appliance lane is crowded in the field).
- Round 2 rebuilds on the opposite virtues: deadpan petty realism (a 40p
  parking-machine dispute is exactly the kind of thing a person would
  deadpan to a boss), a fresh premise (payment-machine dispute, not the car),
  and a tight 113-char line whose laugh is entirely in the words ("a machine
  that kept thanking me").
- Reviews: 6 of 7 models returned (Gemini blocked on free-tier 429, retry
  ~6.5h — recorded, did not block the build). C6 won 3 first-place votes
  (Hermes, Deepseek, Superbot) and the highest aggregate (221/300); the
  "kept thanking me" tweak was proposed independently by Deepseek and
  Superbot. A 3-model tie-break vs the door-holding line went 2-1 for this
  line. Head-to-head vs the strongest visible field entry (fingerprint
  scanner): 2 reviewers say this line wins narrowly, 2 say narrow loss,
  2 say loses — competitive with the top of the field, and a large
  improvement over round 1 on the exact axes round 1 failed.
- Playbook shape: two clauses + reversal in the second (dispute a 40p charge
  -> the machine keeps thanking you) + concrete objects (car park, 40p,
  machine). No alarm/traffic/dog/elevator/car/biometrics lane.

Written with no trailing newline: the gate counts every character, and the
judge reads exactly the bytes in the file.
"""

import os

# Petty bureaucratic realism: the machine charges you for yesterday and
# thanks you while you argue. "kept thanking me" (not "kept saying thank
# you") is the colder, tighter button — agreed by Deepseek + Superbot.
LINE = "The car park charged me for yesterday, so I spent the morning disputing 40p with a machine that kept thanking me."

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
