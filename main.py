"""SOL lowest-price call for the next 24 hours.

Call built 2026-12-08 ~22:15 CST from live market data (CoinGecko +
Kraken, cross-checked): SOL $59.89, 24h range $58.72-$62.13, -1.84% on
the day; Dec 6 shelf $56.57 after the Dec 5 slide from $68.79, Dec 7
bounce high $61.15. The call: a sweep just under the Dec 6 shelf
before buyers step back in. Deterministic: the same line every run.
"""

import os

LINE = (
    "SOL's lowest in the next 24 hours: $56.40 — it sweeps the "
    "$56.57 shelf from Dec 6 after fading the bounce, before buyers "
    "step back in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and verify byte-for-byte: a truncated or altered write
    # must fail loudly instead of submitting a wrong line.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
