"""
================================================================================
🏛️ ERTUĞRUL YZ HOLDİNG // ULTRA-HIZLI EMİR VE TETİKLEME YÖNETİCİSİ (HFT DISPATCHER)
⚡ Modül Adı: HizliEmirTetikleyici v1.0
📍 Kategori : 03-Finans-Borsa-ve-Ticaret // ertugrul-yz-alsat-botu
📅 Tarih    : 30 Kasım 2026
================================================================================
Hedef fiyatlara ulaşıldığı anda milisaniyeler içinde tek adımda doğrudan satış
veya alış emrini iletmek için önceden hazırlanmış emir şablonları ve doğrudan tetikleyici.
"""

import os
import sys
import json
import datetime

# Önceden Hazırlanmış Satış Emri Şablonları (Zero-Latency Ready)
PRESTAGED_SELL_TARGETS = {
    "TYACX.V": {
        "tanim": "THYAO ₺340 Alım 31/12/26",
        "adet": 2627,
        "hedef_satis_fiyati": 0.38,
        "islem": "Limit Satış",
        "tahmini_nakit_girisi": 998.26
    },
    "IVIJI.V": {
        "tanim": "XU030 ₺16000 Alım 31/12/26",
        "adet": 5320,
        "hedef_satis_fiyati": 0.21,
        "islem": "Limit Satış",
        "tahmini_nakit_girisi": 1117.20
    },
    "GAADQ.V": {
        "tanim": "GARAN ₺160 Alım 31/12/26",
        "adet": 3401,
        "hedef_satis_fiyati": 0.21,
        "islem": "Limit Satış",
        "tahmini_nakit_girisi": 714.21
    },
    "SOIMY.V": {
        "tanim": "SAHOL ₺98 Alım 15/01/27",
        "adet": 2001,
        "hedef_satis_fiyati": 0.18,
        "islem": "Limit Satış",
        "tahmini_nakit_girisi": 360.18
    }
}

def get_prestaged_order(symbol):
    return PRESTAGED_SELL_TARGETS.get(symbol)

if __name__ == "__main__":
    print("⚡ [HFT Dispatcher] Hazırda Bekleyen Satış Şablonları:")
    for k, v in PRESTAGED_SELL_TARGETS.items():
        print(f"  - {k}: {v['adet']} Lot @ ₺{v['hedef_satis_fiyati']} ({v['tahmini_nakit_girisi']} TL)")
