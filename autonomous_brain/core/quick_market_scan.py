import yfinance as yf
import pandas as pd

tickers = ['XU100.IS', 'THYAO.IS', 'GARAN.IS', 'ASTOR.IS', 'USDTRY=X']
try:
    df = yf.download(tickers, period='5d', interval='1d', progress=False)
    if 'Close' in df:
        close_df = df['Close']
        print("SON KAPANISLAR / ANLIK:")
        print(close_df.tail(2).to_string())
except Exception as e:
    print(f"Hata: {e}")
