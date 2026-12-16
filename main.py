import os

RECIPE = """Crispy Kecap Egg Rice (one pan, 6 minutes)

Ingredients (exactly 3):
1. 1 cup cold leftover cooked rice
2. 1 egg
3. 1 tablespoon kecap manis (sweet soy sauce)

Steps:
1. Heat a dry nonstick pan on medium-high. Press the rice into a thin pancake and leave it 3 minutes, until the bottom is crisp and golden.
2. Flip it in chunks. Crack the egg over the rice, drizzle on the kecap manis, and stir 1 minute until the egg just sets and coats everything glossy.
3. Eat straight from the pan: crunchy edges, soft centre, sweet-salty caramel in every bite. No extra dishes, no shopping.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
