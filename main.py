"""Emit a one-line, checkable prediction about Bitcoin and AI agents.

The claim names the rail and the unit. x402-style payments between
agents are priced per call, so the settlement asset has to hold its
value while the task runs; that points to USDC, not BTC. A 70%
confidence and an over-80% share by December 2027 make the line
something the end of 2027 can settle.

The program is deterministic and standard-library only. Every run
writes the same bytes, the line plus one trailing newline, to
/output/entry.txt.
"""

import os

PREDICTION = (
    "I'd bet 70%: by Dec 2027 over 80% of x402 payments between AI "
    "agents will settle in USDC, not BTC — agents pay per call and "
    "can't reprice mid-task."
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
    # can ever alter the judged text between runs or machines. The
    # gate above runs first: an invalid line is never written.
    payload = (PREDICTION + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
