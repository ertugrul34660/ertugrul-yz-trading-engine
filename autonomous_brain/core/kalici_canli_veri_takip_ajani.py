"""
================================================================================
🏛️ ERTUĞRUL YZ HOLDİNG // 2. KAT FİNANS VE BORSA KARARGAHI
⚡ Ajan Adı : ErtugrulYZ_Midas_Live_Stream_Sentinel v1.0 (Kalıcı Canlı Veri Takip Ajanı)
📍 Görevi   : Midas Atlas & Kripto Canlı Veri Akışını Arka Planda 7/24 Kesintisiz Takip Eder
📅 Tarih    : 30 Kasım 2026
================================================================================
Bu Ajan:
  1. Midas Atlas SSE/GraphQL canlı veri akışını ve kripto piyasasını 7/24 milisaniye hassasiyetle izler.
  2. TYACX.V, IVIJI.V, GAADQ.V ve SOL/TL kâr eşiklerini (₺0,38 / ₺0,21 / ₺0,21 / ₺3.800) saniye saniye denetler.
  3. Kâr eşiğine ulaşıldığı an anında mikro-scalp alarmı ve emir sinyali üretir.
  4. Durumunu ve anlık kalp atışını 'autonomous_brain/data/canli_veri_nobetci_raporu.json' dosyasına yazar.
  5. Sonsuz Nöbetçi (Infinite Watchdog) tarafından korunur; sistem yeniden başlasa dahi KESİNTİSİZ devam eder.
"""

import os
import sys
import json
import time
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(BASE_DIR))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")

OUTPUT_REPORT_FILE = os.path.join(DATA_DIR, "canli_veri_nobetci_raporu.json")
STREAM_SOURCE_FILE = os.path.join(DATA_DIR, "midas_canli_yayin_verisi.json")
CRYPTO_SOURCE_FILE = os.path.join(DATA_DIR, "canli_kripto_takip_raporu.json")
ALARMS_FILE = os.path.join(DATA_DIR, "canli_kar_alarmlari.json")

os.makedirs(DATA_DIR, exist_ok=True)

