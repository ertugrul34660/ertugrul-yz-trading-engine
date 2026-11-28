import yfinance as yf
import pandas as pd

# BIST 30 en ucuz ve primsiz hisseleri tara
scan_tickers = ['EREGL.IS', 'KCHOL.IS', 'SAHOL.IS', 'BIMAS.IS', 'AKBNK.IS', 'TUPRS.IS']
df = yf.download(scan_tickers, period="5d", interval="1d", progress=False)['Close']
changes = ((df.iloc[-1] - df.iloc[-2]) / df.iloc[-2]) * 100
print("BIST HISSE GÜNLÜK DEĞİŞİMLER:")
print(changes.sort_values())
