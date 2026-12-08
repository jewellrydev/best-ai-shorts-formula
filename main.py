"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the entry (a dense, repeatable 60s-or-under AI Shorts formula,
applied beat by beat to the example Short "I Let My AI Farm a Testnet
While I Slept") to the hardcoded path /output/entry.txt.
Gate: 1-280 UTF-8 characters.
"""

import os

ENTRY = (
    "HOOK 0-2s: 06:00 alarm, VO 'My AI farmed $47 asleep—how?' "
    "CAP wbw Anton Bold yellow centre; $/times=proof. "
    "0-6 alarm+balance, 7-15 02:00/03:30/05:00, "
    "16-22 re-hook 1 failed swap, "
    "23-30 balance+Q 'same wallet tmrw?' "
    "Runway4+11Labs v3+CapCut .2s, 1080p30. "
    "Daily: same locks, new $."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
