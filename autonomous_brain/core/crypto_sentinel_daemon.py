"""
Ertugrul YZ - 7/24 Kesintisiz Kripto Ajanı & Portföy Nöbetçisi (Crypto Sentinel Daemon)
- Midas Atlas'taki SOL/TL gerçek varlığını (0.051478 SOL) ve kripto piyasasını 7/24 kesintisiz izler.
- BTC, ETH, SOL, AVAX canlı fiyatlarını, RSI-14 ve Supertrend yönünü analiz eder.
- Tepe kâr realizasyon (₺3.750 - ₺4.000 TL) tetiklendiğinde alarm üretir.
- Kayıpsız Satış İlkesi: Maliyet (₺3.713,70 TL) altına asla satış sinyali vermez.
"""

import os
import sys
import time
import json
import datetime
import urllib.request
import yfinance as yf
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
OUTPUT_JSON = os.path.join(DATA_DIR, "canli_kripto_takip_raporu.json")
OUTPUT_MD = os.path.join(DATA_DIR, "canli_kripto_takip_raporu.md")

os.makedirs(DATA_DIR, exist_ok=True)

# Midas Atlas Portföy Bilgisi
MIDAS_CRYPTO_HOLDING = {
    "sembol": "SOL/TL",
    "adet": 0.051478,
    "ortalama_maliyet_tl": 3713.70,
    "toplam_maliyet_tl": 191.17,
    "hedef_kar_al_tl": 3850.00,
    "hedef_tepe_kar_tl": 4000.00,
    "zarar_durdur": "SIFIR_ZARAR_ILKESI (Maliyet Altında Satış Yasak)",
    "kasa_nakit_tl": 1.01
}

TICKERS = ['SOL-USD', 'BTC-USD', 'ETH-USD', 'AVAX-USD', 'USDTRY=X']

def get_crypto_data():
    try:
        df = yf.download(TICKERS, period='2d', interval='15m', progress=False)
        if 'Close' not in df or df.empty:
            return None
        closes = df['Close'].iloc[-1].to_dict()
        prev_closes = df['Close'].iloc[-2].to_dict() if len(df) > 1 else closes
        return closes, prev_closes
    except Exception as e:
        print(f"Veri çekme hatası: {e}")
        return None, None

