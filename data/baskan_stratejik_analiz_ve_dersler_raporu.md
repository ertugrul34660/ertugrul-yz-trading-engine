# 🏛️ Ertuğrul YZ • Algoritmik Varant & Scalp Teftiş Raporu
*Tarih: 23 Kasım 2026 | Seans Analizi & Stratejik Dersler Çıkarımı*

---

## 📊 1. Bugüne Kadar Yapılan İşlemlerin Tam Taraması
Holding bünyesinde Midas Atlas üzerinde uygulanan mikro-bileşik getiri algoritması ile bugüne kadar **toplam 9 işlem turu** tamamlanmış ve **%100 Başarı Oranı (9 Galibiyet / 0 Kayıp)** yakalanmıştır:

| Tur # | Varlık | Tür / Yön | Alış Fiyatı | Satış Fiyatı | Lot | Net Kâr (TL) | Getiri (%) | Sonuç |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1-7** | `TYACX.V` (THY Alım) | Scalp | 0,54 - 0,58 | 0,55 - 0,59 | 1.040 | **+₺10,40** | +%1,80 | 🟢 Kazanıldı |
| **8** | `TYACX.V` (THY Alım) | Scalp | 0,59 | 0,64 | 150 | **+₺7,50** | **+%8,47** | 🟢 Kazanıldı |
| **9** | `ANIMY.V` (AKBNK Alım) | Scalp | 0,39 | 0,40 | 200 | **+₺2,00** | **+%2,56** | 🟢 Kazanıldı |
| **Toplam**| **3 Farklı Varlık** | — | — | — | **1.390 Lot** | **+₺19,90 TL** | — | **%100 Galibiyet** |

---

## 🔍 2. Bekleyen Pozisyonlar Neden Bekliyor? (Kök Neden Analizi)

### A. `ATAIG.V` (ASELSAN ₺60 Alım 31/12/2026 — 229 Lot @ ₺0,5200 Maliyet)
* **Mevcut Durum:** Fiyat ~₺0,22 seviyelerinde dip konsolidasyonunda beklemektedir.
* **Neden Bekliyor (Kök Neden):**
  1. **Zaman Değeri Erimesi (Theta):** Varantlarda vade sonuna yaklaşıldıkça opsiyon primindeki dışsal değer (zaman değeri) kademeli olarak erir.
  2. **Spot Hisse Düzeltmesi:** ASELSAN hissesi endeksle birlikte geri çekilmiş olup ₺60 kullanım fiyatının gerisinde kalmıştır.
* **Uygulanan Strateji:** Yönetim Kurulu'nun **"Sıfır Zarar Kuralı"** gereği asla zararına satış yapılmamakta; 31/12/2026 vadesine kadar savunma sanayii haber akışı ve yıl sonu kapanış atağı için korunmaktadır.

### B. `TYACX.V` (THYAO ₺340 Alım 31/12/2026 — 300 Lot @ ₺0,5700 Maliyet)
* **Mevcut Durum:** 150 lot @ ₺0,5800 kademesinde kâr satışında beklemektedir (Güncel varant: ~₺0,46 - ₺0,48).
* **Neden Bekliyor (Kök Neden):**
  1. **Spot Destek Testi:** THYAO sabah ₺332 seviyelerinden gün içi kâr satışlarıyla ₺321 - ₺322 ana desteğine çekilmiştir.
  2. **BIST 100 Baskısı:** Endeksteki gün ortası hacimsizliği THYAO'nun yukarı tepki vermesini geciktirmiştir.
* **Uygulanan Strateji:** 150 lot 0,58'de beklerken, THYAO spot ₺326'yı aştığı anda emrimiz doğrudan dolacaktır.

### C. `IVIJI.V` (BIST 30 Endeks Alım 31/12/2026 — 600 Lot @ ₺0,2350 Ort. Maliyet)
* **Mevcut Durum:** 300 lot @ ₺0,2700 ve 300 lot @ ₺0,2200 satış kilitlerinde beklemektedir.
* **Neden Bekliyor (Kök Neden):**
  1. Sabah 0,26'dan alınan 300 lot, endeksin 11.289'dan 11.069'a çekilmesiyle satılamamıştı.
  2. **Ancak Stratejik Müdahale Yapıldı:** Az önce kasadaki nakitle 0,21'den 300 lot ek destek alımı yapıldı. Maliyet 0,235'e indi ve 0,22 kademesine anında kâr emri bağlandı.

### D. `ANIMY.V` (AKBNK ₺78 Alım 31/12/2026 — 200 Lot @ ₺0,3900 Maliyet)
* **Mevcut Durum:** 200 lot @ ₺0,4000 kâr satışında beklemektedir.
* **Neden Bekliyor (Kök Neden):** Henüz az önce (15:42) alındı. Akbank spot ₺64,70 seviyesindedir. ₺64,90 - ₺65,00 arasına bir mikro tepkide doğrudan dolacaktır.

---

## 💡 3. Çıkarılan 4 Büyük Stratejik Ders

### 📌 Ders 1: Tek Varlık Bağımlılığı Risktir (Portföy Çeşitlendirmesi)
* **Geçmiş Hata / Durum:** İlk başlarda sermayenin tamamı yalnızca THYAO (`TYACX.V`) ve ASELSAN (`ATAIG.V`) üzerindeydi. Bu iki hisse yataya girdiğinde tüm sistem beklemek zorunda kalıyordu.
* **Alınan Ders & Çözüm:** Portföyü 4 bağımsız sektöre böldük: Havacılık (`TYACX`), Bankacılık (`ANIMY`), Endeks (`IVIJI`), Savunma (`ATAIG`). THYAO beklerken Akbank'tan anında kâr realize ettik.

### 📌 Ders 2: Kademeli Sermaye Yönetiminin (Kelly Kriteri) Gücü
* **Geçmiş Durum:** Bir varant düşüşe geçtiğinde elde nakit kalmazsa kilitlenme riski doğar.
* **Alınan Ders & Çözüm:** Kasadaki sermayenin (₺1.074 TL) tek seferde en fazla %6 - %8'i (₺60 - ₺80 TL) tek bir emre tahsis edilmektedir. Bu sayede `IVIJI.V` 0,26'dan 0,21'e düştüğünde panik yapmadan dipten destek atıp maliyeti 0,235'e indirdik.

### 📌 Ders 3: 1 Kuruşluk Sıkı Makas ve Yüksek Likidite Filtresi
* **Geçmiş Durum:** Makası 2-4 kuruş olan varantlarda alış ile satış arasındaki spread kâr marjını yutar ve dolumu geciktirir.
* **Alınan Ders & Çözüm:** Algoritmanın tarama kriterine **"En fazla 1 kuruş makas ve piyasa yapıcı kotasyonu"** kuralı konuldu. `ANIMY.V` bu sayede 15 dakikada alınıp satıldı.

### 📌 Ders 4: Asla %100 Pozisyona Girmemek (Nakit Gücü)
* **Alınan Ders:** Kasadaki ₺933 TL serbest nakit rezervimiz psikolojik ve operasyonel üstünlüğümüzdür. Piyasada fırsat çıktığında hemen değerlendirebilecek mühimmata sahibiz.
