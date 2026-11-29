import json
import os

# Ertuğrul • Pazartesi Makro Veri Odaklı Portföy İcra Planı
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(BASE_DIR), "data")
PLAN_FILE = os.path.join(DATA_DIR, "pazartesi_makro_icra_plani.json")

plan = {
    "tarih": "2026-11-30",
    "seans": "BIST_HAFTALIK_ACILIS_VE_GSYH",
    "makro_tetik": "10:00 TSI TÜİK GSYH Büyüme Verisi",
    "strateji_ozeti": "Endeks 11.008 rekor kapanışında. Büyüme verisinin gücüne göre varantlarda kâr kitleme ve kripto rotasyonu.",
    "pozisyon_eylem_planlari": {
        "ATAIG.V (ASTOR)": {
            "mevcut_durum": "0,54 TL (+%80 net kârda, ASTOR 160,90 TL tavanda)",
            "eylem": "Tavan açılışı devam ederse kâr koşturulacak; tavan çözülme veya 0,56-0,60 TL bandında ATR-14 ile kâr realize edilip nakde geçilecek."
        },
        "IVIJI.V (XU030)": {
            "mevcut_durum": "2.900 Lot, maliyet 0,21 TL, anlık 0,19 TL",
            "eylem": "10:00 GSYH güçlü gelirse XU030 13.800 üzerine fırlayacak; fiyat 0,22-0,24 TL bandına çıktığında ilk dilim kâr kilitlenecek."
        },
        "GAADQ.V (GARAN)": {
            "mevcut_durum": "3.400 Lot, maliyet 0,20 TL, anlık 0,20 TL (Tam başa baş)",
            "eylem": "GARAN 140 TL üzerine atağa kalktığında 0,22-0,25 TL bandında kâr satışına başlanacak."
        },
        "TYACX.V (THYAO)": {
            "mevcut_durum": "2.400 Lot, maliyet 0,37 TL, anlık 0,30 TL",
            "eylem": "THYAO 315-320 TL hedefine yöneldikçe maliyet üstü kâr alma moduna geçilecek."
        },
        "SOL/TL (Kripto)": {
            "mevcut_durum": "0,051478 SOL, maliyet ₺3.713,70, anlık ₺3.614 TL",
            "eylem": "$70 tabanı korunduğu sürece bekleniyor; ₺3.750-₺4.000 bandında ATR iz süren stop ile satış."
        }
    },
    "nakit_kullanim_plani": {
        "mevcut_nakit": "₺42,10 TL BIST + ₺1,01 TL Kripto",
        "hedef": "Varantlardan kâr realize edildikçe serbest nakit ₺800 - ₺1.200 TL seviyesine çıkarılacak.",
        "yeni_dip_rotasyonu": "Perşembe günkü TÜİK Enflasyon verisi öncesi tarihi dipte olan SAHOL (RSI 16) ve KCHOL (RSI 29) alım varantlarına giriş yapılacak."
    }
}

with open(PLAN_FILE, "w", encoding="utf-8") as f:
    json.dump(plan, f, indent=2, ensure_ascii=False)

print("Pazartesi Makro İcra Planı Başarıyla Kaydedildi!")
