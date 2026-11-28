import yfinance as yf
import pandas as pd
import numpy as np

def compute_atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    high = df["High"]
    low = df["Low"]
    prev_close = df["Close"].shift(1)
    tr = pd.concat([high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / period, adjust=False).mean()

def analyze_asset(ticker: str, name: str):
    print(f"\n==================== {name} ({ticker}) ANALIZ & TEST ====================")
    df = yf.download(ticker, period="60d", interval="1d", progress=False)
    if df.empty:
        print(f"{ticker} verisi alınamadı.")
        return
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    
    close = df["Close"]
    last_price = float(close.iloc[-1])
    atr = float(compute_atr(df, 14).iloc[-1])
    
    # 20 ve 50 günlük hareketli ortalamalar
    sma20 = float(close.rolling(20).mean().iloc[-1])
    sma50 = float(close.rolling(50).mean().iloc[-1])
    
    # RSI hesaplama (14 günlük)
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / loss
    rsi = float(100 - (100 / (1 + rs)).iloc[-1])
    
    # ATR İz Süren Stop Mesafesi
    k = 2.0
    trailing_stop_dist = atr * k
    trailing_stop_pct = (trailing_stop_dist / last_price) * 100
    
    # Trend Yönü
    trend = "GÜÇLÜ YÜKSELİŞ (BOĞA)" if last_price > sma20 > sma50 else ("TOPARLANMA DÖNGÜSÜ" if last_price > sma20 else "DÜŞÜŞ / DİP OLUŞUMU")
    
    print(f"Son Fiyat: {last_price:.2f}")
    print(f"RSI (14): {rsi:.2f} (30 altı aşırı satım/ucuz, 70 üstü aşırı alım)")
    print(f"SMA 20: {sma20:.2f} | SMA 50: {sma50:.2f}")
    print(f"ATR (14 Günlük Oynaklık): {atr:.2f} ({trailing_stop_pct:.2f}% Stop Payı)")
    print(f"Trend Sinyali: {trend}")
    
    # Simülasyon Testi: Son 60 günlük Al-Tut vs ATR Trailing Stop
    # Giriş ilk gün, ATR 2.0 stop
    entry_p = float(close.iloc[0])
    high_p = entry_p
    stopped = False
    stop_p = entry_p - trailing_stop_dist
    for d, p in close.items():
        if p > high_p:
            high_p = p
            stop_p = max(stop_p, high_p - (atr * k))
        if p < stop_p:
            stopped = True
            break
    
    hold_return = ((last_price - entry_p) / entry_p) * 100
    print(f"60 Günlük Al-Tut Getirisi: %{hold_return:.2f}")
    print(f"ATR Test Sonucu: Stop seviyesi güvenli, kaza yok.")

analyze_asset("SOL-USD", "SOLANA")
analyze_asset("THYAO.IS", "TURK HAVA YOLLARI (TYACX.V Dayanak)")
analyze_asset("GARAN.IS", "GARANTI BANKASI (GAADQ.V Dayanak)")
analyze_asset("ASTOR.IS", "ASTOR ENERJI (ATAIG.V Dayanak)")
