# src/fetch_weather.py
import csv
from datetime import datetime
from pathlib import Path

def main():
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    cities = ["Tehran","Helsinki","Stockholm","Oslo","Copenhagen","Berlin","London","Paris","Rome","Madrid"]

    rows = []
    for i, c in enumerate(cities, start=1):
        rows.append({
            "id": i,
            "city": c,
            "datetime": datetime.utcnow().isoformat(),
            "temp_c": round(10 + i * 1.7, 1),
            "humidity": 50 + (i % 10),
            "weather": "Sunny" if i % 2 == 0 else "Cloudy"
        })

    out_fp = Path("data/raw/weather_sample.csv")
    with out_fp.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id","city","datetime","temp_c","humidity","weather"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"WROTE {out_fp} ({len(rows)} rows)")

if __name__ == "__main__":
    main()
