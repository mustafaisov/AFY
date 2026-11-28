"""Borsa İstanbul'daki tüm hisselerin son fiyatlarını prices/bist.json dosyasına yazar.

GitHub Actions tarafından iş günlerinde çalıştırılır (bkz. .github/workflows/bist-fiyatlari.yml).
Program (index.html) bu dosyayı aynı adresten okur: BIST hisseleri için API anahtarı gerekmez,
sembol aramasında da bu liste kullanılır. Kişisel veri içermez.
Kaynak: TradingView tarama servisi (tek istekte tüm BIST). Olmazsa önceki listedeki
semboller Yahoo Finance'tan (yfinance) güncellenir.
"""
import datetime as dt
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "prices" / "bist.json"
TV_URL = "https://scanner.tradingview.com/turkey/scan"


def from_tradingview():
    body = {
        "filter": [{"left": "exchange", "operation": "equal", "right": "BIST"},
                   {"left": "type", "operation": "in_range", "right": ["stock", "dr", "fund"]}],
        "options": {"lang": "tr"},
        "columns": ["name", "description", "close", "change", "currency", "type"],
        "range": [0, 2000],
    }
    req = urllib.request.Request(TV_URL, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    out = {}
    for row in data.get("data", []):
        name, desc, close, change, cur, typ = row["d"]
        if not name or not close:
            continue
        out[str(name).upper()] = {"n": desc or name, "p": round(float(close), 4),
                                  "c": round(float(change or 0), 2), "cur": cur or "TRY", "t": typ}
    return out


def from_yahoo(symbols):
    import yfinance as yf  # yalnızca yedek yolda gerekir
    out = {}
    if not symbols:
        return out
    df = yf.download([s + ".IS" for s in symbols], period="5d", interval="1d",
                     group_by="ticker", progress=False, threads=True)
    for s in symbols:
        try:
            closes = df[s + ".IS"]["Close"].dropna()
            if len(closes):
                p = float(closes.iloc[-1]); prev = float(closes.iloc[-2]) if len(closes) > 1 else p
                out[s] = {"p": round(p, 4), "c": round((p / prev - 1) * 100, 2) if prev else 0}
        except Exception:
            pass
    return out


def main():
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    stocks, source, errors = {}, "", []
    try:
        stocks = from_tradingview(); source = "tradingview"
    except Exception as e:
        errors.append(f"tradingview: {e}")
    if len(stocks) < 100:
        prev = old.get("stocks", {})
        try:
            yh = from_yahoo(sorted(prev))
            stocks = {k: {**prev[k], **v} for k, v in yh.items()}; source = "yahoo"
        except Exception as e:
            errors.append(f"yahoo: {e}")
    if len(stocks) < 50:
        print("Yeterli fiyat alınamadı:", errors, file=sys.stderr)
        sys.exit(1 if not old else 0)
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    res = {"updated": now.strftime("%Y-%m-%d %H:%M"), "source": source, "count": len(stocks),
           "stocks": dict(sorted(stocks.items())), "errors": errors}
    OUT.write_text(json.dumps(res, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(stocks)} BIST hissesi yazıldı ({source}).")


if __name__ == "__main__":
    main()
