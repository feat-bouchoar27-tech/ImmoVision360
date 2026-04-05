import csv
import re
from pathlib import Path
from collections import defaultdict

BASE_DIR   = Path(__file__).resolve().parent.parent
REVIEWS    = BASE_DIR / "data" / "raw" / "tabular" / "reviews.csv"
TEXTS_DIR  = BASE_DIR / "data" / "raw" / "texts"
TEXTS_DIR.mkdir(parents=True, exist_ok=True)

def clean_text(raw):
    text = re.sub(r"<[^>]+>", " ", raw)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()

corpus = defaultdict(list)

with open(REVIEWS, newline="", encoding="utf-8", errors="replace") as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader):
        try:
            listing_id = row.get("listing_id", "").strip()
            comment    = row.get("comments", "").strip()
            if listing_id and comment:
                corpus[listing_id].append(clean_text(comment))
        except Exception as e:
            print(f"Ligne {i} ignorée : {e}")

print(f"{len(corpus)} annonces trouvées")

written = 0
skipped = 0

for listing_id, comments in corpus.items():
    dest = TEXTS_DIR / f"{listing_id}.txt"
    if dest.exists():
        skipped += 1
        continue
    with open(dest, "w", encoding="utf-8") as out:
        out.write(f"Commentaires pour l'annonce {listing_id}:\n")
        out.write("=" * 50 + "\n\n")
        for idx, comment in enumerate(comments, start=1):
            out.write(f"• [{idx:04d}] {comment}\n\n")
    written += 1

print("=" * 40)
print(f"Fichiers écrits  : {written}")
print(f"Fichiers skippés : {skipped}")
print("Terminé !")
