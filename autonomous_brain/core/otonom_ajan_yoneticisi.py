# -*- coding: utf-8 -*-
"""
Ertuğrul YZ • Merkezi Otonom Ajan Yöneticisi ve Canlı Tutma Servisi (Watchdog Supervisor)
Tüm finans, borsa ve kripto ajanlarını hafızadan yükler, program açıldığında hepsini otomatik başlatır ve ayakta tutar.
"""

import os
import sys
import time
import json
import subprocess
from datetime import datetime

BASE_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu"
KRIPTO_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-kripto-botu"
DATA_DIR = os.path.join(BASE_DIR, "data")
MEMORY_FILE = os.path.join(DATA_DIR, "bist_permanent_memory_ledger.json")
SUPERVISOR_LOG = os.path.join(DATA_DIR, "otonom_ajan_yoneticisi.log")

PYTHON_EXE = sys.executable

AGENTS_CONFIG = [
    {
        "name": "7/24 Bulut ve Hafıza Baş Muhafızı",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "merkezi_hafiza_ve_vps_nobetcisi.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Kripto Nöbetçi Motoru (Port 8096)",
        "script": os.path.join(KRIPTO_DIR, "core", "crypto_engine.py"),
        "cwd": KRIPTO_DIR
    },
    {
        "name": "Borsa Al-Sat ve Karar Sunucusu (Port 5055)",
        "script": os.path.join(BASE_DIR, "core", "server.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Kuant Yatırım ve Fırsat Gözlemcisi",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "autonomous_24_7_investment_scout.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "BIST Sürekli Araştırma ve Emir Nöbetçisi",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "bist_continuous_research_and_order_sentinel.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Özel Portföy ve Hedef Takip Nöbetçisi (Ücretsiz Yerel AI)",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "ozel_varlik_ve_kademe_nobetcisi.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Kripto Fiyat Alarm Nöbetçisi",
        "script": os.path.join(KRIPTO_DIR, "tools", "price_alarm_watcher.py"),
        "cwd": KRIPTO_DIR
    },
    {
        "name": "Otonom İnternet ve Piyasa Yatırım Fırsatları Avcısı (7/24 Fırsat Bülteni)",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "otonom_internet_yatirim_avcisi.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Kendini Geliştiren Hisse Avcısı (Pekiştirmeli Öğrenme)",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "otonom_kendini_gelistiren_hisse_avcisi.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Otonom Otomatik Karar ve Hesap Direktörü (MCDM & Kelly Kriteri)",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "otonom_otomatik_karar_ve_hesap_direktoru.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Otonom Şimşek HFT ve Scalp Motoru v6.0",
        "script": os.path.join(BASE_DIR, "core", "lightning_order_orchestrator.py"),
        "cwd": BASE_DIR
    },
    {
        "name": "Tavan Yapacak Hisse Avcısı (Sabah Bülteni & Öğrenme)",
        "script": os.path.join(BASE_DIR, "autonomous_brain", "core", "tavan_yapacak_hisse_avcisi.py"),
        "cwd": BASE_DIR
    }
]

processes = {}

def log(msg):
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{now_str}] 🤖 [Ajan Yöneticisi] {msg}"
    print(line)
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(SUPERVISOR_LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            log(f"Kalıcı hafıza yüklendi: {len(data.get('geceye_devreden_acik_emirler', []))} açık emir, ₺{data.get('kasa_ve_bakiye', {}).get('serbest_nakit_tl', 0)} nakit.")
            return data
        except Exception as e:
            log(f"Hafıza okuma uyarısı: {e}")
    return {}

def start_agent(agent):
    name = agent["name"]
    script = agent["script"]
    cwd = agent["cwd"]
    
    if not os.path.exists(script):
        log(f"UYARI: Script bulunamadı: {script}")
        return None
        
    try:
        p = subprocess.Popen(
            [PYTHON_EXE, script],
            cwd=cwd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
        )
        processes[name] = {"process": p, "agent": agent, "started_at": datetime.now().isoformat()}
        log(f"✅ {name} başlatıldı (PID: {p.pid}).")
        return p
    except Exception as e:
        log(f"❌ {name} başlatılamadı: {e}")
        return None

def check_and_revive():
    for name, p_info in list(processes.items()):
        p = p_info["process"]
        ret = p.poll()
        if ret is not None:
            log(f"⚠️ {name} durmuş (Exit code: {ret}). Yeniden canlandırılıyor...")
            start_agent(p_info["agent"])

def start_all():
    log("🚀 Tüm otonom ajanlar hafızadan ayağa kaldırılıyor...")
    load_memory()
    for agent in AGENTS_CONFIG:
        start_agent(agent)
    log(f"✨ Toplam {len(processes)} ajan başarıyla aktif edildi!")

def main():
    log("=======================================================")
    log("  ERTUĞRUL YZ • OTONOM AJAN YÖNETİCİSİ DEVREDE")
    log("=======================================================")
    start_all()
    
    try:
        while True:
            time.sleep(15)
            check_and_revive()
    except KeyboardInterrupt:
        log("Durdurma sinyali alındı. Tüm ajanlar güvenle durduruluyor...")
        for name, p_info in processes.items():
            p_info["process"].terminate()

if __name__ == "__main__":
    main()
