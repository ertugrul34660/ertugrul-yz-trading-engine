import yfinance as yf
import pandas as pd

crypto_tickers = ['BTC-USD', 'ETH-USD', 'SOL-USD', 'AVAX-USD']
try:
    df = yf.download(crypto_tickers, period='2d', interval='1h', progress=False)
    if 'Close' in df:
        close_df = df['Close']
        print("KRIPTO ANLIK FIYATLAR:")
        print(close_df.tail(1).to_string())
except Exception as e:
    print(f"Hata: {e}")
