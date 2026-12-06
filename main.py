"""Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes the call (one price number plus one sentence of reasoning) to
/output/entry.txt. Standard library only, no network.

Grounding (CoinGecko, 6 Dec 12:52 WIB): BTC $43,931, -1.2% 24h;
7-day range $41,334-$61,243; the 5 December flush to $41,034 wiped
$3.7B of leveraged longs. The number is a call, not a claim of fact.
"""

import os

LINE = (
    "Bitcoin trades $46,800 at 00:00 UTC on 8 December. "
    "The 5 December flush to $41,034 wiped $3.7B of leveraged longs, "
    "and with the book cleared the bounce reclaims the $45,275 high "
    "and keeps running into the stops above it."
)

MIN_LEN = 1
MAX_LEN = 280


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise SystemExit(
            f"entry is {len(LINE)} chars, outside the {MIN_LEN}-{MAX_LEN} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {os.path.join(out_dir, 'entry.txt')} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
