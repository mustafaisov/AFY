"""İzleme listesindeki hisselerin temel verilerini (Yahoo Finance / yfinance) prices/temel.json'a yazar.
Adil değer hesabında ve aylık araştırma raporunda kullanılır. Kişisel veri içermez."""
import datetime as dt, json, pathlib, time
import yfinance as yf

ROOT = pathlib.Path(__file__).resolve().parent.parent
LISTS = ROOT / "prices" / "izleme.json"
EXTRA = ROOT / "prices" / "semboller.txt"
OUT = ROOT / "prices" / "temel.json"
FIELDS = ["shortName","currency","financialCurrency","sector","industry","marketCap","currentPrice","previousClose",
  "trailingEps","forwardEps","trailingPE","forwardPE","dividendRate","dividendYield","trailingAnnualDividendRate","fiveYearAvgDividendYield","payoutRatio",
  "revenueGrowth","earningsGrowth","totalRevenue","grossMargins","operatingMargins","profitMargins","ebitda","freeCashflow","operatingCashflow",
  "totalCash","totalDebt","sharesOutstanding","bookValue","priceToBook","returnOnEquity","beta","fiftyTwoWeekLow","fiftyTwoWeekHigh",
  "targetMeanPrice","targetMedianPrice","targetLowPrice","targetHighPrice","numberOfAnalystOpinions","recommendationKey",
  "heldPercentInsiders","heldPercentInstitutions","enterpriseValue","enterpriseToRevenue","enterpriseToEbitda"]

def symbols():
    d = json.loads(LISTS.read_text(encoding="utf-8"))
    out = []
    for L in d.get("lists", []):
        for s in L.get("stocks", []):
            y = s.get("yahoo") or (s["symbol"] + ".IS" if s.get("currency") == "TRY" else s["symbol"])
            if y not in out: out.append(y)
    if EXTRA.exists():
        for line in EXTRA.read_text(encoding="utf-8").splitlines():
            line = line.split("#")[0].strip()
            if line and line not in out: out.append(line)
    return out

def main():
    res = {}
    for y in symbols():
        for attempt in range(3):
            try:
                t = yf.Ticker(y); info = t.info or {}
                r = {k: info.get(k) for k in FIELDS if info.get(k) is not None}
                try:
                    est = t.earnings_estimate
                    if est is not None and len(est): r["epsEst"] = {str(i): float(est.loc[i, "avg"]) for i in est.index if est.loc[i, "avg"] == est.loc[i, "avg"]}
                except Exception: pass
                try:
                    rev = t.revenue_estimate
                    if rev is not None and len(rev): r["revEst"] = {str(i): float(rev.loc[i, "avg"]) for i in rev.index if rev.loc[i, "avg"] == rev.loc[i, "avg"]}
                except Exception: pass
                res[y] = r; break
            except Exception as e:
                res[y] = {"error": str(e)[:200]}; time.sleep(3)
        time.sleep(0.7)
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
    OUT.write_text(json.dumps({"updated": now.strftime("%Y-%m-%d %H:%M"), "stocks": res}, ensure_ascii=False, separators=(",", ":"), default=str), encoding="utf-8")
    print(len(res), "hisse yazıldı")

if __name__ == "__main__":
    main()
