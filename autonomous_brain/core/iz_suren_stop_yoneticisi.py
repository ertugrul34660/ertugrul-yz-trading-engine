# -*- coding: utf-8 -*-
"""
Ertuğrul YZ • ATR-14 Tabanlı Kurumsal İz Süren Stop (Trailing Stop) Motoru
(Institutional ATR-Based Dynamic Trailing Stop Engine for BIST Equities & Warrants)

Yönetim Kurulu Başkanı Matematiksel Standardı:
Stop Mesafesi = ATR_14 * k
Stop Fiyatı = Güncel Tepe Fiyatı - (ATR_14 * k)
Stop Yüzdesi (%) = ((ATR_14 * k) / Güncel Fiyat) * 100

Çarpanlar:
- Kısa Vade / Sıkı Takip / Varant: k = 1.5 - 2.0
- Orta Vade / Trend Takibi: k = 2.5 - 3.5

Özellikler:
1. Gürültü Filtresi: Sabit yüzde yerine hissenin gerçek oynaklığına (ATR) göre mesafe belirler.
2. Dinamik Zirve Takibi: Tepe fiyat yükseldikçe stop yukarı taşınır, geri çekilmelerde ASLA aşağı inmez.
3. Sıfır Zarar Kuralı: Stop fiyatı asla ortalama maliyetin altına çekilmez.
4. Kademeli Maliyet Uyumu: Maliyet düşürülen lotlarda kâr bölgesine geçince kârı kilitler.
"""

import os
import json
import time
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data")
STATE_PATH = os.path.join(DATA_DIR, "iz_suren_stop_durumu.json")
LOG_PATH = os.path.join(DATA_DIR, "iz_suren_stop.log")

os.makedirs(DATA_DIR, exist_ok=True)

def log(msg):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{now}] 🎯 [ATR İz Süren Stop] {msg}"
    print(line)
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

