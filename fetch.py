import json, datetime as dt
import yfinance as yf

SYMBOLS = {
 "005930.KS":"삼성전자","000660.KS":"SK하이닉스","373220.KS":"LG에너지솔루션",
 "005380.KS":"현대차","035420.KS":"NAVER","035720.KS":"카카오",
 "AAPL":"애플","MSFT":"마이크로소프트","NVDA":"엔비디아",
 "GOOGL":"알파벳","AMZN":"아마존","TSLA":"테슬라"}
MACRO = {"^VIX":"VIX","KRW=X":"원/달러","^TNX":"미 10년물 금리"}

def rows(t):
    h = yf.Ticker(t).history(period="5y", auto_adjust=True).dropna(subset=["Close"])
    return [[d.strftime("%Y-%m-%d"), *[round(float(r[k]),2) for k in ("Open","High","Low","Close","Volume")]]
            for d,r in h.iterrows()]

out = {"updated": dt.datetime.now(dt.timezone.utc).isoformat(), "stocks": {}, "macro": {}}
for t,n in SYMBOLS.items():
    r = rows(t)
    if not r: raise SystemExit(f"no data: {t}")
    out["stocks"][t] = {"name": n, "rows": r}
for t,n in MACRO.items():
    r = rows(t)
    if len(r) > 1: out["macro"][n] = [r[-2][4], r[-1][4]]
json.dump(out, open("data.json","w"), ensure_ascii=False, separators=(",",":"))
