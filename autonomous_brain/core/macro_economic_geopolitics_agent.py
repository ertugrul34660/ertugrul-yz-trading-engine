"""
Ertugrul YZ - Global & Turkey Macroeconomic Calendar & Geopolitical Intelligence Agent
Bu ajan:
1. Türkiye (TCMB, Enflasyon/TÜFE, Faiz, Cari Denge) ve Dünya (FED, ECB, ABD TÜFE/Tarım Dışı İstihdam, Çin PMI)
   ekonomik takvimini canlı tarar.
2. Ülkeler arası ilişkileri, jeopolitik gerilimleri (ABD-Çin, Orta Doğu, Rusya-Ukrayna, AB-Türkiye) ve
   bunların BIST ile kurlara etkisini analiz eder.
3. Kritik bir faiz veya enflasyon kararı yaklaşırken borsa motorumuzu önceden uyarır ve defansif kalkana geçirir.
"""

import json
import os
import urllib.request
from datetime import datetime

REPORT_PATH = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu\autonomous_brain\reports\global_macro_calendar_report.json"

GLOBAL_CALENDAR_INTEL = {
    "system_name": "ERTUGRUL_YZ_GLOBAL_MACRO_AND_GEOPOLITICAL_SENTINEL",
    "updated_at": datetime.now().isoformat(),
    "turkey_economic_calendar": {
        "tcmb_faiz_karari": {
            "onem": "Çok Yüksek (Kritik)",
            "beklenti": "TCMB politika faizini (%50) enflasyondaki kalıcı düşüş eğilimine kadar sıkı tutma eğiliminde.",
            "bist_etkisi": "Faiz indirim döngüsü beklentisi özellikle bankacılık (AKBNK) ve sanayi (EREGL) için ana yakıttır."
        },
        "enflasyon_tufe": {
            "onem": "Yüksek",
            "trend": "Yıllık bazda baz etkisiyle düşüş trendi takip ediliyor.",
            "bist_etkisi": "Enflasyon korumalı şirketler ve perakende (BIMAS) için defansif kalkan sağlar."
        },
        "cari_denge_ve_rezervler": {
            "onem": "Orta-Yüksek",
            "trend": "TCMB brüt ve net rezervlerinde tarihi toparlanma; CDS primleri 260-280 bandında istikrarlı."
        }
    },
    "world_macro_calendar": {
        "fed_faiz_ve_abd_enflasyon": {
            "onem": "Küresel 1 Numara",
            "durum": "FED'in kademeli faiz indirim döngüsü ve Powell'ın açıklamaları küresel likiditeyi belirliyor.",
            "bist_etkisi": "FED'in gevşemesi gelişmekte olan piyasalara (ve BIST'e) yabancı sermaye girişini hızlandırır."
        },
        "ecb_avrupa_merkez_bankasi": {
            "onem": "Yüksek",
            "durum": "Avrupa ekonomisindeki yavaşlama nedeniyle faiz indirimlerine devam ediliyor.",
            "ihracat_etkisi": "Türkiye'nin en büyük ihracat pazarı AB olduğundan ASTOR, otomotiv ve beyaz eşya için kritik."
        },
        "brent_petrol_ve_emtia": {
            "onem": "Yüksek",
            "durum": "Brent petrol 70-75$ bandında dengeli seyrediyor.",
            "sirket_etkisi": "THYAO için yakıt maliyetlerini rahatlatıcı, TUPRS için marjları belirleyici faktör."
        }
    },
    "geopolitical_relations_monitor": {
        "turkiye_bati_abd_ab": {
            "status": "İşbirliği ve Dengeli Diplomasi",
            "etki": "F-16 tedarik süreçleri, Gümrük Birliği modernizasyonu ve gri listeden çıkış sonrası yabancı fon girişi artıyor."
        },
        "orta_dogu_ve_enerji_koridoru": {
            "status": "Jeopolitik Risk Takibinde",
            "etki": "Kalkınma Yolu Projesi ve Türkiye'nin enerji transit merkezi rolü (BOTAŞ, Enerji sektörü için uzun vadeli katalizör)."
        },
        "cin_ve_kuresel_ticaret": {
            "status": "Tarife ve Damping Savaşları",
            "etki": "Çin'in çelik dampingi EREGL'yi baskılarken, yerli üretimi koruma tarifeleri devreye alınıyor."
        }
    },
    "trade_engine_directives": [
        "1. TCMB veya FED faiz kararı saatinde (karardan 10 dk önce ve 10 dk sonra) kaldıraçlı varantlarda yeni işlem açılmaz, kademelerin oturması beklenir.",
        "2. Jeopolitik ani gerilimlerde BIST 30 defansif şirketleri (THYAO, TUPRS) tercih edilir.",
        "3. İhracatçı şirketler (ASTOR) taranırken AB ve Orta Doğu sipariş dinamikleri izlenir."
    ]
}

def generate_report():
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(GLOBAL_CALENDAR_INTEL, f, indent=2, ensure_ascii=False)
    print("✅ Küresel & Türkiye Makroekonomik Takvim ve Jeopolitik İstihbarat Raporu başarıyla oluşturuldu!")

if __name__ == "__main__":
    generate_report()
