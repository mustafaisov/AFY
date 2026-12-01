"""TEFAS'taki tüm yatırım fonlarının (YAT) son fiyatlarını prices/tefas.json dosyasına yazar.

GitHub Actions tarafından iş günlerinde akşam çalıştırılır (bkz. .github/workflows/tefas-fonlari.yml).
Program (index.html) bu dosyayı okuyarak Varlıklar'daki "Yatırım fonu" kayıtlarının fiyatını günceller
ve fon kodu/adıyla aramayı sağlar. Kişisel veri içermez.
"""
import datetime as dt
import json
import pathlib
import sys

from tefas import Crawler

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "prices" / "tefas.json"


def to_float(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return 0.0


URL = "https://www.tefas.gov.tr/api/DB/BindHistoryInfo"


def fetch_raw(day):
    """TEFAS'ın kendi tablosunun kullandığı uç nokta; sayfalama ile tüm fonlar."""
    import urllib.parse, urllib.request
    rows, start, total = [], 0, None
    ds = day.strftime("%d.%m.%Y")
    while total is None or start < total:
        body = urllib.parse.urlencode({"fontip": "YAT", "sfontur": "", "fonkod": "", "fongrup": "", "bastarih": ds, "bittarih": ds,
                                       "fonturkod": "", "fonunvantip": "", "strperiod": "1,1,1,1,1,1,1", "islemdurum": "1",
                                       "draw": "1", "start": str(start), "length": "500"}).encode()
        req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                                     "X-Requested-With": "XMLHttpRequest", "User-Agent": "Mozilla/5.0",
                                     "Origin": "https://www.tefas.gov.tr", "Referer": "https://www.tefas.gov.tr/TarihselVeriler.aspx"})
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.load(r)
        data = d.get("data") or []
        total = int(d.get("recordsTotal") or len(data))
        print(ds, "toplam", total, "bu sayfa", len(data), "start", start)
        if not data:
            break
        rows += data; start += len(data)
        if len(data) < 50 and start < total and len(rows) == start:   # sayfa boyutu sunucuda sabitse devam
            pass
    import pandas as pd
    if not rows:
        return None
    df = pd.DataFrame(rows).rename(columns={"FONKODU": "code", "FIYAT": "price", "FONUNVAN": "title", "TARIH": "date"})
    df["date"] = pd.to_datetime(df["date"].astype("int64"), unit="ms").dt.date.astype(str)
    return df[["code", "date", "price", "title"]]


def fetch_day(cr, day):
    try:
        df = fetch_raw(day)
        if df is not None and len(df) > 60:
            return df
    except Exception as e:
        print("doğrudan istek hatası:", e, file=sys.stderr)
    df = cr.fetch(start=day.isoformat(), end=day.isoformat(), kind="YAT", columns=["code", "date", "price", "title"])
    return df if df is not None and not df.empty else None


def main():
    cr = Crawler()
    days, d = [], dt.date.today()
    while len(days) < 2 and d > dt.date.today() - dt.timedelta(days=12):   # son iki işlem günü
        if d.weekday() < 5:
            try:
                df = fetch_day(cr, d)
                if df is not None:
                    days.append(df); print(d, len(df), "satır")
            except Exception as e:
                print(d, "hata:", e, file=sys.stderr)
        d -= dt.timedelta(days=1)
    if not days:
        print("TEFAS verisi alınamadı", file=sys.stderr)
        sys.exit(0 if OUT.exists() else 1)
    prev = {str(r["code"]).upper(): to_float(r["price"]) for _, r in days[1].iterrows()} if len(days) > 1 else {}
    funds = {}
    for _, r in days[0].iterrows():
        p = to_float(r["price"])
        if p <= 0:
            continue
        code = str(r["code"]).upper(); pv = prev.get(code) or p
        funds[code] = {"n": str(r.get("title", "") or ""), "p": round(p, 6),
                       "c": round((p / pv - 1) * 100, 2) if pv else 0, "d": str(r["date"])[:10]}
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    OUT.write_text(json.dumps({"updated": now.strftime("%Y-%m-%d %H:%M"), "count": len(funds), "funds": dict(sorted(funds.items()))},
                              ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(funds)} yatırım fonu yazıldı")


if __name__ == "__main__":
    main()
