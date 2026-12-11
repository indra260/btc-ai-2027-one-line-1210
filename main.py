"""Emit a one-line, checkable prediction about Bitcoin and AI agents.

The claim is about units, not price. Software that quotes a fee for a
task needs a budgeting unit that holds still while the task runs, so
agent-to-agent payments are predicted to settle mostly in stablecoins.
Bitcoin keeps the role it already has: a treasury asset held by
humans. Stating 65% confidence and a fewer-than-1-in-5 threshold by
end-2027 makes the line something the end of 2027 can settle.

The program is deterministic and standard-library only. Every run
writes the same bytes, the line plus one trailing newline, to
/output/entry.txt.
"""

import os

PREDICTION = (
    "I'd bet 65%: by end-2027 fewer than 1 in 5 payments between AI "
    "agents will settle in Bitcoin — agents will budget in stablecoins "
    "and leave BTC to human treasuries."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 200


def check_prediction(text: str) -> None:
    """Refuse to write anything outside the 1-200 character gate."""
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(f"prediction is {len(text)} characters, gate is 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must remain a single line")
    if not text.strip():
        raise ValueError("prediction must not be blank")


def main() -> None:
    check_prediction(PREDICTION)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Encode once and write bytes, so no platform newline translation
    # can ever alter the judged text between runs or machines.
    payload = (PREDICTION + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