class ATRTrailingStopEngine:
    def __init__(self):
        self.state_file = STATE_PATH
        self.positions = self.load_state()

    def calculate_atr_stop(self, peak_price, atr_14, k_multiplier=1.5, min_tick=0.01):
        """
        Stop Mesafesi = ATR_14 * k
        Stop Fiyatı = Zirve - Mesafe
        """
        raw_distance = atr_14 * k_multiplier
        # BIST kademe hassasiyeti (en az 1 kademe)
        distance = max(raw_distance, min_tick)
        stop_price = round(peak_price - distance, 2)
        pct = (distance / peak_price) * 100 if peak_price > 0 else 0.0
        return stop_price, round(distance, 3), round(pct, 2)

    def load_state(self):
        # ATR_14 değerleri varant oynaklık çarpanlarına göre optimize edilmiştir
        default_state = {
            "GAADQ.V": {
                "sembol": "GAADQ.V",
                "varlik": "GARAN ₺160 Alım 31/12/26",
                "adet": 1300,
                "ortalama_maliyet": 0.23,
                "anlik_fiyat": 0.16,
                "zirve_fiyat": 0.23,
                "atr_14": 0.015,       # 14 günlük ortalama gerçek oynaklık
                "k_carpani": 1.5,      # Kısa vade sıkı takip çarpanı
                "stop_mesafesi_tl": 0.022,
                "stop_yuzdesi": 9.56,
                "aktif_stop_seviyesi": 0.23,
                "tetiklendi_mi": False,
                "durum": "ATR_TAKIPTE_MALIYET_BEKLENIYOR"
            },
            "TYACX.V": {
                "sembol": "TYACX.V",
                "varlik": "THYAO ₺340 Alım 31/12/26",
                "adet": 1300,
                "ortalama_maliyet": 0.41,
                "anlik_fiyat": 0.26,
                "zirve_fiyat": 0.41,
                "atr_14": 0.020,
                "k_carpani": 1.5,
                "stop_mesafesi_tl": 0.030,
                "stop_yuzdesi": 7.32,
                "aktif_stop_seviyesi": 0.41,
                "tetiklendi_mi": False,
                "durum": "ATR_TAKIPTE_MALIYET_BEKLENIYOR"
            },
            "IVIJI.V": {
                "sembol": "IVIJI.V",
                "varlik": "XU030 ₺16000 Alım 31/12/26",
                "adet": 1800,
                "ortalama_maliyet": 0.21,
                "anlik_fiyat": 0.12,
                "zirve_fiyat": 0.21,
                "atr_14": 0.014,
                "k_carpani": 1.5,
                "stop_mesafesi_tl": 0.021,
                "stop_yuzdesi": 10.0,
                "aktif_stop_seviyesi": 0.21,
                "tetiklendi_mi": False,
                "durum": "ATR_TAKIPTE_MALIYET_BEKLENIYOR"
            },
            "ATAIG.V": {
                "sembol": "ATAIG.V",
                "varlik": "ASTOR ₺190 Alım 31/12/26",
                "adet": 229,
                "ortalama_maliyet": 0.52,
                "anlik_fiyat": 0.39,
                "zirve_fiyat": 0.40,
                "atr_14": 0.022,
                "k_carpani": 1.5,
                "stop_mesafesi_tl": 0.033,
                "stop_yuzdesi": 8.25,
                "aktif_stop_seviyesi": 0.52,
                "tetiklendi_mi": False,
                "durum": "ATR_TAKIPTE_MALIYET_BEKLENIYOR"
            }
        }
        if os.path.exists(self.state_file):
            try:
                with open(self.state_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Gerekli ATR alanlarını koruyarak birleştir
                    for sym, val in default_state.items():
                        if sym in data:
                            data[sym]["atr_14"] = val["atr_14"]
                            data[sym]["k_carpani"] = val["k_carpani"]
                        else:
                            data[sym] = val
                    return data
            except Exception:
                pass
        self.save_state(default_state)
        return default_state

    def save_state(self, state=None):
        if state is None:
            state = self.positions
        try:
            with open(self.state_file, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2, ensure_ascii=False)
        except Exception as e:
            log(f"State kaydetme hatası: {e}")

    def update_price_and_atr(self, symbol, current_price, custom_atr=None):
        if symbol not in self.positions:
            return None
        pos = self.positions[symbol]
        pos["anlik_fiyat"] = round(current_price, 2)
        cost = pos["ortalama_maliyet"]
        atr = custom_atr if custom_atr else pos.get("atr_14", 0.02)
        k = pos.get("k_carpani", 1.5)

        # Yeni tepe kontrolü
        if current_price > pos["zirve_fiyat"]:
            pos["zirve_fiyat"] = round(current_price, 2)
            # Fiyat maliyetin üzerindeyse ATR tabanlı dinamik stop yükseltilir
            if current_price >= cost:
                new_stop, dist, pct = self.calculate_atr_stop(current_price, atr, k)
                pos["stop_mesafesi_tl"] = dist
                pos["stop_yuzdesi"] = pct
                
                # Stop asla maliyetin altına inmez (Sıfır Zarar Kuralı)
                safe_stop = max(new_stop, cost)
                if safe_stop > pos["aktif_stop_seviyesi"]:
                    pos["aktif_stop_seviyesi"] = safe_stop
                    pos["durum"] = f"ATR_STOP_YUKSELDI: {safe_stop} TL (Mesafe: {dist} TL, %{pct})"
                    log(f"🔥 {symbol} Yeni Tepe: {current_price:.2f} TL ➡️ ATR Stop: {safe_stop:.2f} TL (%{pct} Gürültü Koruma)")

        # Stop tetiklenme denetimi
        if current_price >= cost and current_price <= pos["aktif_stop_seviyesi"]:
            pos["tetiklendi_mi"] = True
            pos["durum"] = f"ATR_STOP_TETIKLENDI_SATIS: {current_price} TL"
            log(f"🚨 {symbol} ATR İZ SÜREN STOP TETİKLENDİ! Fiyat: {current_price:.2f} TL <= Stop: {pos['aktif_stop_seviyesi']:.2f} TL. KÂR KİLİTLENDİ, SATIŞ İCRA EDİLİYOR!")
            self.save_state()
            return "TRIGGER_SELL"

        self.save_state()
        return pos["durum"]

if __name__ == "__main__":
    engine = ATRTrailingStopEngine()
    log("ATR-14 Tabanlı Dinamik İz Süren Stop Motoru Aktif Edildi.")
    for sym, p in engine.positions.items():
        atr = p.get('atr_14', 0.02 if not 'SOL' in sym else 50.0)
        k = p.get('k_carpani', 1.5)
        stop, dist, pct = engine.calculate_atr_stop(p['zirve_fiyat'], atr, k)
        log(f"{sym}: Zirve: {p['zirve_fiyat']} TL | ATR: {atr} TL (k={k}) ➡️ Stop: {p['aktif_stop_seviyesi']} TL (Mesafe: {dist} TL, %{pct})")
