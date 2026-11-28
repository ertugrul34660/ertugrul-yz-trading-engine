# -*- coding: utf-8 -*-
"""
Ertuğrul YZ • Özel Portföy ve Hedef Takip Nöbetçisi (Ücretsiz Yerel Model Ajanı)
Yalnızca aldığımız ve alacağımız hisse/varantlara odaklanır.
LM Studio (Port 1234) yerel ücretsiz yapay zeka modelini kullanarak sıfır maliyetle çalışır.
"""

import os
import sys
import time
import json
import urllib.request
from datetime import datetime

BASE_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu"
DATA_DIR = os.path.join(BASE_DIR, "data")
MEMORY_FILE = os.path.join(DATA_DIR, "bist_permanent_memory_ledger.json")
REPORT_FILE = os.path.join(DATA_DIR, "ozel_varlik_takip_raporu.json")
LOG_FILE = os.path.join(DATA_DIR, "ozel_varlik_nobetci.log")

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"
LOCAL_MODEL = "qwen2.5-coder-1.5b-unsensored-dpo"

# Özel Takip Kapsamı (Yalnızca Aldığımız ve Alacağımız Varlıklar)
PORTFOLIO_FOCUS = {
    "mevcut_varliklar": [
        {
            "sembol": "TYACX.V",
            "dayanak": "THYAO",
            "adet": 150,
            "maliyet": 0.59,
            "hedef_satis": 0.61,
            "beklenen_kar_tl": 3.00,
            "durum": "0.61 SATIS EMRI BEKLIYOR"
        },
        {
            "sembol": "ATAIG.V",
            "dayanak": "ASTOR",
            "adet": 229,
            "maliyet": 0.52,
            "vade": "31/12/2026",
            "durum": "SIFIR_ZARAR_KORUMASI (ZARARINA SATILMAZ)"
        }
    ],
    "hedef_alis_kademeleri": [
        {
            "sembol": "TYACX.V",
            "kademe_adi": "1. Kademe Dip Destek Alışı",
            "hedef_alis_fiyati": 0.58,
            "hedef_adet": 150,
            "tutar_tl": 87.00,
            "hedef_kar_satisi": 0.59
        },
        {
            "sembol": "TYACX.V",
            "kademe_adi": "2. Kademe Derin Dip Desteği",
            "hedef_alis_fiyati": 0.56,
            "hedef_adet": 120,
            "tutar_tl": 67.20,
            "hedef_kar_satisi": 0.57
        }
    ]
}

def log(msg):
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{now_str}] 🎯 [Özel Varlık Nöbetçisi] {msg}"
    print(line)
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def ask_local_ai(prompt):
    """Yerel LM Studio modelinden tamamen ücretsiz ve sınırsız analiz alır."""
    payload = {
        "model": LOCAL_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Sen Ertuğrul YZ bünyesinde çalışan Özel Varlık ve Kademe Nöbetçisi yapay zekasısın. "
                    "Görevin sadece kullanıcının elindeki TYACX.V (THYAO) ve ATAIG.V (ASTOR) varlıkları ile "
                    "almayı planladığı 0.58 ve 0.56 TL alış kademelerini değerlendirmektir. "
                    "Net, kısa, kararlı ve disiplinli Türkçe yanıt ver."
                )
            },
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 120,
        "temperature": 0.2
    }
    try:
        req = urllib.request.Request(
            LM_STUDIO_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=4) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"Kural Tabanlı Analiz: Kademeler sabit. 0.58 alış ve 0.61 satış kademeleri disiplinle korunuyor. (Yerel AI gecikmesi: {e})"

def inspect_and_evaluate():
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Hafıza dosyasını oku
    nakit = 225.10
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                mem = json.load(f)
                nakit = mem.get("kasa_ve_bakiye", {}).get("serbest_nakit_tl", 225.10)
        except Exception:
            pass
            
    # Yerel Yapay Zekadan güncel strateji yorumu iste
    ai_prompt = (
        f"Kasadaki serbest nakit: ₺{nakit:.2f}. "
        f"Elimizde 150 adet TYACX.V (maliyet 0.59 TL, hedef satış 0.61 TL) var. "
        f"Ayrıca 0.58 TL desteğinden 150 adet ve 0.56 TL desteğinden 120 adet alış planlıyoruz. "
        f"ATAIG.V (229 adet, maliyet 0.52 TL) sıfır zarar kuralıyla tutuluyor. "
        f"Borsa açılışı öncesi strateji kararın nedir?"
    )
    
    ai_karar = ask_local_ai(ai_prompt)
    
    rapor = {
        "ajan_adi": "Özel Portföy ve Hedef Takip Nöbetçisi",
        "model": f"Yerel LM Studio ({LOCAL_MODEL}) - %100 ÜCRETSİZ",
        "son_guncelleme": now_str,
        "odak_varliklar": PORTFOLIO_FOCUS,
        "kasa_nakit_tl": nakit,
        "yerel_ai_analizi": ai_karar,
        "eylem_plani": {
            "1_adim": "Saat 09:40-09:45 seans açılışında 150 TYACX.V için ₺0,61 kâr satışını tahtaya koymak.",
            "2_adim": "Kasadaki ₺225,10 nakdin ₺87,00 lirasını ₺0,5800 dip alış kademesine bağlamak.",
            "3_adim": "Kalan ₺138,10 nakdin ₺67,20 lirasını ₺0,5600 derin dip kademesine bağlamak.",
            "4_adim": "ATAIG.V pozisyonunu maliyetin (₺0,52) altında asla satmamak."
        }
    }
    
    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as f:
            json.dump(rapor, f, ensure_ascii=False, indent=2)
    except Exception as e:
        log(f"Rapor yazma hatası: {e}")
        
    return rapor

def main():
    log("======================================================================")
    log("  ERTUĞRUL YZ • ÖZEL PORTFÖY VE HEDEF TAKİP NÖBETÇİSİ DEVREYE ALINDI")
    log("  MODEL: Yerel LM Studio (Ücretsiz, Sıfır Maliyet, Sıfır Kota Tüketimi)")
    log("  ODAK: Yalnızca Aldığımız (TYACX.V, ATAIG.V) ve Alacağımız (0.58/0.56) Varlıklar")
    log("======================================================================")
    
    while True:
        try:
            rapor = inspect_and_evaluate()
            log(f"Takip güncellendi. Yerel AI: {rapor['yerel_ai_analizi'][:100]}...")
            time.sleep(30)
        except Exception as e:
            log(f"Döngü hatası: {e}")
            time.sleep(15)

if __name__ == "__main__":
    main()
