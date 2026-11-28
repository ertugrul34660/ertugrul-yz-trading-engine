import json

# Yeni güncel maliyetler ve lotlar doğrultusunda ATR-14 İz Süren Stop Kütüğü
durum = {
    "ATAIG.V": {
        "sembol": "ATAIG.V",
        "varlik": "ASTOR ₺190 Alım 31/12/26",
        "adet": 229,
        "ortalama_maliyet": 0.52,
        "anlik_fiyat": 0.50,
        "zirve_fiyat": 0.54,
        "takip_orani_yuzde": 6.0,
        "takip_kademe": 0.03,
        "aktif_stop_seviyesi": 0.52,
        "tetiklendi_mi": False,
        "durum": "TAKIPTE_ZIRVE_0.54_MALIYET_KORUMALI"
    },
    "IVIJI.V": {
        "sembol": "IVIJI.V",
        "varlik": "XU030 ₺16000 Alım 31/12/26",
        "adet": 2900,
        "ortalama_maliyet": 0.21,
        "anlik_fiyat": 0.20,
        "zirve_fiyat": 0.21,
        "takip_orani_yuzde": 6.0,
        "takip_kademe": 0.02,
        "aktif_stop_seviyesi": 0.21,
        "tetiklendi_mi": False,
        "durum": "TAKIPTE_MALIYET_0.21_BEKLENIYOR"
    },
    "GAADQ.V": {
        "sembol": "GAADQ.V",
        "varlik": "GARAN ₺160 Alım 31/12/26",
        "adet": 2900,
        "ortalama_maliyet": 0.21,
        "anlik_fiyat": 0.19,
        "zirve_fiyat": 0.21,
        "takip_orani_yuzde": 6.0,
        "takip_kademe": 0.02,
        "aktif_stop_seviyesi": 0.21,
        "tetiklendi_mi": False,
        "durum": "TAKIPTE_MALIYET_0.21_BEKLENIYOR"
    },
    "TYACX.V": {
        "sembol": "TYACX.V",
        "varlik": "THYAO ₺340 Alım 31/12/26",
        "adet": 2400,
        "ortalama_maliyet": 0.37,
        "anlik_fiyat": 0.33,
        "zirve_fiyat": 0.37,
        "takip_orani_yuzde": 6.0,
        "takip_kademe": 0.03,
        "aktif_stop_seviyesi": 0.37,
        "tetiklendi_mi": False,
        "durum": "TAKIPTE_MALIYET_0.37_BEKLENIYOR"
    },
    "SOL-USD": {
        "sembol": "SOL-USD",
        "varlik": "Solana (Midas Kripto)",
        "adet": 0.051478,
        "ortalama_maliyet": 3713.70,
        "anlik_fiyat": 3720.70,
        "zirve_fiyat": 3725.00,
        "takip_orani_yuzde": 4.0,
        "takip_kademe": 150.0,
        "aktif_stop_seviyesi": 3713.70,
        "tetiklendi_mi": False,
        "durum": "KARDA_MALIYET_KORUMALI"
    }
}

file_path = "C:/Users/ertug/.gemini/antigravity/scratch/04-Finans-Borsa-ve-Ticaret/ertugrul-yz-alsat-botu/data/iz_suren_stop_durumu.json"
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(durum, f, indent=2, ensure_ascii=False)

print("İz Süren Stop Kütüğü Başarıyla Güncellendi!")
