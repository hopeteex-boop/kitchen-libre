#!/usr/bin/env python3
"""Kitchen Libre: a short DIY perfume recipe inspired by Libre's public notes."""
import os
import stat

ENTRY = """Golden Freedom — Libre-inspired 50.00g EDP, 20% concentrate.
Top 2.70g: lavender oil 0.80g; distilled furocoumarin-free mandarin oil 1.20g; blackcurrant bud absolute 0.30g; petitgrain oil 0.40g.
Heart 3.50g: lavender oil 1.20g; orange blossom absolute 1.60g; jasmine absolute 0.70g.
Base 3.80g: white musk accord 1.50g; vanilla absolute 0.90g; cedarwood oil 0.50g; ambergris accord 0.90g.
Perfumer alcohol 40.00g. Total 50.00g.
Sparkling citrus, bold lavender, orange blossom, warm vanilla-musk.
Method: tare bottle on 0.01g scale; add base, heart, top; swirl; add alcohol, shake 30s; macerate dark/cool 14-28d, shake daily; filter if cloudy; label/date.
Safety: cosmetic-grade only; obey IFRA leave-on limits; patch-test inner elbow 24h; stop if irritated; avoid eyes/flame. Original, unaffiliated."""


def main() -> None:
    assert len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars, limit is 800"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
