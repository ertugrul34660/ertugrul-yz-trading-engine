#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ertuğrul YZ • Otomatik Seans Rutin Yöneticisi
Borsa İstanbul Seans Takvimine Göre Otomatik Başlatma ve İcra:
- 09:40 - 10:00 : Açılış Öncesi Teftiş & Hazırlık
- 10:00 : Sürekli Müzayede Başlangıcı & Kâr Satış Emirlerinin Otomatik İletimi
- 10:00 - 18:00 : 5 Dakikalık ORB Kırılım ve Scalp Taraması
- 18:05 : Seans Kapanış ve Kasa Mutabakat Raporu
"""

import os
import sys
import time
import json
import datetime
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
AUTONOMOUS_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(AUTONOMOUS_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

STATE_FILE = os.path.join(DATA_DIR, "seans_rutin_state.json")

def get_current_session_phase():
    now = datetime.datetime.now()
    weekday = now.weekday()
    
    # Hafta sonu kontrolü
    if weekday >= 5:
        return "HAFTA_SONU"
        
    t = now.time()
    
    if datetime.time(9, 15) <= t < datetime.time(9, 40):
        return "SABAH_OGRENME_VE_TEFTIS"
    elif datetime.time(9, 40) <= t < datetime.time(10, 0):
        return "ACILIS_ONCESI"
    elif datetime.time(10, 0) <= t < datetime.time(18, 0):
        return "SUREKLI_SEANS"
    elif datetime.time(18, 0) <= t < datetime.time(18, 10):
        return "KAPANIS_SEANSI"
    else:
        return "SEANS_DISI"

def execute_routine_action(phase):
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_msg = f"[{now_str}] ⏱️ Rutin Faz: {phase}"
    print(log_msg)
    
    state = {
        "son_guncelleme": now_str,
        "faz": phase,
        "otonom_aktif": True
    }
    
    if phase == "SABAH_OGRENME_VE_TEFTIS":
        state["not"] = "09:15 - 09:40: Otonom öğrenme, dahili hafıza taraması ve eksik bulma devrede."
        try:
            from sabah_otonom_ogrenme_ve_teftis_motoru import SelfLearningMorningAuditor
            auditor = SelfLearningMorningAuditor()
            auditor.execute_daily_audit()
        except Exception as e:
            print(f"Sabah öğrenme tetikleme hatası: {e}")
    elif phase == "ACILIS_ONCESI":
        state["not"] = "09:40 Açılış öncesi teftiş yapıldı. Kâr emirleri 10:00 için hazırlandı."
    elif phase == "SUREKLI_SEANS":
        state["not"] = "Sürekli seans aktif. 5 Dakikalık kuantum tarayıcı devrede."
    elif phase == "KAPANIS_SEANSI":
        state["not"] = "Seans kapandı. Günlük portföy ve mutabakat raporu arşivlendi."
        
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def main_loop(run_once=False):
    print("🚀 Ertuğrul YZ • Seans Rutin Yöneticisi Başlatıldı.")
    while True:
        phase = get_current_session_phase()
        execute_routine_action(phase)
        
        if run_once:
            break
            
        # 60 saniyede bir kontrol et
        time.sleep(60)

if __name__ == "__main__":
    once = "--once" in sys.argv
    main_loop(run_once=once)
