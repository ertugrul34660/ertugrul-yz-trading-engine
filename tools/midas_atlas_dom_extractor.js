/**
 * Ertuğrul YZ - Midas Atlas HTML/DOM Canlı Veri Ayıklayıcı ve Gözlemci Motoru
 * (Midas Atlas In-Browser DOM Extractor & Mutation Observer)
 * 
 * Bu script Midas Atlas sayfasında çalıştırıldığında:
 * 1. Sayfanın gereksiz tüm grafik ve görsel ağırlıklarını es geçer.
 * 2. Yalnızca CANLI VERİ KUTUCUKLARINI (Kasa Bakiyesi, Pozisyonlar, Emir Defteri, Fiyat) hedefler.
 * 3. MutationObserver ile DOM'daki sayı değişimlerini milisaniyelik yakalar.
 * 4. Çıktıyı standart 'Ertuğrul YZ Canlı Veri Paketi' (JSON) olarak üretir.
 */

(function () {
    console.log("%c[ERTUĞRUL YZ]%c Midas Atlas Canlı DOM Ayıklayıcı Devrede...", 
        "color: #00E5FF; font-weight: bold; background: #0B0F19; padding: 4px 8px; border-radius: 4px;", 
        "color: #10B981; font-weight: bold;");

    // Canlı veri deposu
    window.__ERTUGRUL_YZ_ATLAS_DATA__ = {
        son_guncelleme: new Date().toLocaleTimeString('tr-TR'),
        kasa: {
            toplam_varlik_tl: "0,00",
            serbest_nakit_tl: "0,00",
            gunluk_degisim_tl: "0,00",
            gunluk_degisim_yuzde: "%0,00"
        },
        pozisyonlar: [],
        bekleyen_emirler: [],
        canli_fiyat_kutusu: {
            sembol: "TYACX.V",
            son_fiyat: "0,43",
            alis: "0,43",
            satis: "0,44",
            hacim: "0"
        }
    };

    /**
     * Midas Atlas DOM Elemanlarını Ayıklama Fonksiyonu
     */
    function ayiklaMidasAtlasVerileri() {
        const data = window.__ERTUGRUL_YZ_ATLAS_DATA__;
        data.son_guncelleme = new Date().toLocaleTimeString('tr-TR');

        try {
            // [ERTUĞRUL YZ HAFIZA HARİTASI]: Önce doğrudan kayıtlı adresleri (Direct Selectors) sorgula! (Gecikme < 1ms)
            const memoryMap = {
                balance: document.querySelector("[data-gtm-handle='header-balance'], div.balance-amount, header span:has-text('₺')"),
                totalEquity: document.querySelector("[data-gtm-handle='total-assets'], header div.total-equity"),
                tyacxRow: document.querySelector("table tbody tr:has-text('TYACX.V'), div[role='row']:has-text('TYACX.V')"),
                ataigRow: document.querySelector("table tbody tr:has-text('ATAIG.V'), div[role='row']:has-text('ATAIG.V')"),
                bid0: document.querySelector("[data-gtm-handle='orderbook-bid-0'], .orderbook-row.bid:first-child"),
                ask0: document.querySelector("[data-gtm-handle='orderbook-ask-0'], .orderbook-row.ask:first-child"),
                sellTab: document.querySelector("[data-gtm-handle='chart-sell'], button:has-text('Satış')"),
                priceInput: document.querySelector("input[inputmode='numeric'], input[name='price']"),
                submitBtn: document.querySelector("button:has-text('Emir ver'), button[data-gtm-handle='submit-order']")
            };

            // 1. Kasa ve Portföy Alanı (Hafızadan Doğrudan)
            if (memoryMap.balance) {
                data.kasa.serbest_nakit_tl = memoryMap.balance.innerText.trim();
            }
            if (memoryMap.totalEquity) {
                data.kasa.toplam_varlik_tl = memoryMap.totalEquity.innerText.trim();
            }

            // 2. Pozisyonlar (Hafızadan Doğrudan)
            if (memoryMap.tyacxRow) {
                const cells = memoryMap.tyacxRow.querySelectorAll('td, div[role="cell"]');
                if (cells.length >= 3) {
                    data.canli_fiyat_kutusu.son_fiyat = cells[3] ? cells[3].innerText.trim() : "0,43";
                }
            }
            if (memoryMap.bid0 && memoryMap.ask0) {
                data.canli_fiyat_kutusu.alis = memoryMap.bid0.innerText.trim();
                data.canli_fiyat_kutusu.satis = memoryMap.ask0.innerText.trim();
            }

            // Hafıza adresi bulunamazsa yedek tarama:
            if (!memoryMap.balance || !memoryMap.tyacxRow) {
                const allElements = document.querySelectorAll('div, span, p, h1, h2, h3');
                allElements.forEach(el => {
                    const text = el.innerText ? el.innerText.trim() : "";
                    if ((text.includes('Hesap Değeri') || text.includes('Toplam Varlık')) && el.nextElementSibling) {
                        const val = el.nextElementSibling.innerText.trim();
                        if (val.includes('₺') || /\d/.test(val)) data.kasa.toplam_varlik_tl = val;
                    }
                    if ((text.includes('Alım Gücü') || text.includes('Serbest Nakit') || text.includes('Kullanılabilir Bakiye')) && el.nextElementSibling) {
                        const val = el.nextElementSibling.innerText.trim();
                        if (val.includes('₺') || /\d/.test(val)) data.kasa.serbest_nakit_tl = val;
                    }
                });
            }
                    const val = el.nextElementSibling.innerText.trim();
                    if (val.includes('₺') || /\d/.test(val)) {
                        data.kasa.serbest_nakit_tl = val;
                    }
                }
            });

            // 2. Pozisyonlar Tablosunu Ayıkla (TYACX.V, ATAIG.V vb.)
            const rows = document.querySelectorAll('tr, [role="row"], div[class*="table-row"], div[class*="TableRow"]');
            const pozisyonListesi = [];
            
            rows.forEach(row => {
                const rowText = row.innerText || "";
                if (rowText.includes('.V') || rowText.includes('TYACX') || rowText.includes('ATAIG') || rowText.includes('ANIMY') || rowText.includes('IVIJI')) {
                    // Sembol, adet ve fiyatı parse et
                    const cells = row.querySelectorAll('td, div[class*="cell"], div[class*="Cell"], span');
                    const cellTexts = Array.from(cells).map(c => c.innerText.trim()).filter(t => t.length > 0);
                    
                    if (cellTexts.length >= 3) {
                        pozisyonListesi.push({
                            ham_satir: cellTexts.slice(0, 6).join(' | ')
                        });
                    }
                }
            });

            if (pozisyonListesi.length > 0) {
                data.pozisyonlar = pozisyonListesi;
            }

            // 3. Varant Canlı Fiyat & Emir Kutusu Ayıkla
            // Seçili hissenin büyük fiyat başlığını bul
            const priceHeaders = document.querySelectorAll('h1, h2, [data-testid*="price"], [class*="Price"], [class*="price"]');
            priceHeaders.forEach(ph => {
                const txt = ph.innerText ? ph.innerText.trim() : "";
                if (/^0,\d\d/.test(txt) || /^₺\s*0,\d\d/.test(txt)) {
                    data.canli_fiyat_kutusu.son_fiyat = txt.replace('₺', '').trim();
                }
            });

            // Konsola temiz bir özet yaz
            // console.table(data.kasa);
            return data;

        } catch (err) {
            console.error("[ERTUĞRUL YZ] Ayıklama hatası:", err);
            return data;
        }
    }

    // İlk taramayı yap
    const ilkVeri = ayiklaMidasAtlasVerileri();
    console.log("[ERTUĞRUL YZ] İlk Canlı Veri Paketi Hazır:", ilkVeri);

    // 4. Arka Planda Canlı DOM Takibi (MutationObserver)
    // Sayfada herhangi bir fiyat veya bakiye değiştiği anda otomatik tetiklenir
    let debounceTimer = null;
    const observer = new MutationObserver(function (mutations) {
        if (debounceTimer) clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            const guncelVeri = ayiklaMidasAtlasVerileri();
            // Özel Event Yayınla (Arka plan botu veya harici panel dinleyebilir)
            window.dispatchEvent(new CustomEvent('ErtugrulYzAtlasLiveTick', { detail: guncelVeri }));
        }, 300);
    });

    // Sayfa gövdesini izlemeye al
    observer.observe(document.body, {
        childList: true,
        subtree: true,
        characterData: true
    });

    console.log("%c[ERTUĞRUL YZ]%c Canlı DOM Nöbetçisi Arka Planda Dinlemede! (MutationObserver Aktif)", 
        "color: #00E5FF; font-weight: bold; background: #0B0F19;", "color: #10B981;");
})();
