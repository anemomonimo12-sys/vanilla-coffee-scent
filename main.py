import os

ENTRY = """Velvet Cafe Simmer - room scent only, never on skin.
Ingredients: 500 ml water; 18 g whole coffee beans, cracked; 1 vanilla pod (3 g), split and scraped; 8 g brown sugar; 2 g cocoa nibs; 4 g orange peel, no pith; 2 cardamom pods, crushed; 0.5 g salt.
Method: 1) Toast beans and cardamom in a dry pan 90 seconds over medium-low heat until fragrant, not smoking. 2) Add everything and water to a saucepan. 3) Simmer uncovered at the barest bubble, 80-85 C, 25 minutes; top up with 100 ml hot water if needed. Do not leave unattended. 4) Set pan in the room, off heat, 1 hour; re-warm 10 minutes to refresh. Discard after 1 day.
Scent: warm espresso softened by creamy vanilla, cocoa and caramelised sugar, lifted by orange-cardamom - a quiet luxury cafe, balanced, never bitter or sugary.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
