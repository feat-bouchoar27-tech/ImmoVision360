import csv
from pathlib import Path

BASE_DIR   = Path(__file__).resolve().parent.parent
LISTINGS   = BASE_DIR / "data" / "raw" / "tabular" / "listings.csv"
IMAGES_DIR = BASE_DIR / "data" / "raw" / "images"
TEXTS_DIR  = BASE_DIR / "data" / "raw" / "texts"

expected_ids = []
with open(LISTINGS, newline="", encoding="utf-8", errors="replace") as f:
    reader = csv.DictReader(f)
    for row in reader:
        listing_id = row.get("id", "").strip()
        if listing_id:
            expected_ids.append(listing_id)

total = len(expected_ids)

images_found = {p.stem for p in IMAGES_DIR.iterdir() if p.suffix == ".jpg"}
texts_found  = {p.stem for p in TEXTS_DIR.iterdir()  if p.suffix == ".txt"}

images_missing = [i for i in expected_ids if i not in images_found]
texts_missing  = [i for i in expected_ids if i not in texts_found]

print("=" * 50)
print("   RAPPORT SANITY CHECK – ImmoVision 360")
print("=" * 50)
print(f"  Total annonces CSV      : {total}")
print(f"  Images téléchargées     : {len(images_found)}")
print(f"  Images manquantes       : {len(images_missing)}")
img_rate = (len(images_found) / total * 100) if total else 0
print(f"  Taux images             : {img_rate:.1f}%")
print()
print(f"  Fichiers texte créés    : {len(texts_found)}")
print(f"  Fichiers texte manquants: {len(texts_missing)}")
txt_rate = (len(texts_found) / total * 100) if total else 0
print(f"  Taux textes             : {txt_rate:.1f}%")
print()
print("  Orphelins images (5 premiers) :")
for i in images_missing[:5]:
    print(f"    X {i}")
print("=" * 50)
