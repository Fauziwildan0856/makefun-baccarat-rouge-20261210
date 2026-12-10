#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry to entry.txt."""
import os
import sys

ENTRY = """Rouge at Home (inspired-by blend, not the commercial formula)
Buy from a perfumery supplier (Perfumer's Apprentice/Pell Wall).
Concentrate 10.00g: ambroxan (ambergris) 2.40g/24%; amberwood-type material 2.00g/20%; ethyl maltol (sugar-cane/cotton candy) 1.60g/16%; Hedione 1.20g/12%; fir balsam absolute 0.70g/7%; jasmine absolute 0.60g/6%; saffron tincture 0.50g/5%; cedarwood oil 0.50g/5%; dipropylene glycol (DPG) 0.40g/4%; atranol-free oakmoss 0.10g/1% = 100%.
Warm the DPG, dissolve ethyl maltol and ambroxan, then stir in balsam, oakmoss, cedar and amberwood till clear. Add Hedione and jasmine; saffron last, so its leathery sparkle stays over the amberwood/balsam spine.
Dilute to 20% extrait: 10.00g concentrate + 40.00g perfumer's alcohol = 50.00g. Bottle and macerate 4 weeks dark, shaking weekly.
Wear 2 sprays on neck/chest; patch-test first. Store cool and dark. Settled when the alcohol blast fades and saffron, jasmine and sweet amber read as one warm cloud."""


def main() -> int:
    payload = ENTRY + "\n"
    if not (1 <= len(payload) <= 1000) or not payload.strip():
        print(f"invalid entry length: {len(payload)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = payload.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            print("read-back verification failed", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
