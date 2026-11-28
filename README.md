# 🏛️ Ertuğrul YZ Holding • Kurumsal Otonom Al-Sat & Piyasa İcra Motoru
> **Versiyon:** 4.2.0 Next-Gen AI Edition  
> **Yönetim Kurulu Başkanı:** Ertuğrul YZ  
> **Lisans & Mülkiyet:** Ertuğrul YZ Holding Özel Mülkiyetinde (Tüm Hakları Saklıdır)  
> **Marka & İmza:** "Ertuğrul YZ" Kurumsal Standardı

---

## 📌 Proje Genel Bakışı
**Ertuğrul YZ Trading Engine**, Borsa İstanbul (BIST) hisse ve varant piyasaları ile Midas Kripto (`SOL/TL`, `BTC/TL`) terminalleri üzerinde **%100 otonom, sıfır gecikmeli, mikro bileşik büyüme (compounding) ve sıfır zarar disipliniyle** işlem yürüten çoklu ajan mimarisidir.

---

## 🚀 Temel Özellikler ve Yetenekler

### 1. 🛡️ Wilder ATR-14 Dinamik İz Süren Stop Motoru (Ratchet Trailing Engine)
* **Formül:** 14 günlük Wilder True Range baz alınarak hisselerde $k=2.5$, varantlarda $k=1.5 - 2.0$ çarpanıyla stop mesafesi hesaplanır.
* **Ratchet Mekanizması:** Fiyat maliyeti aşıp yükseldikçe stop seviyesi tek yönlü olarak yukarı taşınır; asla aşağı çekilmez.
* **Sıfır Zarar Koruması:** `safe_stop = max(new_stop, cost)`. Maliyetin altında hiçbir koşulda stop tetiklenmez.

### 2. 👁️ 7/24 Kesintisiz Canlı Ekran Nöbetçisi (`Permanent Screen Sentinel`)
* **Gündüz Seansı (Hafta içi 09:30 - 18:15):** Midas Atlas BIST varant tahtalarını, derinliği ve kademeleri izler.
* **Gece & Hafta Sonu:** Otomatik olarak **7/24 Kripto Ekran Nöbetine** (`SOL/TL`, `BTC/TL`) geçer.
* **Auto-Resume Güvencesi:** Sunucu, internet veya sistem yeniden başlasa dahi kullanıcıdan komut beklemeden kendiliğinden tekrar ayağa kalkar.

### 3. 🧠 Sabah Otonom Teftiş ve Zeka Güncelleme Protokolü (09:15 - 09:35)
* Her sabah piyasa açılmadan önce geçmiş işlemleri tarar, eksikleri tespit eder, yeni stratejiler öğrenir ve Baş Ajan denetim raporunu üretir.
* **09:35 - 09:40:** Açılış öncesi Midas dinamik tavan/taban sınırlarını kontrol eder.

### 4. 🏢 19 Yerel Model & Çoklu Ajan Karargahı
* LM Studio (`Port 1234`) üzerinde 94,7 GB'lık yerel model ordusu (`Qwen 2.5 Coder`, `DeepSeek R1`, `Llama 3.1 Heretic 8B`, `Gemma 4 12B`) ile kota bağımsız sınırsız yerel işlem gücü.

---

## 📂 Dizin ve Modül Mimarisi
```text
ertugrul-yz-alsat-botu/
├── autonomous_brain/
│   ├── core/
│   │   ├── iz_suren_stop_yoneticisi.py          # Wilder ATR-14 İz Süren Stop Motoru
│   │   ├── kesintisiz_ekran_nobetcisi.py        # 7/24 Kesintisiz Ekran Nöbetçisi Daemon
│   │   ├── sabah_otonom_ogrenme_ve_teftis_motoru.py # Sabah 09:15 Teftiş & Öğrenme Motoru
│   │   ├── five_min_quantum_scout_and_trader.py # 5 Dakikalık Otonom Piyasa Tarayıcısı
│   │   ├── seans_rutin_yoneticisi.py            # BIST Seans Saatleri ve Kapanış Yöneticisi
│   │   └── quick_crypto_scan.py                 # Canlı Kripto Tarayıcı
│   └── data/
│       ├── canli_ekran_nobetci_durumu.json      # Saniyelik Kalp Atışı ve Ekran Durumu
│       └── kesintisiz_ekran_nobetci_log.json    # Nöbetçi Günlüğü
├── core/
│   └── server.py                                # Port 5055 Kokpit & API Sunucusu
├── data/
│   ├── iz_suren_stop_durumu.json                # Varant ve Kripto Aktif Stop Kütüğü
│   └── bas_ajan_tum_personel_teftis_raporu.md   # Baş Ajan Denetim Raporu
└── baslat.bat                                   # Tek Tıkla Sistemi Ayağa Kaldıran Başlatıcı
```

---

## 👥 Görevli Ajan Kadrosu
1. **👑 Ertuğrul YZ (Supreme Chief Agent):** Karargah lideri, strateji ve risk onay makamı.
2. **🌐 Saha İcra Ajanı (`browser Sentinel`):** Midas Atlas DOM okuyucusu ve limit emir icracısı.
3. **⏱️ Kuantum İcra Motoru (`five_min_daemon`):** 5 dakikalık periyotlarla piyasa ve ATR kontrolörü.
4. **🔬 Nicel Fırsat Tarayıcısı (`research / evaluator`):** BIST 30 dip avcısı ve kripto analisti.

---
*© 2026 Ertuğrul YZ Holding. Bu yazılım Yönetim Kurulu Başkanı'nın özel direktifleriyle geliştirilmiştir.*
