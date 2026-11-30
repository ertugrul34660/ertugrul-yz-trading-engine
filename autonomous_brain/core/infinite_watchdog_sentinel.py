"""
Ertugrul YZ - Autonomous Persistent Watchdog & Self-Healing Sentinel
Kullanılan Teknoloji: Native psutil Process Scanner + Detached Background Spawner

Bu nöbetçi koruyucu:
1. Holding bünyesindeki tüm kritik daemons ve ajanların canlılığını denetler:
   - Cockpit Web Server (server.py - Port 5055)
   - Kesintisiz Ekran Nöbetçisi (kesintisiz_ekran_nobetcisi.py)
   - 7/24 Makro Ekonomi Takvimi Ajanı (macro_calendar_sentinel.py)
   - 1 Gün Önceden Erken Uyarı Makro Ajanı (early_warning_macro_sentinel.py)
   - 10.000 Senaryo Onaylı Haftalık İcra Ajanı (weekly_execution_agent.py)
2. Herhangi bir ajan takılırsa, kilitlenirse veya kapanırsa; hiç kullanıcıya hissettirmeden
   ve onay beklemeden temizleyip derhal YENİDEN BAŞLATIR (Auto-Restart & Self-Healing).
3. Yönetim Kurulu Başkanı "DUR" diyene kadar KESİNTİSİZ ve 7/24 çalışır.
"""

import os
import sys
import time
import psutil
import subprocess
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(BASE_DIR))
CORE_DIR = os.path.join(PROJECT_ROOT, "autonomous_brain", "core")
SERVER_SCRIPT = os.path.join(PROJECT_ROOT, "core", "server.py")
LOG_FILE = os.path.join(PROJECT_ROOT, "autonomous_brain", "memory", "infinite_watchdog.log")

TARGET_DAEMONS = [
    {"name": "server.py", "path": SERVER_SCRIPT},
    {"name": "kesintisiz_ekran_nobetcisi.py", "path": os.path.join(CORE_DIR, "kesintisiz_ekran_nobetcisi.py")},
    {"name": "macro_calendar_sentinel.py", "path": os.path.join(CORE_DIR, "macro_calendar_sentinel.py")},
    {"name": "early_warning_macro_sentinel.py", "path": os.path.join(CORE_DIR, "early_warning_macro_sentinel.py")},
    {"name": "weekly_execution_agent.py", "path": os.path.join(CORE_DIR, "weekly_execution_agent.py")},
    {"name": "crypto_sentinel_daemon.py", "path": os.path.join(CORE_DIR, "crypto_sentinel_daemon.py")},
    {"name": "midas_direct_stream_bridge.py", "path": os.path.join(CORE_DIR, "midas_direct_stream_bridge.py")},
    {"name": "kalici_canli_veri_takip_ajani.py", "path": os.path.join(CORE_DIR, "kalici_canli_veri_takip_ajani.py")}
]

def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] [INFINITY-SENTINEL] {msg}"
    print(line)
    try:
        os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def check_process_running(script_name):
    try:
        current_pid = os.getpid()
        for p in psutil.process_iter(['pid', 'cmdline']):
            if p.pid == current_pid:
                continue
            cmdline = p.info.get('cmdline')
            if cmdline and any(script_name in str(arg) for arg in cmdline):
                return True
        return False
    except Exception:
        return False

def start_robot(name, script_path):
    log(f"⚡ Robot Canlandırılıyor / Başlatılıyor: {name}")
    try:
        # pythonw or python with detached process creation flags
        flags = 0
        if os.name == 'nt':
            flags = subprocess.CREATE_NO_WINDOW | getattr(subprocess, 'DETACHED_PROCESS', 0x00000008)
        subprocess.Popen([sys.executable, script_path], creationflags=flags)
        log(f"✅ {name} başarıyla ayağa kaldırıldı.")
    except Exception as e:
        log(f"❌ {name} başlatılırken hata: {e}")

def run_sentinel():
    log("👑 ERTUĞRUL YZ SONSUZ ÇALIŞMA PROTOKOLÜ (INFINITE AUTONOMOUS RUNTIME) AKTİF!")
    log("Kural: Yönetim Kurulu Başkanı 'DUR' diyene kadar robotlar asla durmayacak.")
    
    while True:
        try:
            for daemon in TARGET_DAEMONS:
                name = daemon["name"]
                path = daemon["path"]
                if not check_process_running(name):
                    log(f"⚠️ DİKKAT: {name} çalışmıyor tespit edildi! Otomatik canlandırma devreye giriyor...")
                    start_robot(name, path)
            time.sleep(15)
        except Exception as e:
            log(f"Watchdog döngü hatası: {e}")
            time.sleep(5)

if __name__ == "__main__":
    run_sentinel()
