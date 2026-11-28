import numpy as np
import pandas as pd
import yfinance as yf
import datetime

class MultiTimeframeSupertrendATR:
    """
    Ertuğrul • Multi-Timeframe ATR-14 & Supertrend Füzyon Motoru
    Fiyatın anlık dalgalanmalarda erken stop olmasını engellemek için 
    5dk mikro gürültü ile 60dk/Günlük makro trendi birleştirir.
    """
    def __init__(self, atr_period=14, multiplier=2.0):
        self.atr_period = atr_period
        self.multiplier = multiplier

    def compute_atr(self, df: pd.DataFrame) -> pd.Series:
        high = df['High']
        low = df['Low']
        prev_close = df['Close'].shift(1)
        tr1 = high - low
        tr2 = (high - prev_close).abs()
        tr3 = (low - prev_close).abs()
        tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
        return tr.ewm(alpha=1/self.atr_period, adjust=False).mean()

    def compute_supertrend(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df['ATR'] = self.compute_atr(df)
        hl2 = (df['High'] + df['Low']) / 2
        df['UpperBand'] = hl2 + (self.multiplier * df['ATR'])
        df['LowerBand'] = hl2 - (self.multiplier * df['ATR'])
        
        supertrend = [True] * len(df) # True: Bullish/Yeşil, False: Bearish/Kırmızı
        final_upper = [0.0] * len(df)
        final_lower = [0.0] * len(df)
        
        for i in range(1, len(df)):
            curr_close = df['Close'].iloc[i]
            prev_close = df['Close'].iloc[i-1]
            curr_upper = df['UpperBand'].iloc[i]
            curr_lower = df['LowerBand'].iloc[i]
            prev_final_upper = final_upper[i-1]
            prev_final_lower = final_lower[i-1]
            
            # Lower band adjustment
            if curr_lower > prev_final_lower or prev_close < prev_final_lower:
                final_lower[i] = curr_lower
            else:
                final_lower[i] = prev_final_lower
                
            # Upper band adjustment
            if curr_upper < prev_final_upper or prev_close > prev_final_upper:
                final_upper[i] = curr_upper
            else:
                final_upper[i] = prev_final_upper
                
            # Trend direction
            if curr_close > prev_final_upper:
                supertrend[i] = True
            elif curr_close < prev_final_lower:
                supertrend[i] = False
            else:
                supertrend[i] = supertrend[i-1]
                
        df['Supertrend_Bullish'] = supertrend
        df['Supertrend_Stop'] = [final_lower[i] if supertrend[i] else final_upper[i] for i in range(len(df))]
        return df

    def evaluate_multi_timeframe(self, ticker: str):
        """Günlük ve 60 dakikalık barları harmanlayarak füzyon sinyali üretir."""
        try:
            df_daily = yf.download(ticker, period="30d", interval="1d", progress=False)
            df_hourly = yf.download(ticker, period="5d", interval="60m", progress=False)
            
            if df_daily.empty or df_hourly.empty:
                return None
                
            if isinstance(df_daily.columns, pd.MultiIndex):
                df_daily.columns = df_daily.columns.get_level_values(0)
            if isinstance(df_hourly.columns, pd.MultiIndex):
                df_hourly.columns = df_hourly.columns.get_level_values(0)

            st_daily = self.compute_supertrend(df_daily)
            st_hourly = self.compute_supertrend(df_hourly)
            
            daily_bullish = bool(st_daily['Supertrend_Bullish'].iloc[-1])
            hourly_bullish = bool(st_hourly['Supertrend_Bullish'].iloc[-1])
            curr_price = float(st_hourly['Close'].iloc[-1])
            hourly_stop = float(st_hourly['Supertrend_Stop'].iloc[-1])
            hourly_atr = float(st_hourly['ATR'].iloc[-1])
            
            # Füzyon Kararı:
            if daily_bullish and hourly_bullish:
                trend_status = "GÜÇLÜ BOĞA (KÂRI KOŞTUR - STOPU GENİŞLET)"
                stop_action = "MİNİMAL_GERİ_ÇEKİLME_TOLERANSI"
            elif daily_bullish and not hourly_bullish:
                trend_status = "MAKRO BOĞA / MİKRO DÜZELTME (DİP ALIM FIRSATI)"
                stop_action = "STOP_KORUMA_MODU"
            else:
                trend_status = "TEMKİNLİ / YATAY (SIKI ATR İZ SÜREN STOP)"
                stop_action = "SIKI_KÂR_KİLİTLEME"
                
            return {
                "ticker": ticker,
                "anlik_fiyat": round(curr_price, 2),
                "gunluk_supertrend": "BOĞA / YEŞİL" if daily_bullish else "AYI / KIRMIZI",
                "saatlik_supertrend": "BOĞA / YEŞİL" if hourly_bullish else "AYI / KIRMIZI",
                "dinamik_stop_seviyesi": round(hourly_stop, 2),
                "saatlik_atr": round(hourly_atr, 2),
                "trend_durumu": trend_status,
                "eylem_onerisi": stop_action
            }
        except Exception as e:
            return {"error": str(e)}

if __name__ == "__main__":
    engine = MultiTimeframeSupertrendATR(atr_period=14, multiplier=2.0)
    for t in ['THYAO.IS', 'GARAN.IS', 'ASTOR.IS', 'SOL-USD']:
        res = engine.evaluate_multi_timeframe(t)
        print(f"\n--- {t} Multi-Timeframe Analizi ---")
        for k, v in res.items():
            print(f"  {k}: {v}")
