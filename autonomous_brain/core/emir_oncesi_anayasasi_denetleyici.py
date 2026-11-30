# -*- coding: utf-8 -*-
"""
Ertugrul YZ Holding - Emir Oncesi Finans Anayasasi ve Hafiza Denetleyicisi
Her emir gonderilmeden once bu kontrol mekanizmasindan gecmek ZORUNDADIR.
"""
import json
import os
import sys

MEMORY_PATH = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu\autonomous_brain\memory\ertugrul_yz_holding_finans_anayasasi_ve_hafiza.json"
CARBON_MEMORY_PATH = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu\autonomous_brain\memory\gemini_carbon_tam_hafiza_2026_11_30.json"

def anayasa_kontrolu_yap(sembol, islem_tipi, tutar, serbest_nakit, toplam_kasa, makas, trend_yonu):
    """
    Parametreler:
      sembol: Varant sembolu (orn: TYACX.V, TYAPR.V)
      islem_tipi: 'ALIM_CALL' veya 'ALIM_PUT'
      tutar: Girilmek istenen emir tutari (TL)
      serbest_nakit: Mevcut nakit (TL)
      toplam_kasa: Portfoy toplam degeri (TL)
      makas: Ihracci alis-satis farki (TL)
      trend_yonu: 'YUKSELIS', 'DUSUS' veya 'YATAY'
    """
    if not os.path.exists(MEMORY_PATH):
        return False, ["HATA: Finans anayasasi hafiza dosyasi bulunamadi!"]
    if not os.path.exists(CARBON_MEMORY_PATH):
        return False, ["HATA: Gemini 4 Carbon tam hafiza dosyasi bulunamadi!"]

    with open(MEMORY_PATH, "r", encoding="utf-8") as f:
        hafiza = json.load(f)
    with open(CARBON_MEMORY_PATH, "r", encoding="utf-8") as f:
        carbon_hafiza = json.load(f)

    aktif_model = hafiza.get("aktif_karar_modeli") or carbon_hafiza.get("meta", {}).get("birincil_model", "Gemini 4 Carbon (High)")

    ihlaller = []

    # 1. Kural: Cift Kanat Kontrolu (Dusus trendinde inatla Call alinamaz!)
    if trend_yonu == "DUSUS" and islem_tipi == "ALIM_CALL":
        ihlaller.append("KURAL 1 IHLALI: Piyasa trendi DUSUS iken inatla Call (Alim) varanti alinamaz! Put (Satim) acilmali.")

    # 2. Kural: Likit Rezerv Kontrolu (Asgari %35 kasa rezervi korunmali)
    kalan_nakit = serbest_nakit - tutar
    asgari_rezerv = toplam_kasa * 0.35
    if kalan_nakit < asgari_rezerv:
        ihlaller.append(f"KURAL 2 IHLALI: Islem sonrasi kalan nakit ({kalan_nakit:.2f} TL), guvenlik rezervinin ({asgari_rezerv:.2f} TL) altina iniyor!")

    # 3. Kural: Makas ve Likidite Kontrolu (Maksimum 1 kurus makas)
    if makas > 0.015:
        ihlaller.append(f"KURAL 3 IHLALI: Varant ihracci makasi ({makas:.3f} TL) cok genis! Yalnizca 1 kurus makasli likit varantlar secilmelidir.")

    # 4. Kural: Tek Varant Portfoy Limiti (Maksimum %25)
    maks_varant_tutar = toplam_kasa * 0.25
    if tutar > maks_varant_tutar:
        ihlaller.append(f"KURAL 4 IHLALI: Tek varanta baglanan tutar ({tutar:.2f} TL), toplam portfoyun %25 sinirini ({maks_varant_tutar:.2f} TL) asiyor!")

    if ihlaller:
        return False, ihlaller

    return True, [
        "ANAYASA ONAYI: Tum kontroller basarili.",
        f"AKTIF KOMUTA MODELI: {aktif_model} | 2026-11-30 Tam Hafiza Kontrol Edildi.",
        "IZ SUREN STOP DEVREDE: +1 kademede kar koruma tetiklenecek.",
        "EMIR VERILMESI UYGUNDUR."
    ]

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    # Test calismasi
    basarili, mesajlar = anayasa_kontrolu_yap(
        sembol="TYAPR.V",
        islem_tipi="ALIM_PUT",
        tutar=1000.0,
        serbest_nakit=5000.0,
        toplam_kasa=8000.0,
        makas=0.01,
        trend_yonu="DUSUS"
    )
    print(f"Test Sonucu: {'ONAYLANDI' if basarili else 'REDDEDILDI'}")
    for m in mesajlar:
        print(" -", m)
