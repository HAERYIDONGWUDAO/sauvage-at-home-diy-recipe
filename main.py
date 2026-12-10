#!/usr/bin/env python3
"""Entry for make.fun's "Sauvage at Home: One DIY Recipe" bounty."""
import os

ENTRY = "Sauvage at Home — an original inspired-by recipe (not the commercial formula)\n\nMakes 30 ml of eau de toilette at about 15% concentration.\n\nConcentrate (4.5 ml total), measured with a pipette:\n- Bergamot FCF essential oil (top): 1.35 ml (30%)\n- Lavender essential oil (heart): 0.90 ml (20%)\n- Ambroxan, 20% solution in dipropylene glycol (base): 1.35 ml (30%)\n- Vanilla absolute or 10% vanillin solution (base): 0.45 ml (10%)\n- Sichuan pepper CO2 extract or black pepper oil (heart): 0.27 ml (6%)\n- Star anise essential oil (heart): 0.18 ml (4%)\n\nMethod:\n1. In a clean glass vial, add the ambroxan solution and vanilla first, then the lavender, pepper, and star anise, and the bergamot last so the bright top note is not lost. Swirl gently; do not shake hard.\n2. Cap and rest the concentrate in a dark cupboard for 48 hours so the pepper and anise settle into the lavender instead of shouting over it.\n3. Dilute: pour the 4.5 ml concentrate into a 30 ml spray bottle and top up with 25.5 ml perfumer's alcohol (96% ethanol). That sets the final concentration at roughly 15%.\n4. Macerate the diluted bottle, capped and away from light, for 2-4 weeks, rolling it gently once a day for the first week. It smells harsh and peppery in week one; the ambroxan-vanilla base only rounds out after week two. Filter through a coffee filter only if it stays cloudy.\n\nSafety:\n- Patch test on the inner elbow and wait 24 hours before wearing; stop if it itches or reddens. Use bergamot FCF (furocoumarin-free) to avoid sun sensitivity, and check each supplier's IFRA usage limits for leave-on products.\n- Ethanol is flammable: blend away from flames and stoves, with ventilation, and never spray near open fire.\n- Keep away from eyes, broken skin, children, and pets. Store capped, upright, cool, and dark; label the bottle with the date and ingredients."
MAX_CHARS = 4000


def main():
    assert ENTRY.strip(), "entry must not be empty"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and len(ENTRY) > 200
    main()
