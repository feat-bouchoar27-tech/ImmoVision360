import csv
import time
import random
import requests
from PIL import Image
from io import BytesIO
from pathlib import Path

BASE_DIR   = Path(__file__).resolve().parent.parent
LISTINGS   = BASE_DIR / "data" / "raw" / "tabular" / "listings.csv"
IMAGES_DIR = BASE_DIR / "data" / "raw" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

TARGET_NEIGHBOURHOOD = "Elysée"
TARGET_SIZE = (320, 320)
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

success = 0
errors  = 0
skipped = 0

with open(LISTINGS, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        neighbourhood = row.get("neighbourhood", "").strip()
        if TARGET_NEIGHBOURHOOD.lower() not in neighbourhood.lower():
            continue
        listing_id  = row.get("id", "").strip()
        picture_url = row.get("picture_url", "").strip()
        if not listing_id or not picture_url:
            continue
        dest = IMAGES_DIR / f"{listing_id}.jpg"
        if dest.exists():
            print(f"[SKIP] {listing_id}.jpg existe déjà")
            skipped += 1
            continue
        try:
            response = requests.get(picture_url, headers=HEADERS, timeout=15)
            response.raise_for_status()
            img = Image.open(BytesIO(response.content)).convert("RGB")
            img = img.resize(TARGET_SIZE, Image.LANCZOS)
            img.save(dest, format="JPEG", quality=85)
            print(f"[OK]   {listing_id}.jpg sauvegardé")
            success += 1
        except Exception as e:
            print(f"[ERR]  ID {listing_id} : {e}")
            errors += 1
        time.sleep(random.uniform(0.5, 1.5))

print("=" * 40)
print(f"Succès  : {success}")
print(f"Erreurs : {errors}")
print(f"Skippés : {skipped}")
