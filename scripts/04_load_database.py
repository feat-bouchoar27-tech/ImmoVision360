import csv
import random
import psycopg2
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LISTINGS = BASE_DIR / "data" / "raw" / "tabular" / "listings.csv"

conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="immovision360",
    user="postgres",
    password="1111"
)
cursor = conn.cursor()

success = 0
errors  = 0

with open(LISTINGS, newline="", encoding="utf-8", errors="replace") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            cursor.execute("""
                INSERT INTO listings (
                    id, name, host_id, host_name, neighbourhood,
                    latitude, longitude, room_type, price,
                    minimum_nights, number_of_reviews, last_review,
                    reviews_per_month, calculated_host_listings_count,
                    availability_365, number_of_reviews_ltm, license,
                    Standardization_Score, Neighborhood_Impact
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (id) DO NOTHING
            """, (
                int(row.get("id") or 0),
                row.get("name", ""),
                int(row.get("host_id") or 0),
                row.get("host_name", ""),
                row.get("neighbourhood", ""),
                float(row.get("latitude") or 0),
                float(row.get("longitude") or 0),
                row.get("room_type", ""),
                row.get("price", ""),
                int(row.get("minimum_nights") or 0),
                int(row.get("number_of_reviews") or 0),
                row.get("last_review", ""),
                float(row.get("reviews_per_month") or 0),
                int(row.get("calculated_host_listings_count") or 0),
                int(row.get("availability_365") or 0),
                int(row.get("number_of_reviews_ltm") or 0),
                row.get("license", ""),
                random.choice([1, -1, 0]),
                random.choice([1, -1, 0])
            ))
            success += 1
        except Exception as e:
            errors += 1
            conn.rollback()
            continue
        if success % 1000 == 0:
            conn.commit()
            print(f"{success} lignes inserees...")

conn.commit()
cursor.close()
conn.close()

print("=" * 40)
print(f"Lignes inserees : {success}")
print(f"Erreurs         : {errors}")
print("Termine !")
