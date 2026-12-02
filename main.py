import os

RECIPE = """One Pound, One Perfect Banana Cake

1 lb (454 g) flour; 1 lb (454 g) butter; 1 lb (454 g) sugar; 1 lb (454 g) eggs (about 8); 1 lb (454 g) very ripe bananas (3-4, mashed); 1 tsp baking soda; 1/2 tsp salt; 1 tsp vanilla.

Oven 175°C (350°F); grease and line a 9x5-inch loaf tin. Cream butter and sugar. Add eggs one by one, then bananas and vanilla. Fold in flour, soda, salt until just mixed; do not overmix. Bake 60-70 min until golden, cracked, skewer clean. Cool in tin 10 min. Moist tender crumb, buttery caramel-banana aroma, deep banana flavour.

Variations: Chocolate-chip walnut: dark chocolate chips and toasted walnuts. Brown-butter cinnamon streusel: brown the butter, top with brown-sugar cinnamon crumb.

Tips: Moist crumb: stop when flour disappears; overmixing densifies it; use extra-ripe bananas. Even rise: room-temperature ingredients, soda mixed evenly in flour, oven shut 30 min. Banana flavour: black-spotted bananas, some brown sugar, rest it overnight.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
