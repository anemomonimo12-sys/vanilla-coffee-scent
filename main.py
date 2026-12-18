import os

ENTRY = """Velvet Cafe Simmer - room scent only, never on skin.
Ingredients: 500 ml water; 14 g medium-roast coffee beans, cracked; 1 vanilla pod (3 g), split and scraped; 6 g brown sugar; 3 g cocoa nibs; 4 g toasted hazelnuts, cracked; 3 g orange peel, no pith; 1 cardamom pod, crushed.
Method: 1) Toast beans, hazelnuts, cardamom in a dry pan, 90 seconds medium-low, until fragrant, not smoking. 2) Add water, sugar, cocoa; simmer uncovered at 80-85 C, 15 minutes. 3) Off heat, stir in vanilla and orange; steep covered 10 minutes, then uncover in room 1 hour. Re-warm 10 minutes to refresh; never unattended; discard after 1 day.
Scent: silky vanilla over mellow coffee, praline hazelnut and cocoa, a whisper of orange-cardamom - a hushed luxury cafe, warm and balanced, never bitter or sugary.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
