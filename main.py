#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) and prints it to stdout.
"""

import os

FORMULA = (
    "07:30 UTC pipeline: cron triggers Python. 1) Jupiter + Birdeye fetch SOL "
    "+ top-20 token prices/volumes; Helius DAS pulls on-chain events (mints, "
    "swaps, liquidations). 2) GPT-4o summarises each flagged token in 2 lines "
    "with evidence links. 3) Rule gate: 24h move>8%, volume>4x median, or "
    "liquidation>$2M. Alerts: Telegram HIGH instant with summary, LOW in "
    "19:00 digest; dedupe token 8h; cap 5 alerts/day, rest queued. Safety: "
    "cache 10 min, retry 3x, missing feed = skip + log + Slack warning, LLM "
    "cost capped $2/day, total pipeline <60s, crash alerts via PagerDuty, "
    "never fail silently."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
