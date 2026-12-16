import os

CARD = """Mahogany Teakwood inspired-by card (original blend, public notes only)
One 220g candle, 250ml heatproof jar. Weigh: 202g soy-coconut wax;
18g fragrance oil (8.2% load): 8g rich mahogany, 5g black teakwood,
3g dark oak, 2g frosted lavender; one 2g cotton wick (CD-14/ECO-8,
70mm jar), stickered dead centre.
1. Melt wax bain-marie to 75C, never direct heat; off heat.
2. At 65C stir in all 18g oil 2 minutes, scraping walls: lavender lifts
first, mahogany/teakwood carry the body, oak dries the finish.
3. Cool to 55C, pour slowly down the wick; tap jar 10x for bubbles,
peg the wick centred across the rim.
4. Set 24h, cure 14 days lidded, trim wick to 5mm. Weak throw = next
pour 20g oil/200g wax. Sinkhole = poke 4 holes, heat-gun flat, cure 3d.
Sweating top = blot, cure 7 more days.
Safety: heatproof tray, no drafts, max 4h, never unattended, stop at
10mm wax left so the jar never overheats."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD + "\n")

if __name__ == "__main__":
    main()
