"""Istanbul live traffic index feeder / İstanbul canlı trafik indeksi besleyicisi.

Fetches IBB's public traffic index web service (city-wide, Asian side, European side; 0-100) and writes:
  canli.json            latest value + last 24 hourly values (read by browsers: raw.githubusercontent.com sends CORS headers)
  gecmis/<year>.csv     hourly history, appended and de-duplicated (the service itself only keeps about 400 days)
Source: IBB Open Data Portal, "Trafik İndeks Değeri Web Servisi", IBB Open Data License (attribution required).
Standard library only. Usage: python canli.py [--backfill DAYS]"""
import csv, json, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path

K = Path(__file__).resolve().parent
URL = "https://api.ibb.gov.tr/tkmservices/api/TrafficData/v1/"
HDR = {"User-Agent": "Mozilla/5.0 (compatible; open-data-client)", "Accept": "application/json"}  # without Accept the service returns XML


def get(path):
    with urllib.request.urlopen(urllib.request.Request(URL + path, headers=HDR), timeout=60) as f:
        return json.loads(f.read())


def append_history(rows):
    by_year = {}
    for r in rows:
        t = r["TrafficIndexDate"][:16]
        by_year.setdefault(t[:4], {})[t] = int(r["TrafficIndex"])
    for year, new in by_year.items():
        f = K / "gecmis" / f"{year}.csv"
        old = {}
        if f.exists():
            with f.open(encoding="utf-8") as h:
                old = {row["zaman"]: int(row["indeks"]) for row in csv.DictReader(h)}
        old.update(new)
        with f.open("w", encoding="utf-8", newline="") as h:
            w = csv.writer(h); w.writerow(["zaman", "indeks"])
            for t in sorted(old):
                w.writerow([t, old[t]])


def main():
    days = int(sys.argv[sys.argv.index("--backfill") + 1]) if "--backfill" in sys.argv else 1
    now = get("TrafficIndex_Sc1_Cont"); hist = get(f"TrafficIndexHistory/{days}/H")
    append_history(hist)
    out = {"zaman": datetime.now(timezone.utc).isoformat(timespec="seconds"), "TI": now["TI"], "TI_An": now.get("TI_An"), "TI_Av": now.get("TI_Av"),
           "son24": [[x["TrafficIndexDate"][:16], x["TrafficIndex"]] for x in hist][:24],
           "kaynak": "İBB Açık Veri Portalı, Trafik İndeks Değeri Web Servisi (İBB Açık Veri Lisansı)"}
    (K / "canli.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print(out["zaman"], "TI", out["TI"], "An", out["TI_An"], "Av", out["TI_Av"], "| history rows", len(hist))


if __name__ == "__main__":
    main()
