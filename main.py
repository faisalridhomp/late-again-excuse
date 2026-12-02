"""Late Again: Funniest One-Line Excuse — make.fun entry (Python 3.13, stdlib only).

Writes one fixed line to /output/entry.txt. Deterministic: every run
writes the same bytes. No network, no input, no randomness.

DRAFT line replaced by the review winner (5 of 7 reviewers in; Hermes and
Codex blocked on OpenRouter 429 free-tier limits — recorded in handoff):
My kettle filed a noise complaint against the fridge, so I've spent the morning in binding mediation with my own kitchen.

Winner-template shape (playbook rule 4): two clauses + reversal in the
second + a concrete object. Setup: the kettle files a noise complaint
AGAINST THE FRIDGE — an appliance feud, joke complete in the first clause.
Reversal: the morning is spent in binding mediation with my own kitchen —
the complainer is now the mediator. Concrete objects: the kettle, the
fridge, the kitchen, binding mediation. 121 chars, inside the 159-char gate.

Review consensus (see handoff): C5 won with Groq and Deepseek, placed 2nd
with Copilot, tied 2nd with Superbot; only Gemini ranked it 4th (too
surreal). C3 won with Copilot and Superbot but Gemini scored its premise
3/10 — direct collision with the strongest field entry (fingerprint
scanner / visitor-badge loop) — and Groq ranked it last. C2 won with
Gemini alone but Deepseek ranked it last (28/50) and Superbot 5.0 — the
"locksmith let himself out" clause needs decoding. Deepseek's tweak
("against the fridge" + "binding mediation" + cut "instead of coming to
work") fixes C5's two weak spots: abstract "my own appliances" and the
filler tail. Field autopsy (2026-12-02, 146 entries): strongest visible
field line is the fingerprint-scanner one; C5's lane (appliance dispute)
does not borrow its "my own security won't admit me" structure.

Written with no trailing newline: the gate counts every character, and the
judge reads exactly the bytes in the file.
"""

import os

# The kettle files a noise complaint against the fridge — an appliance
# feud, not a device-rejection lane. "Binding mediation" is the deadpan
# legalese turn; "my own kitchen" replaces the abstract "my own appliances".
LINE = "My kettle filed a noise complaint against the fridge, so I've spent the morning in binding mediation with my own kitchen."

assert 1 <= len(LINE) <= 159

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt bytes differ from LINE"
    assert 1 <= len(data) <= 159, "gate: entry must be 1-159 chars"


if __name__ == "__main__":
    main()
