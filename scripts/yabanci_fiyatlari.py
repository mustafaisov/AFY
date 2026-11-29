"""İzleme listesindeki yabancı hisselerin günlük kapanış fiyatlarını (Yahoo Finance) prices/yabanci.json'a yazar.
Böylece programda Alpha Vantage anahtarı ve günlük 25 istek sınırı olmadan fiyat gelir. Kişisel veri içermez."""
import datetime as dt, json, pathlib
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent.parent
LISTS = ROOT / "prices" / "izleme.json"
EXTRA = ROOT / "prices" / "semboller.txt"
OUT = ROOT / "prices" / "yabanci.json"

def symbols():
    out = []
    d = json.loads(LISTS.read_text(encoding="utf-8"))
    for L in d.get("lists", []):
        for s in L.get("stocks", []):
            if s.get("currency") == "TRY": continue
            y = s.get("yahoo") or s["symbol"]
            if y not in out: out.append(y)
    if EXTRA.exists():
        for line in EXTRA.read_text(encoding="utf-8").splitlines():
            line = line.split("#")[0].strip()
            if line and not line.endswith(".IS") and line not in out: out.append(line)
    return out

def main():
    syms = symbols()
    old = json.loads(OUT.read_text(encoding="utf-8")).get("stocks", {}) if OUT.exists() else {}
    df = yf.download(syms, period="7d", interval="1d", group_by="ticker", progress=False, threads=True, auto_adjust=False)
    res = dict(old)
    for s in syms:
        try:
            c = df[s]["Close"].dropna()
            if len(c):
                p = float(c.iloc[-1]); prev = float(c.iloc[-2]) if len(c) > 1 else p
                res[s] = {"p": round(p, 4), "c": round((p / prev - 1) * 100, 2) if prev else 0, "d": str(c.index[-1].date())}
        except Exception:
            pass
    for s in syms:   # toplu indirmede eksik kalanları tek tek dene
        if s in res and res[s].get("d") and s in df.columns.get_level_values(0) and len(df[s]["Close"].dropna()): continue
        try:
            c = yf.Ticker(s).history(period="7d")["Close"].dropna()
            if len(c):
                p = float(c.iloc[-1]); prev = float(c.iloc[-2]) if len(c) > 1 else p
                res[s] = {"p": round(p, 4), "c": round((p / prev - 1) * 100, 2) if prev else 0, "d": str(c.index[-1].date())}
        except Exception:
            pass
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    OUT.write_text(json.dumps({"updated": now.strftime("%Y-%m-%d %H:%M"), "stocks": dict(sorted(res.items()))}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(res), "yabancı hisse yazıldı")

if __name__ == "__main__":
    main()
