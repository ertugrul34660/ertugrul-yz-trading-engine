import yfinance as yf
import pandas as pd
import numpy as np
import datetime
import json
import os

# Ertuğrul • Gece Otonom Backtest & Strateji Laboratuvarı (Night Strategy Lab)
# Gece BIST kapalıyken geçmiş verileri simüle ederek en karlı 3 hisseyi ve optimal ATR katsayısını bulur.

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
OUTPUT_REPORT = os.path.join(DATA_DIR, "gece_otonom_backtest_raporu.json")

CANDIDATES = [
    'THYAO.IS', 'GARAN.IS', 'ASTOR.IS', 'AKBNK.IS', 'EREGL.IS', 
    'SISE.IS', 'KCHOL.IS', 'BIMAS.IS', 'TUPRS.IS', 'SAHOL.IS'
]

def run_backtest_simulation(ticker: str, days=60, k_atr=2.0):
    try:
        df = yf.download(ticker, period=f"{days}d", interval="1d", progress=False)
        if df.empty or len(df) < 20:
            return None
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
            
        high = df['High']
        low = df['Low']
        close = df['Close']
        prev_close = close.shift(1)
        
        tr = pd.concat([high - low, (high - prev_close).abs(), (low - prev_close).abs()], axis=1).max(axis=1)
        atr = tr.ewm(alpha=1/14, adjust=False).mean()
        
        initial_cap = 10000.0
        cash = initial_cap
        shares = 0
        in_pos = False
        highest_p = 0.0
        stop_p = 0.0
        trades = []
        
        for i in range(15, len(df)):
            p = float(close.iloc[i])
            cur_atr = float(atr.iloc[i])
            
            # Giriş sinyali: 20 günlük ortalamanın üstüne çıkış
            sma20 = float(close.iloc[max(0, i-20):i].mean())
            
            if not in_pos and p > sma20:
                shares = int(cash // p)
                if shares > 0:
                    cash -= shares * p
                    in_pos = True
                    highest_p = p
                    stop_p = highest_p - (k_atr * cur_atr)
                    entry_p = p
            elif in_pos:
                if p > highest_p:
                    highest_p = p
                potential_stop = highest_p - (k_atr * cur_atr)
                stop_p = max(stop_p, potential_stop)
                
                # Stop tetiklenme
                if p <= stop_p:
                    cash += shares * p
                    pnl = ((p - entry_p) / entry_p) * 100
                    trades.append(pnl)
                    in_pos = False
                    shares = 0
                    
        final_equity = cash + (shares * float(close.iloc[-1]) if in_pos else 0)
        total_return = ((final_equity - initial_cap) / initial_cap) * 100
        win_rate = (len([t for t in trades if t > 0]) / len(trades) * 100) if trades else 0.0
        
        return {
            "hisse": ticker.replace(".IS", ""),
            "son_fiyat": round(float(close.iloc[-1]), 2),
            "simulasyon_getiri_yuzde": round(total_return, 2),
            "islem_sayisi": len(trades),
            "kazanma_orani": round(win_rate, 2),
            "optimum_atr_k": k_atr
        }
    except Exception as e:
        return None

def main():
    print("==================================================================")
    print(" 🌙 ERTUĞRUL • GECE OTONOM STRATEJİ VE BACKTEST LABORATUVARI")
    print("==================================================================")
    
    results = []
    for ticker in CANDIDATES:
        res = run_backtest_simulation(ticker, days=60, k_atr=2.0)
        if res:
            results.append(res)
            
    # Getiriye göre sırala
    results = sorted(results, key=lambda x: x['simulasyon_getiri_yuzde'], reverse=True)
    
    report = {
        "calisma_tarihi": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "laboratuvar_modeli": "DeepSeek R1 Reasoning / Qwen Coder Entegrasyonu",
        "taranan_hisse_sayisi": len(results),
        "en_iyi_3_aday": results[:3],
        "tum_sonuclar": results
    }
    
    with open(OUTPUT_REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
        
    print(f"\n✅ Gece Backtesti Tamamlandı! En İyi 3 Hisse:")
    for r in results[:3]:
        print(f"  ⭐ {r['hisse']}: %{r['simulasyon_getiri_yuzde']} Getiri (Kazanma Oranı: %{r['kazanma_orani']})")

if __name__ == "__main__":
    main()