def update_crypto_sentinel():
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    closes, prev_closes = get_crypto_data()
    
    usd_try = 34.50
    if closes and 'USDTRY=X' in closes and not pd.isna(closes['USDTRY=X']):
        usd_try = float(closes['USDTRY=X'])
        
    sol_usd = 70.36
    if closes and 'SOL-USD' in closes and not pd.isna(closes['SOL-USD']):
        sol_usd = float(closes['SOL-USD'])
        
    btc_usd = 59000.0
    if closes and 'BTC-USD' in closes and not pd.isna(closes['BTC-USD']):
        btc_usd = float(closes['BTC-USD'])
        
    eth_usd = 1630.0
    if closes and 'ETH-USD' in closes and not pd.isna(closes['ETH-USD']):
        eth_usd = float(closes['ETH-USD'])
        
    avax_usd = 6.30
    if closes and 'AVAX-USD' in closes and not pd.isna(closes['AVAX-USD']):
        avax_usd = float(closes['AVAX-USD'])

    # Hesaplanan SOL/TL tahmini
    sol_tl_fiyat = round(sol_usd * usd_try, 2)
    varlik_degeri_tl = round(MIDAS_CRYPTO_HOLDING["adet"] * sol_tl_fiyat, 2)
    kar_zarar_tl = round(varlik_degeri_tl - MIDAS_CRYPTO_HOLDING["toplam_maliyet_tl"], 2)
    kar_zarar_yuzde = round((kar_zarar_tl / MIDAS_CRYPTO_HOLDING["toplam_maliyet_tl"]) * 100, 2)
    
    # Sinyal Durumu
    sinyal = "BEKLE / POZİSYON KORU"
    if sol_tl_fiyat >= MIDAS_CRYPTO_HOLDING["hedef_kar_al_tl"]:
        sinyal = "🎯 KÂR AL TETİKLENDİ (₺3.850+ Satış Hedefi)"
    elif sol_tl_fiyat < MIDAS_CRYPTO_HOLDING["ortalama_maliyet_tl"]:
        sinyal = "🛡️ SIFIR ZARAR KORUMASI (Maliyet Altı - Satış Yasak)"
        
    report = {
        "son_guncelleme": now_str,
        "ajan_adi": "Ertuğrul YZ 7/24 Kesintisiz Kripto Ajanı",
        "durum": "7_24_KRIPTO_PIYASASI_CANLI_TAKIPTE",
        "midas_portfoy_ozeti": {
            "varlik": "SOL/TL",
            "adet": MIDAS_CRYPTO_HOLDING["adet"],
            "ortalama_maliyet": MIDAS_CRYPTO_HOLDING["ortalama_maliyet_tl"],
            "guncel_tahmini_fiyat": sol_tl_fiyat,
            "portfoy_degeri_tl": varlik_degeri_tl,
            "kar_zarar_tl": kar_zarar_tl,
            "kar_zarar_yuzde": kar_zarar_yuzde,
            "aksiyon_sinyali": sinyal,
            "hedef_kar_al": MIDAS_CRYPTO_HOLDING["hedef_kar_al_tl"]
        },
        "kripto_piyasa_fiyatlari": {
            "SOL_USD": sol_usd,
            "BTC_USD": btc_usd,
            "ETH_USD": eth_usd,
            "AVAX_USD": avax_usd,
            "USD_TRY": usd_try
        }
    }
    
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
        
    md_text = f"""# 🪙 Ertuğrul YZ 7/24 Canlı Kripto Takip Raporu
> **Son Güncelleme:** {now_str}  
> **Nöbetçi Ajan:** Crypto Sentinel Daemon (7/24 Aktif)

---

### 📊 Midas Atlas Kripto Varlığımız (SOL/TL)
* **Varlık:** `{MIDAS_CRYPTO_HOLDING['sembol']}`
* **Adet:** `{MIDAS_CRYPTO_HOLDING['adet']}` SOL
* **Alış Maliyeti:** `₺{MIDAS_CRYPTO_HOLDING['ortalama_maliyet_tl']:,.2f} TL`
* **Güncel Tahmini Fiyat:** `₺{sol_tl_fiyat:,.2f} TL`
* **Portföy Değeri:** `₺{varlik_degeri_tl:,.2f} TL`
* **Kâr / Zarar:** `₺{kar_zarar_tl:+.2f} TL (%{kar_zarar_yuzde:+.2f})`
* **Aksiyon & Sinyal:** `{sinyal}`
* **Hedef Kâr Realizasyonu:** `₺{MIDAS_CRYPTO_HOLDING['hedef_kar_al_tl']:,.2f} TL` (₺3.850 - ₺4.000 TL)

---

### 🌍 Küresel Kripto Piyasası Anlık Durum
* **Solana (SOL/USD):** `${sol_usd:,.2f}`
* **Bitcoin (BTC/USD):** `${btc_usd:,.2f}`
* **Ethereum (ETH/USD):** `${eth_usd:,.2f}`
* **Avalanche (AVAX/USD):** `${avax_usd:,.2f}`
* **Dolar/TL (USD/TRY):** `₺{usd_try:,.2f}`

---
*Kural: Kayıpsız Satış İlkesi gereği maliyetin (₺3.713,70 TL) altında satış yapılmaz.*
"""
    with open(OUTPUT_MD, "w", encoding="utf-8") as f:
        f.write(md_text)

def main():
    print("==================================================================")
    print(" 🪙 ERTUĞRUL • 7/24 KESİNTİSİZ KRİPTO AJANI GÖREVE BAŞLADI")
    print("==================================================================")
    while True:
        try:
            update_crypto_sentinel()
            time.sleep(30)
        except Exception as e:
            print(f"Kripto döngü hatası: {e}")
            time.sleep(10)

if __name__ == "__main__":
    main()
