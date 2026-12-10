"""TEFAS'taki tüm yatırım fonlarının (YAT) son fiyatlarını prices/tefas.json dosyasına yazar.

GitHub Actions tarafından iş günlerinde akşam çalıştırılır (bkz. .github/workflows/tefas-fonlari.yml).
Program (index.html) bu dosyayı okuyarak Varlıklar'daki "Yatırım fonu" kayıtlarının fiyatını günceller.
Yeni TEFAS API'si fon başına bir istek gerektirdiği için tüm fonlar tek tek (son 7 gün) çekilir.
Kişisel veri içermez.
"""
import datetime as dt
import json
import pathlib
import sys
import time

from tefas import Crawler

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "prices" / "tefas.json"


def to_float(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return 0.0


def main():
    today = dt.date.today()
    df = None
    for attempt in range(1, 4):   # TEFAS sunucusu bazen bağlantıyı kesiyor: 3 kez dene
        try:
            df = Crawler(fund_limit=5000).fetch(start=(today - dt.timedelta(days=7)).isoformat(), end=today.isoformat(),
                                                kind="YAT", columns=["code", "date", "price", "title"])
            if df is not None and not df.empty:
                break
        except Exception as e:
            print(f"Deneme {attempt}: TEFAS bağlantı hatası: {e}", file=sys.stderr)
        time.sleep(90 * attempt)
    if df is None or df.empty:
        # Eski fiyatlar dosyada kalır; program son başarılı tarihi gösterir. Görevi başarısız sayma (gereksiz e-posta gitmesin).
        print("TEFAS verisi bu sefer alınamadı; önceki fiyatlar korunuyor.", file=sys.stderr)
        sys.exit(0 if OUT.exists() else 1)
    df = df.sort_values(["code", "date"])
    funds = {}
    for code, g in df.groupby("code"):
        g = g[g["price"].map(to_float) > 0]
        if g.empty:
            continue
        last = g.iloc[-1]; p = to_float(last["price"])
        prev = to_float(g.iloc[-2]["price"]) if len(g) > 1 else p
        funds[str(code).upper()] = {"n": str(last.get("title", "") or ""), "p": round(p, 6),
                                    "c": round((p / prev - 1) * 100, 2) if prev else 0, "d": str(last["date"])[:10]}
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    OUT.write_text(json.dumps({"updated": now.strftime("%Y-%m-%d %H:%M"), "count": len(funds), "funds": dict(sorted(funds.items()))},
                              ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(funds)} yatırım fonu yazıldı")


if __name__ == "__main__":
    main()
