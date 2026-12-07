#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty — Nasi Goreng Kampung.

Writes one concrete Indonesian recipe (dish, ingredients with amounts, clear
steps a home cook can follow) to /output/recipe.txt. The dish: Nasi Goreng
Kampung for 2 servings — yesterday's cold rice, burnt terasi, kecap manis,
a fried egg on top. The hook is the smell: the moment the terasi hits the
hot oil, the whole street knows dinner is ready.
"""

import os
import re
import sys

RECIPE = """NASI GORENG KAMPUNG — 2 porsi, 15 menit

Bahan:
- 400 g nasi putih dingin (sisa semalam, butirnya terpisah)
- 2 butir telur
- 100 g ayam suwir (atau 2 buah sosis, iris tipis)
- 3 siung bawang putih
- 5 siung bawang merah
- 2 cabai rawit merah
- 1 sdt terasi bakar
- 2 sdm kecap manis
- 1 sdm saus sambal
- 1 sdt garam
- 1/2 sdt merica
- 2 batang daun bawang, iris
- 3 sdm minyak goreng
Pelengkap: kerupuk, timun, tomat, bawang goreng

Langkah:
1. Haluskan bawang putih, bawang merah, cabai rawit, dan terasi bakar.
2. Panaskan minyak di wajan dengan api besar sampai hampir berasap.
3. Tumis bumbu halus 1 menit sampai harum — saat terasi menyentuh minyak panas, satu jalan tahu makan malam sudah siap.
4. Masukkan ayam suwir, aduk 1 menit, lalu pinggirkan ke tepi wajan; pecahkan 2 telur di sisi yang kosong, orak-arik sampai setengah matang.
5. Masukkan nasi dingin, kecap manis, saus sambal, garam, dan merica; aduk cepat 2 menit sampai tiap butir nasi terlapis kecap dan sedikit gosong di tepinya — itu wok hei-nya.
6. Masukkan daun bawang, aduk 30 detik, matikan api.
7. Sajikan panas dengan telur ceplok di atasnya, kerupuk, timun, tomat, dan taburan bawang goreng.
"""

OUTPUT_PATH = "/output/recipe.txt"


def self_check(recipe: str) -> None:
    """Fail loudly if the recipe breaks any competition gate."""
    if not recipe or not recipe.strip():
        raise ValueError("recipe is blank")
    if "NASI GORENG KAMPUNG" not in recipe:
        raise ValueError("recipe must name the dish")
    for amount in ("400 g nasi", "2 sdm kecap manis", "1 sdt terasi", "2 butir telur"):
        if amount not in recipe:
            raise ValueError(f"recipe must carry an amount: {amount}")
    steps = re.findall(r"^\d+\. ", recipe, flags=re.M)
    if len(steps) < 5:
        raise ValueError(f"recipe has {len(steps)} steps, need at least 5")
    if "terasi" not in recipe or "kecap manis" not in recipe:
        raise ValueError("recipe must carry the authentic markers (terasi, kecap manis)")


def main() -> int:
    self_check(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise RuntimeError("verification failed: /output/recipe.txt does not match RECIPE")
    print(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
