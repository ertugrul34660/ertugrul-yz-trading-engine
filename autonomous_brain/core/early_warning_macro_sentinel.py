import datetime
import json
import os
import sys
import time

# Ertuğrul • 1 Gün Önceden Makro Uyarı ve Strateji Motoru (Early Warning Macro Alert Engine)
# Kritik verilerden tam 24 saat (1 gün) önce alarm üretir, portföyü uyarır ve pozisyon stratejisini hazırlar.

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
OUTPUT_ALERT_FILE = os.path.join(DATA_DIR, "yarin_kritik_makro_olaylar.json")
REPORT_MD = os.path.join(DATA_DIR, "yarin_kritik_makro_raporu.md")

os.makedirs(DATA_DIR, exist_ok=True)

# Sabit Takvim Takip Veritabanı (Günün Tarihine Göre 'Yarın' Kontrolü Yapar)
SCHEDULED_CALENDAR_DATES = [
    {
        "tarih": "2026-11-30", # Yarın Pazartesi
        "ulke": "TR",
        "olay": "TÜİK 2026 3. Çeyrek GSYH (Büyüme) Verisi",
        "saat": "10:00",
        "etki": "YÜKSEK (3 Yıldız)",
        "onemi": "Türkiye ekonomisinin büyüme hızını gösterir; sanayi ve holding hisselerine doğrudan etki eder.",
        "strateji": "Büyüme güçlü gelirse BIST 100 11.000 üzerinde ivmelenir; IVIJI.V ve TYACX.V kâr alımına yaklaşır."
    },
    {
        "tarih": "2026-12-03",
        "ulke": "TR",
        "olay": "TÜİK Kasım Ayı TÜFE (Enflasyon) Verisi",
        "saat": "10:00",
        "etki": "KRİTİK (3 Yıldız)",
        "onemi": "TCMB faiz indirimi beklentilerini ve piyasa yönünü tayin eder.",
        "strateji": "Beklenti altı enflasyonda banka varantlarımızda (GAADQ.V) ralli atağı beklenir."
    },
    {
        "tarih": "2026-12-04",
        "ulke": "US",
        "olay": "ABD Tarım Dışı İstihdam (NFP) ve İşsizlik Oranı",
        "saat": "16:30",
        "etki": "KRİTİK (3 Yıldız)",
        "onemi": "FED faiz kararı öncesi küresel risk iştahını ve kripto piyasasını belirler.",
        "strateji": "Kripto SOL ve BTC pozisyonlarında ATR stopları sıkılaştırılır."
    },
    {
        "tarih": "2026-12-10",
        "ulke": "US",
        "olay": "FED FOMC Faiz Kararı & Powell Açıklaması",
        "saat": "22:00",
        "etki": "MAKSİMUM (3 Yıldız)",
        "onemi": "Küresel dolar likiditesi ve kripto için yılın ana yönü.",
        "strateji": "Karar öncesi kârlar realize edilir veya nakit tamponu artırılır."
    },
    {
        "tarih": "2026-12-24",
        "ulke": "TR",
        "olay": "TCMB Yılın Son PPK Faiz Kararı",
        "saat": "14:00",
        "etki": "MAKSİMUM (3 Yıldız)",
        "onemi": "BIST için yıl sonu kapanış rallisi rotası.",
        "strateji": "Faiz indiriminde bankacılık ve BIST 30 varantlarında zirve kâr realizasyonu."
    }
]

def check_tomorrow_macro_events():
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    tomorrow_str = tomorrow.strftime("%Y-%m-%d")
    
    tomorrow_events = [e for e in SCHEDULED_CALENDAR_DATES if e["tarih"] == tomorrow_str]
    
    alert_payload = {
        "kontrol_tarihi": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "yarin_tarihi": tomorrow_str,
        "yarin_olay_var_mi": len(tomorrow_events) > 0,
        "yarin_olay_sayisi": len(tomorrow_events),
        "yarin_olaylar": tomorrow_events,
        "yaklasan_diger_olaylar": [e for e in SCHEDULED_CALENDAR_DATES if e["tarih"] > tomorrow_str][:3]
    }
    
    with open(OUTPUT_ALERT_FILE, "w", encoding="utf-8") as f:
        json.dump(alert_payload, f, indent=2, ensure_ascii=False)
        
    # Rapor oluştur
    md_text = f"""# ⚖️ YASAL SORUMLULUK REDDİ (LEGAL DISCLAIMER)
> Bu erken uyarı raporu ve analizler yalnızca eğitim, araştırma ve veri analitiği amaçlıdır. 6362 sayılı Sermaye Piyasası Kanunu kapsamında kesinlikle yatırım tavsiyesi değildir.

---

# 🚨 Ertuğrul • 1 Gün Önceden Makro Erken Uyarı Raporu
> **Bugün:** {today.strftime('%d.%m.%Y')}  
> **Hedef Gün (Yarın):** {tomorrow.strftime('%d.%m.%Y')}  
> **Durum:** {'⚠️ YARIN KRİTİK VERİ VAR!' if tomorrow_events else '✅ Yarın Takvimde Yüksek Riskli Veri Yok (Piyasa Rutin Seyirde)'}

"""
    if tomorrow_events:
        md_text += "## ⚡ YARIN TAKİP EDİLECEK KRİTİK VERİLER:\n\n"
        for ev in tomorrow_events:
            bayrak = "🇹🇷" if ev["ulke"] == "TR" else "🇺🇸"
            md_text += f"""### {bayrak} {ev['olay']}
* **Tarih & Saat:** `{ev['tarih']} - Saat {ev['saat']} TSİ`
* **Etki Seviyesi:** `{ev['etki']}`
* **Önemi:** {ev['onemi']}
* **🎯 Ertuğrul Portföy Eylem Planı:** {ev['strateji']}

---
"""
    else:
        md_text += "Yarın için yüksek etkili acil bir makro veri bulunmamaktadır. Pozisyonlar rutin seans döngüsünde ve ATR iz süren stop korumasında takip edilecektir.\n\n"

    md_text += "### 📅 Yaklaşan Diğer Kritik Tarihler:\n"
    for o in alert_payload["yaklasan_diger_olaylar"]:
        b = "🇹🇷" if o["ulke"] == "TR" else "🇺🇸"
        md_text += f"- **{o['tarih']} ({o['saat']})**: {b} {o['olay']} — *{o['etki']}*\n"

    with open(REPORT_MD, "w", encoding="utf-8") as f:
        f.write(md_text)

    return alert_payload

def main():
    print("==================================================================")
    print(" 🚨 ERTUĞRUL • 1 GÜN ÖNCEDEN MAKRO ERKEN UYARI MOTORU AKTİF")
    print("==================================================================")
    while True:
        try:
            res = check_tomorrow_macro_events()
            if res["yarin_olay_var_mi"]:
                print(f"[ALARM] Yarın için {res['yarin_olay_sayisi']} kritik olay var!")
            else:
                print(f"[BİLGİ] Yarın ({res['yarin_tarihi']}) kritik olay yok.")
            time.sleep(300) # 5 dakikada bir kontrol
        except Exception as e:
            print(f"Hata: {e}")
            time.sleep(10)

if __name__ == "__main__":
    main()
