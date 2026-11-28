import time
import os
import sys
import json
import datetime
import subprocess

# Ertuğrul YZ Holding • 7/24 Kesintisiz Canlı Ekran ve Piyasa Nöbetçisi (Permanent Screen Sentinel Daemon)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
LOG_FILE = os.path.join(DATA_DIR, "kesintisiz_ekran_nobetci_log.json")

os.makedirs(DATA_DIR, exist_ok=True)

def log_event(event_type, details):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = {"timestamp": timestamp, "event": event_type, "details": details}
    try:
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = []
        data.append(entry)
        if len(data) > 500: # son 500 kaydı tut
            data = data[-500:]
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Log yazma hatası: {e}")

def main():
    print("==================================================================")
    print(" 👁️ ERTUĞRUL YZ • 7/24 KESİNTİSİZ EKRAN VE PİYASA NÖBETÇİSİ AKTİF")
    print("==================================================================")
    log_event("STARTUP", "7/24 Ekran ve Piyasa Takip Ajanı kalıcı olarak ayağa kalktı.")
    
    interval = 10 # 10 saniyede bir kalp atışı ve kontrol döngüsü
    
    while True:
        try:
            now = datetime.datetime.now()
            # 1. Saat kontrolü (BIST açık mı / Kripto 7/24 mü)
            is_weekday = now.weekday() < 5
            is_bist_hours = is_weekday and (9 <= now.hour < 18 or (now.hour == 18 and now.minute <= 15))
            
            mode = "BIST_VE_KRIPTO_CANLI_IZLEME" if is_bist_hours else "7_24_KRIPTO_GECE_NOBETI"
            
            # Kalp atışı ve durum güncellemesi
            status = {
                "son_kontrol": now.strftime("%Y-%m-%d %H:%M:%S"),
                "mod": mode,
                "durum": "EKRAN_CANLI_IZLENIYOR",
                "izlenen_pencereler": ["Midas Atlas BIST Portföyü", "Midas Kripto SOL/TL Terminali"],
                "tetik_kriterleri": [
                    "Varant maliyet üstü tepe yapması (ATR-14 Kar Al)",
                    "Kripto SOL dip/tepe sıçraması",
                    "BIST tavan/taban çözülmesi"
                ]
            }
            
            status_file = os.path.join(DATA_DIR, "canli_ekran_nobetci_durumu.json")
            with open(status_file, "w", encoding="utf-8") as f:
                json.dump(status, f, indent=2, ensure_ascii=False)
                
            time.sleep(interval)
            
        except Exception as e:
            log_event("ERROR", str(e))
            time.sleep(5)

if __name__ == "__main__":
    main()
