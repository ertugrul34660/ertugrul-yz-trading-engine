# 🦅 Ertuğrul • Otonom Finans, Borsa & Kripto İcra Motoru
> **Geliştirici & Sistem Mimarı:** Ertuğrul  
> **Versiyon:** 4.3.0 Next-Gen Quantitative AI Edition  
> **Odak:** Borsa İstanbul (BIST 100/30, Varantlar) & Midas Kripto (`SOL/TL`, `BTC/TL`)

---

## 📌 Proje Genel Bakışı ve Felsefesi
Bu proje; finansal piyasalardaki gürültüyü filtreleyerek mikro bileşik getiri (compounding) sağlamak, insan psikolojisinden kaynaklanan panik alım-satımlarını ortadan kaldırmak ve sermayeyi **matematiksel kurallarla koruyarak büyütmek** amacıyla **Ertuğrul** tarafından tasarlanmış yüksek frekanslı otonom bir işlem motorudur.

Sistem, geleneksel sabit stop-loss mekanizmalarının piyasa dalgalanmalarında erken stop ettirme hatasını çözmek üzere **Wilder ATR-14 Ratchet Trailing Stop** algoritmasını merkezine alır.

---

## 🔬 Detaylı Mimari ve Algoritmik Prensipler

### 1. 🛡️ Wilder ATR-14 Ratchet Trailing Stop Algoritması
Sistemin omurgasını oluşturan iz süren stop mekanizması şu matematiksel bağıntıyla çalışır:

* **True Range (Gerçek Aralık - TR) Hesabı:**
  $$\text{TR}_t = \max\Big(\text{Yüksek}_t - \text{Düşük}_t,\; |\text{Yüksek}_t - \text{Kapanış}_{t-1}|,\; |\text{Düşük}_t - \text{Kapanış}_{t-1}|\Big)$$

* **Wilder Düzeltmesi ile ATR (Average True Range):**
  $$\text{ATR}_{14} = \text{ATR}_{t-1} + \frac{\text{TR}_t - \text{ATR}_{t-1}}{14}$$

* **İz Süren Stop Seviyesi:**
  $$\text{Stop Fiyatı} = \text{En Yüksek Zirve Fiyat} - (k \times \text{ATR}_{14})$$
  * **Hisseler için:** $k = 2.0 - 2.5$
  * **Varantlar için:** $k = 1.5 - 2.0$ (kaldıraç ve kademe sıçraması hesaba katılarak)
  * **Kripto için:** $k = 2.0$

* **Ratchet (Geri Dönüşsüz Yukarı Taşınma) Kuralı:**
  $$\text{Aktif Stop}_t = \max(\text{Aktif Stop}_{t-1},\; \text{Aday Stop}_t)$$
  Fiyat yükseldikçe stop seviyesi yukarı taşınır; fiyat gerilediğinde stop seviyesi **asla aşağı çekilmez**.

* **Sıfır Zarar Koruması (Zero-Loss Guard):**
  $$\text{Güvenli Stop} = \max(\text{Aktif Stop},\; \text{Ortalama Maliyet})$$
  Fiyat ortalama maliyetin altındayken sistem erken stop satışı tetiklemez. Pozisyon ancak kâr bölgesine geçtikten sonra tepe dönüşünde kârı cebe indirmek üzere satışı devreye sokar.

---

### 2. 👁️ 7/24 Kesintisiz Canlı Ekran ve Piyasa Nöbetçisi (`Permanent Screen Sentinel`)
* **Gündüz Seansı (Hafta İçi 09:30 - 18:15):** Midas Atlas BIST ekranını, derinlik kademelerini ve piyasa yapıcı (P.Y.) alış/satış makaslarını izler.
* **Gece & Hafta Sonu Nöbeti:** BIST seansı kapandığı anda sistem otomatik olarak **7/24 Kripto Nöbetine** (`SOL/TL`, `BTC/TL`) geçer.
* **Auto-Resume (Kendi Kendini Yeniden Başlatma):** İnternet kopsa, sunucu kapansa veya sistem yeniden başlasa dahi arka plan denetleyicisi kullanıcıdan komut beklemeden tüm servisleri otomatik ayağa kaldırır.

---

### 3. 🧠 Sabah Otonom Teftiş ve Zeka Güncelleme Protokolü
* **09:15 - 09:35:** Önceki seans işlemlerini denetler, Midas tavan/taban kurallarındaki değişiklikleri hafızaya alır, model karnelerini günceller ve teftiş raporu üretir.
* **09:35 - 09:40:** Açılış öncesi varant ve hisse emirlerinin güncel tavan/taban sınırlarına uygunluğunu doğrular.
* **10:00 - 18:00:** Kesintisiz scalp ve kâr koşturma döngüsü.
* **18:05 - 18:15:** Kapanış seansı mutabakatı ve günlük portföy kütüğü mühürlemesi.

