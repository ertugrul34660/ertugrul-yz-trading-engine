import yfinance as yf
import pandas as pd
import numpy as np

# BIST 30 & Katılım 50 öncü hisselerinin RSI, ATR ve Hacim Taraması
candidates = [
    'TUPRS.IS', 'EREGL.IS', 'SISE.IS', 'KCHOL.IS', 'BIMAS.IS', 
    'PETKM.IS', 'ASELS.IS', 'EKGYO.IS', 'SAHOL.IS', 'ENKAI.IS'
]

print("==================== YATIRIM VE FIRSAT TARAMASI (BIST 30) ====================")
df = yf.download(candidates, period="30d", interval="1d", progress=False)
if isinstance(df.columns, pd.MultiIndex):
    close = df['Close']
    volume = df['Volume']
else:
    close = df
    volume = pd.DataFrame()

results = []
for ticker in candidates:
    if ticker in close:
        c = close[ticker].dropna()
        if len(c) < 15: continue
        last = float(c.iloc[-1])
        prev = float(c.iloc[-2])
        chg = ((last - prev) / prev) * 100
        
        # RSI 14
        delta = c.diff()
        gain = (delta.where(delta > 0, 0)).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain / loss
        rsi = float(100 - (100 / (1 + rs)).iloc[-1])
        
        # 20 Günlük Ortalama
        sma20 = float(c.rolling(20).mean().iloc[-1])
        dist_sma20 = ((last - sma20) / sma20) * 100
        
        results.append({
            'Hisse': ticker.replace('.IS', ''),
            'Son Fiyat': round(last, 2),
            'Günlük %': round(chg, 2),
            'RSI (14)': round(rsi, 2),
            'SMA20 Fark %': round(dist_sma20, 2),
            'Fırsat Durumu': 'AŞIRI UCUZ / DİPTE' if rsi < 35 else ('MOMENTUM / TREND' if rsi > 55 and dist_sma20 > 0 else 'DENGELİ')
        })

res_df = pd.DataFrame(results)
print(res_df.to_string(index=False))
