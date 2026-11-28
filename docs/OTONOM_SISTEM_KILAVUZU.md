# 🦅 Ertuğrul YZ — Tam Otonom Borsa, Varant & Kripto Alım-Satım Sistemi Kılavuzu

**Sürüm:** `2.4.1`  
**Holding Kademesi:** `2. Kat — Sermaye, Finans, Borsa & Ticaret`  
**Marka ve İmza:** `Ertuğrul YZ`  
**Tescil Tarihi:** `20 Kasım 2026`

---

## 1. Sistemin Amacı ve Mimarisi
Bu sistem; Yönetim Kurulu Başkanı'nın (Kullanıcı) bilgisayar başında bulunmadığı durumlarda dahi, **Midas Atlas Webview**, **Borsa İstanbul (BIST 30)** ve **Kripto Varlık Piyasaları** üzerinde **sıfır zararla, yüksek frekanslı mikro-bileşik getiri (scalping)** üretmek üzere tasarlanmış tam otonom bir kuant ekosistemidir.

---

## 2. Kilitlenmiş Altın Kurallar

1. **Anında Kâr Satışı Bağlama:** Her gerçekleşen alım emrinin peşine **derhal ve beklemeden +1 kademe (+%1,70 - +%1,85)** limit kâr satış emri bağlanır.
2. **Asla Zararına Satış Yapmama (`no_loss_selling_rule: true`):** Fiyat düşse veya platform tavanı kısıtlasa dahi maliyetin altından hiçbir satış yapılmaz. Pozisyon sıfır zararla başabaş veya kâr seviyesine gelene kadar güvenle taşınır (Örn: `ATAIG.V` varantı).
3. **Kasa Güvence Kalkanı:** Kasadaki likit sermayenin asla %100'ü tek bir varlığa veya kademeye bağlanmaz. Minimum **%25 - %40 serbest nakit kalkanı** kriz ve derin dip fırsatları için daima hazır tutulur.
4. **Sıfır Gecikme ve Ekran Resmi Yasağı:** İşlemlerde gereksiz ekran görüntüsü alma veya yapıt üretme ile vakit kaybedilmez; doğrudan hafif, hızlı, sayısal veri ve canlı emir iletimine odaklanılır.
5. **Dinamik Piyasa Uyumu:** Eğer piyasa fiyatı yukarı fırlar veya kademe kayarsa (`drift >= 0.02 TL`), `order-adjuster-architect` pasif kalan emri iptal eder, nakdi serbest bırakır ve güncel en iyi piyasa yapıcı alış kademesine emir zincirini yeniden kurar.
6. **Sessiz Telegram Protokolü (Kullanıcı Talimatı):** Her küçük işlem veya rutin adım için Telegram'dan bildirim gönderilmez; sistem arka planda sessiz sedasız kârları toplar. Yalnızca büyük seans özeti, kritik kırılımlar veya doğrudan talep edildiğinde bildirim sunulur.

---

## 3. Görev Yapan Otonom Ajanlar ve Motorlar

| Ajan / Motor | Konum / Dosya | Görev ve Yetki |
| :--- | :--- | :--- |
| **`predictive-scenario-strategist`** | `core/predictive_10_step_scenario_engine.py` (`task-4967`) | Piyasanın **en az 10 işlem ilerisini (3 ana senaryo, 1024 dal)** 60 saniyede bir simüle eder. İflas riskini matematiksel olarak %0'a kilitler. |
| **`order-adjuster-architect`** | `core/dynamic_order_adjuster_daemon.py` | Tahta kademesi kaydığında eski emirleri iptal edip güncel piyasa yapıcı kotasyonuna göre emirleri yeniden oluşturur. |
| **`autonomous-floor-trader`** | `webview_browser` (`agent-tab-3` / `agent-tab-5`) | Midas Atlas dahili arayüzünde canlı emir ileten, iptal eden ve kâr satışlarını bağlayan icra organı. |
| **`bist-order-sentinel`** | `core/bist_continuous_research_and_order_sentinel.py` (`task-4628`) | 15 saniyede bir BIST 30, THYAO, ASTOR fiyatlarını tarar. |
| **`chief-investment-scout`** | `core/autonomous_24_7_investment_scout.py` (`task-4605`) | 7/24 BIST ve Kripto radarını izler, sinyalleri değerlendirir. |
| **`periyodik-seans-nobetcisi`** | `schedule` cron (`task-4919`) | Her 2 dakikada bir otomatik tetiklenerek Midas Atlas'ta emir ve pozisyon denetimi yapar. |

---

## 4. Dosya ve Kütük Haritası

* `start_autonomous_trading_system.bat` : Tüm otonom motorları arka planda başlatan tek tıkla başlatıcı.
* `autonomous_system_manifest.json` : Sistemin resmi kimliği, kuralları ve durum manifestosu.
* `autonomous_brain/memory/bist_order_watchlist.json` : Gerçekleşen işlemler, aktif bekleyen emirler ve kasa bakiyesi kütüğü.
* `autonomous_brain/memory/predictive_10_step_scenario_matrix.json` : 10 adımlık kuant senaryo matrisi.
* `autonomous_brain/memory/dynamic_order_adjuster_plan.json` : Dinamik emir düzenleme ve uyum planı.
* `autonomous_brain/memory/scout_market_radar.json` : 7/24 piyasa istihbarat ve sinyal radarı.

---

## 5. Canlı Performans Özeti (20 Kasım 2026)
* **Tamamlanan Scalp Sayısı:** 5 Tur
* **Başarı Oranı:** **%100** (5 İşlemde 5 Kazanç)
* **Toplam Realize Edilen Kâr:** **`+₺7,40 TL`**
* **Sermaye Büyümesi:** `₺304,70 TL` ➔ **`₺312,10 TL`**
* **Bekleyen Emir Ağı:** 150 adet @ `₺0,5800` Alış, 140 adet @ `₺0,5500` Alış, 130 adet @ `₺0,5400` Alış.
* **Kasa Kalkanı:** `₺77,90 TL` serbest nakit güvende.

---
*Ertuğrul YZ Holding Kuant ve Finans Teknolojileri Karargahı tarafından tescil edilip mühürlenmiştir.*
