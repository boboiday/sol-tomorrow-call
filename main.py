"""SOL Tomorrow: The Sharpest Call Wins.

One concrete Solana price call for tomorrow (5 Dec 2026), hard-coded at
build time: the grader runs offline, so no live price is fetched.
"""

import os

CALL = (
    "SOL closes tomorrow near $62.50: BTC is grinding at the lows after the "
    "$60,139-to-$51,289 dump and sellers still control the weekend tape, so "
    "SOL follows beta lower and breaks $64. Wrong if SOL reclaims $68 "
    "\u2014 that would mean dip buyers, not sellers, own the weekend."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    with open(path, "r", encoding="utf-8") as f:
        saved = f.read()
    if saved != CALL:
        raise SystemExit("entry.txt does not match the call")
    if not 1 <= len(saved) <= 300 or not saved.strip():
        raise SystemExit("entry.txt outside the 1-300 character gate")
    print(CALL)


if __name__ == "__main__":
    main()
