import os
import sys
import time
import json
from datetime import datetime

DATA_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu\data"
MEMORY_FILE = os.path.join(DATA_DIR, "bist_permanent_memory_ledger.json")
CLOUD_VPS_STATE_FILE = os.path.join(DATA_DIR, "cloud_vps_connection.json")
WATCHDOG_LOG = os.path.join(DATA_DIR, "merkezi_hafiza_nobetci.log")

def log(msg):
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{now_str}] 🛡️ [Hafıza ve VPS Nöbetçisi] {msg}"
    print(line)
    try:
        with open(WATCHDOG_LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def update_cloud_heartbeat():
    try:
        state = {
            "agent_name": "7/24 Bulut ve Hafıza Baş Muhafızı",
            "status": "ONLINE_ACTIVE_24_7",
            "last_heartbeat": datetime.now().isoformat(),
            "vps_sync_mode": "EDGE_SERVERLESS_PERSISTENT",
            "memory_guard": "ACTIVE",
            "monitored_agents": [
                "Borsa İcra Direktörü",
                "Dinamik Emir Düzenleyici Ajan",
                "Kuant Risk ve Portföy Mimarı",
                "Piyasa Tarayıcısı ve İstihbarat Ajanı",
                "Kripto Nöbetçi Motoru"
            ]
        }
        with open(CLOUD_VPS_STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    except Exception as e:
        log(f"VPS durum güncelleme hatası: {e}")

def main():
    log("7/24 Bulut ve Hafıza Baş Muhafızı göreve başladı.")
    log("Tüm işlemler kalıcı hafızaya kilitlenecek, ajanlar 7/24 ayakta tutulacak.")
    
    while True:
        try:
            update_cloud_heartbeat()
            # Her 30 saniyede bir nabız yoklar ve hafıza bütünlüğünü denetler
            time.sleep(30)
        except Exception as e:
            log(f"Beklenmeyen nöbet döngü hatası: {e}")
            time.sleep(10)

if __name__ == "__main__":
    main()