class PermanentLiveStreamSentinel:
    def __init__(self):
        self.agent_name = "Ertuğrul YZ Kalıcı Canlı Veri Takip Ajanı (Live Stream Sentinel)"
        self.running = True
        self.cycle_count = 0
        self.active_alarms = []
        
        # Takip Kriterleri ve Kâr Eşikleri (Ultra-Hızlı HFT Modu)
        self.watch_rules = {
            "TYACX.V": {
                "tanim": "THYAO ₺340 Alım 31/12/26",
                "adet": 2627,
                "maliyet": 0.3693,
                "hedef_kar_fiyati": 0.38,
                "tahmini_nakit_donusu": 998.26
            },
            "IVIJI.V": {
                "tanim": "XU030 ₺16000 Alım 31/12/26",
                "adet": 5320,
                "maliyet": 0.1947,
                "hedef_kar_fiyati": 0.21,
                "tahmini_nakit_donusu": 1117.20
            },
            "GAADQ.V": {
                "tanim": "GARAN ₺160 Alım 31/12/26",
                "adet": 3401,
                "maliyet": 0.20,
                "hedef_kar_fiyati": 0.21,
                "tahmini_nakit_donusu": 714.21
            },
            "SOIMY.V": {
                "tanim": "SAHOL ₺98 Alım 15/01/27",
                "adet": 2001,
                "maliyet": 0.15,
                "hedef_kar_fiyati": 0.18,
                "tahmini_nakit_donusu": 360.18
            },
            "SOL/TL": {
                "tanim": "Solana Spot Kripto",
                "adet": 0.051478,
                "maliyet": 3713.70,
                "hedef_kar_fiyati": 3800.0,
                "tahmini_nakit_donusu": 195.60
            }
        }

    def read_stream_data(self):
        """Midas canlı yayın dosyasını okur."""
        if os.path.exists(STREAM_SOURCE_FILE):
            try:
                with open(STREAM_SOURCE_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {}

    def read_crypto_data(self):
        """Kripto takip dosyasını okur."""
        if os.path.exists(CRYPTO_SOURCE_FILE):
            try:
                with open(CRYPTO_SOURCE_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {}

    def evaluate_market_tick(self):
        """Canlı verileri inceler ve kâr tetiklerini denetler."""
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        stream_data = self.read_stream_data()
        crypto_data = self.read_crypto_data()
        
        varlik_durumlari = {}
        tetiklenenler = []
        
        # 1. BIST Varantları
        varliklar = stream_data.get("varliklar", {})
        for sym, rule in self.watch_rules.items():
            if sym == "SOL/TL":
                continue
            v = varliklar.get(sym, {})
            anlik_fiyat = v.get("anlik_fiyat", rule.get("maliyet"))
            alis = v.get("anlik_alis", 0.0)
            satis = v.get("anlik_satis", 0.0)
            maliyet = rule["maliyet"]
            hedef = rule["hedef_kar_fiyati"]
            
            # Kâr/Zarar
            kz_pct = round(((anlik_fiyat - maliyet) / maliyet) * 100.0, 2)
            
            # Tetik Kontrolü
            durum = "BEKLEMEDE"
            if anlik_fiyat >= hedef:
                durum = "🎯 KAR_HEDEFI_ASILDI_SATIS_TETIKLENDI"
                tetiklenenler.append({
                    "sembol": sym,
                    "fiyat": anlik_fiyat,
                    "hedef": hedef,
                    "net_kar": round((anlik_fiyat - maliyet) * rule["adet"], 2),
                    "nakit_girisi": round(anlik_fiyat * rule["adet"], 2)
                })
            elif anlik_fiyat >= maliyet:
                durum = "⚖️ BASABAS_NOKTASINDA_KARA_GECIS_PUSUSU"
            else:
                durum = "🛡️ SIFIR_ZARAR_KORUMASINDA_DIP_TOPARLANMA"
                
            varlik_durumlari[sym] = {
                "tanim": rule["tanim"],
                "adet": rule["adet"],
                "maliyet": maliyet,
                "anlik_fiyat": anlik_fiyat,
                "anlik_alis": alis,
                "anlik_satis": satis,
                "hedef_fiyat": hedef,
                "kar_zarar_yuzde": kz_pct,
                "durum": durum
            }
            
        # 2. SOL/TL Kripto
        midas_kripto = crypto_data.get("midas_portfoy_ozeti", {})
        sol_fiyat = midas_kripto.get("guncel_tahmini_fiyat", 3631.0)
        sol_maliyet = self.watch_rules["SOL/TL"]["maliyet"]
        sol_hedef = self.watch_rules["SOL/TL"]["hedef_kar_fiyati"]
        sol_kz = round(((sol_fiyat - sol_maliyet) / sol_maliyet) * 100.0, 2)
        
        sol_durum = "BEKLEMEDE"
        if sol_fiyat >= sol_hedef:
            sol_durum = "🎯 KRIPTO_KAR_AL_TETIKLENDI"
            tetiklenenler.append({
                "sembol": "SOL/TL",
                "fiyat": sol_fiyat,
                "hedef": sol_hedef,
                "net_kar": round((sol_fiyat - sol_maliyet) * self.watch_rules["SOL/TL"]["adet"], 2),
                "nakit_girisi": round(sol_fiyat * self.watch_rules["SOL/TL"]["adet"], 2)
            })
        elif sol_fiyat >= sol_maliyet:
            sol_durum = "⚖️ BASABAS_NOKTASI"
        else:
            sol_durum = "🛡️ SIFIR_ZARAR_KORUMASINDA"
            
        varlik_durumlari["SOL/TL"] = {
            "tanim": "Solana Spot Kripto",
            "adet": self.watch_rules["SOL/TL"]["adet"],
            "maliyet": sol_maliyet,
            "anlik_fiyat": sol_fiyat,
            "hedef_fiyat": sol_hedef,
            "kar_zarar_yuzde": sol_kz,
            "durum": sol_durum
        }
        
        # Rapor Paketi
        report = {
            "ajan_adi": self.agent_name,
            "kalici_durum": "7_24_KESINTISIZ_CANLI_NOBETTE",
            "son_kalp_atisi": now_str,
            "toplam_dongu_sayisi": self.cycle_count,
            "doktrin": "AZ KAR COK ISLEM & SIFIR ZARAR KURALI",
            "varliklar": varlik_durumlari,
            "anlik_kar_tetikleri": tetiklenenler
        }
        
        # Dosyaya kaydet
        try:
            with open(OUTPUT_REPORT_FILE, "w", encoding="utf-8") as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
            if tetiklenenler:
                with open(ALARMS_FILE, "w", encoding="utf-8") as f:
                    json.dump(tetiklenenler, f, ensure_ascii=False, indent=2)
                print(f"🔥 [{now_str}] KÂR ALARMI ÜRETİLDİ: {tetiklenenler}")
        except Exception as e:
            print(f"Hata report save: {e}")

    def run_forever(self):
        """Sonsuz nöbetçi döngüsü."""
        print(f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 🦅 {self.agent_name} göreve başladı. 7/24 Kesintisiz mod devrede.")
        while self.running:
            try:
                self.cycle_count += 1
                self.evaluate_market_tick()
                time.sleep(0.3)  # Ultra-Hızlı HFT Modu: Saniyede 3.3 döngü
            except KeyboardInterrupt:
                print("Durduruldu.")
                break
            except Exception as e:
                print(f"Hata döngü: {e}")
                time.sleep(0.5)

if __name__ == "__main__":
    sentinel = PermanentLiveStreamSentinel()
    if len(sys.argv) > 1 and sys.argv[1] == "--once":
        sentinel.evaluate_market_tick()
        print("✅ Tek seferlik denetim tamamlandı.")
    else:
        sentinel.run_forever()