---

### 4. 💻 Çok Katmanlı Ajan ve Model Hiyerarşisi
1. **Baş Ajan (Merkezi Karargah):** Ertuğrul adına stratejik kararları alan, emir dağıtan ve denetleyen ana beyin.
2. **Saha İcra Ajanı (`browser Sentinel`):** Midas Atlas DOM arayüzü ile doğrudan etkileşime girip limit ve piyasa emirlerini milisaniyeler içinde ileten icracı.
3. **Kuantum Tarama Motoru (`five_min_quantum_scout`):** 5 dakikalık periyotlarla BIST 30, dipte kalmış hisseleri (RSI < 30) ve kripto paritelerini tarayan analitik motor.
4. **Yerel Model Zırhı (LM Studio - Port 1234):** Bulut kotalarından bağımsız, çevrimdışı çalışabilen 19 yerel model (`Qwen 2.5 Coder`, `DeepSeek R1`, `Llama 3.1 8B`).

---

## 📂 Dizin ve Dosya Yapısı
```text
ertugrul-yz-alsat-botu/
├── autonomous_brain/
│   ├── core/
│   │   ├── iz_suren_stop_yoneticisi.py          # Wilder ATR-14 İz Süren Stop Algoritması
│   │   ├── kesintisiz_ekran_nobetcisi.py        # 7/24 Ekran ve Piyasa Takip Daemon'ı
│   │   ├── sabah_otonom_ogrenme_ve_teftis_motoru.py # 09:15 Teftiş ve Zeka Güncellemesi
│   │   ├── five_min_quantum_scout_and_trader.py # 5 Dakikalık Otonom Piyasa Tarayıcısı
│   │   ├── seans_rutin_yoneticisi.py            # BIST Seans Saatleri Yöneticisi
│   │   └── quick_crypto_scan.py                 # Canlı Kripto Analiz Scripti
│   └── data/
│       ├── canli_ekran_nobetci_durumu.json      # Anlık Kalp Atışı ve Ekran Durumu
│       └── kesintisiz_ekran_nobetci_log.json    # Nöbetçi Günlüğü
├── core/
│   └── server.py                                # Port 5055 Kokpit ve API Sunucusu
├── data/
│   ├── iz_suren_stop_durumu.json                # Aktif Stop ve Maliyet Kütüğü
│   └── bas_ajan_tum_personel_teftis_raporu.md   # Personel Teftiş Karnesi
└── baslat.bat                                   # Otonom Sistemi Tek Tıkla Başlatan Script
```

---

## ⚖️ YASAL SORUMLULUK REDDİ (LEGAL DISCLAIMER)

> **DİKKAT VE ÖNEMLİ BİLGİLENDİRME:**  
> 
> 1. Bu yazılım, kaynak kodları, algoritmaları ve beraberindeki dokümanlar **yalnızca eğitim, akademik araştırma, veri analitiği ve kişisel yazılım geliştirme amacıyla** hazırlanmıştır.  
> 2. Burada yer alan hiçbir analiz, algoritma, kod parçası, formül, yorum veya simülasyon çıktısı **6362 sayılı Sermaye Piyasası Kanunu ve ilgili mevzuat kapsamında "Yatırım Danışmanlığı" ya da "Yatırım Tavsiyesi" KESİNLİKLE DEĞİLDİR.**  
> 3. Borsa İstanbul (BIST), hisse senetleri, türev araçlar (varantlar, vadeli işlemler) ve kripto para piyasaları **yüksek derecede finansal risk, ani fiyat dalgalanması ve kısmi ya da tamamen anapara kaybı riski** barındırmaktadır.  
> 4. Bu yazılımın gerçek piyasalarda, aracı kurumlarda veya kripto borsalarında kullanılmasından, emir iletiminde meydana gelebilecek olası ağ gecikmelerinden, teknik aksaklıklardan, kaymalardan (slippage), piyasa yapıcı kotasyon değişikliklerinden veya yazılımsal kararlardan doğabilecek **hiçbir doğrudan veya dolaylı maddi/manevi zarardan yazılımın geliştiricisi (Ertuğrul) ve katkıda bulunanlar sorumlu tutulamaz.**  
> 5. Kullanıcı, bu yazılımı çalıştırmakla tüm finansal ve teknik risklerin tamamen kendisine ait olduğunu peşinen kabul etmiş sayılır.

---
*© 2026 Ertuğrul. Tüm hakları saklıdır.*
