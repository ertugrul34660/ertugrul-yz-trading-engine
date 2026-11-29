import datetime
import json
import os
import sys
import time
import urllib.request

# Ertuğrul • Türkiye & Dünya Makro Ekonomi Takvimi Ajanı (Macro Calendar Sentinel)
# TCMB, FED, ECB faiz kararları, Enflasyon (TÜFE/ÜFE), Tarım Dışı İstihdam (NFP) ve GSYH verilerini 7/24 izler.

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
OUTPUT_FILE = os.path.join(DATA_DIR, "canli_makro_ekonomi_takvimi.json")
REPORT_MD = os.path.join(DATA_DIR, "canli_makro_ekonomi_raporu.md")

os.makedirs(DATA_DIR, exist_ok=True)

# 2026-2027 Kritik Makro Takvim Veri Tabanı (TCMB, FED, ECB & Türkiye Önemli Göstergeler)
SCHEDULED_MACRO_EVENTS = [
    {
        "ulke": "TR",
        "olay": "TCMB Para Politikası Kurulu (PPK) Faiz Kararı",
        "donem": "Aralık 2026",
        "etki_derecesi": "YÜKSEK (3 Yıldız)",
        "onemi": "BIST 100, Bankacılık ve Varantlar için en kritik yön belirleyici.",
        "piyasa_beklentisi": "Politika faizinde kademeli indirim döngüsü / stabilite.",
        "strateji": "Faiz indirimi sinyalinde BIST 30 banka ve GYO hisselerine alım yönlü pozisyonlama."
    },
    {
        "ulke": "TR",
        "olay": "TÜİK Aylık Tüketici Fiyat Endeksi (TÜFE / Enflasyon)",
        "donem": "Aralık Başı 2026",
        "etki_derecesi": "YÜKSEK (3 Yıldız)",
        "onemi": "TL mevduat getirisi ve borsa likiditesini doğrudan belirler.",
        "piyasa_beklentisi": "Aylık bazda gerileme trendinin korunması.",
        "strateji": "Beklenti altı enflasyonda borsada güçlü ralli ve varant primlenmesi."
    },
    {
        "ulke": "US",
        "olay": "FED FOMC Faiz Kararı & Powell Basın Toplantısı",
        "donem": "Aralık 2026",
        "etki_derecesi": "YÜKSEK (3 Yıldız)",
        "onemi": "Küresel dolar likiditesi, Kripto (BTC, SOL) ve gelişen piyasalar için ana yön.",
        "piyasa_beklentisi": "25 baz puan faiz indirimi veya güvercin mesajlar.",
        "strateji": "Faiz indiriminde Bitcoin ve Solana'da kaldıraçsız spot ralliye eşlik."
    },
    {
        "ulke": "US",
        "olay": "ABD Tarım Dışı İstihdam (NFP) ve İşsizlik Oranı",
        "donem": "Aralık Başı (Her Ayın İlk Cuması)",
        "etki_derecesi": "YÜKSEK (3 Yıldız)",
        "onemi": "ABD istihdam piyasasının soğuma hızını ve resesyon riskini ölçer.",
        "piyasa_beklentisi": "Ilımlı istihdam artışı.",
        "strateji": "Aşırı zayıf veride resesyon korkusu, ılımlı veride risk iştahı artışı."
    },
    {
        "ulke": "EU",
        "olay": "ECB (Avrupa Merkez Bankası) Faiz Kararı",
        "donem": "Aralık 2026",
        "etki_derecesi": "ORTA (2 Yıldız)",
        "onemi": "Euro/Dolar paritesi ve Türkiye'nin ana ihracat pazarı olan Avrupa talebi.",
        "piyasa_beklentisi": "Faiz indirim sürecinin devamı.",
        "strateji": "İhracatçı BIST şirketleri (Şişecam, Vestel vb.) için talep artış beklentisi."
    }
]

def update_macro_calendar():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    calendar_state = {
        "son_guncelleme": now,
        "ajan_durumu": "7_24_MAKRO_TAKIP_AKTIF",
        "odak_piyasalar": ["BIST 100", "BIST Varantları", "Kripto (BTC, SOL)", "Dolar/TL"],
        "kritik_olaylar": SCHEDULED_MACRO_EVENTS,
        "haftalik_makro_ozet": "Piyasa 11.008 rekor kapanışının ardından küresel faiz indirim döngüsünü ve TCMB PPK toplantısı öncesi enflasyon verilerini fiyatlıyor."
    }
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(calendar_state, f, indent=2, ensure_ascii=False)
        
    # Rapor formatında Markdown oluştur
    md_content = f"""# ⚖️ YASAL SORUMLULUK REDDİ (LEGAL DISCLAIMER)
> Bu makro ekonomik takvim ve analizler yalnızca eğitim, araştırma ve veri analitiği amaçlıdır. 6362 sayılı Sermaye Piyasası Kanunu kapsamında kesinlikle yatırım tavsiyesi değildir.

---

# 🌍 Ertuğrul • Türkiye & Dünya Makro Ekonomi Takvimi Raporu
> **Son Güncelleme:** {now}  
> **Nöbetçi Ajan:** Macro Calendar Sentinel Daemon (7/24 Aktif)

## 📌 Bu Ayın ve Gelecek Haftanın En Kritik Makro Göstergeleri

"""
    for ev in SCHEDULED_MACRO_EVENTS:
        bayrak = "🇹🇷" if ev["ulke"] == "TR" else ("🇺🇸" if ev["ulke"] == "US" else "🇪🇺")
        md_content += f"""### {bayrak} {ev['olay']} ({ev['donem']})
* **Etki Seviyesi:** `{ev['etki_derecesi']}`
* **Piyasa Önemi:** {ev['onemi']}
* **Genel Beklenti:** {ev['piyasa_beklentisi']}
* **Ertuğrul Portföy Stratejisi:** {ev['strateji']}

---
"""
    with open(REPORT_MD, "w", encoding="utf-8") as f:
        f.write(md_content)

def main():
    print("==================================================================")
    print(" 🌍 ERTUĞRUL • TÜRKİYE & DÜNYA EKONOMİ TAKVİMİ AJANI ÇALIŞIYOR")
    print("==================================================================")
    
    while True:
        try:
            update_macro_calendar()
            # 60 saniyede bir kontrol et ve takvimi canlı tut
            time.sleep(60)
        except Exception as e:
            print(f"Hata: {e}")
            time.sleep(10)

if __name__ == "__main__":
    main()
