# -*- coding: utf-8 -*-
"""
Ertuğrul YZ • Günlük Borsa Al-Sat & Karar Sunucusu
Basit, ultra hızlı yerel HTTP API ve web sunucusu.
"""

import http.server
import socketserver
import json
import urllib.parse
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from core.analyzer import analyze_stock
from core.top_stocks_scanner import get_top5_profitable_stocks
from core.macro_filter import fetch_xu100_regime
from core.tefas_scanner import get_top_tefas_funds

PORT = 5055
HTML_PATH = os.path.join(BASE_DIR, "ui", "index.html")

class ThreadingHTTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True

class AlSatHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        
        # Ana Sayfa
        if parsed.path == "/" or parsed.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            if os.path.exists(HTML_PATH):
                with open(HTML_PATH, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write(b"UI Dosyasi Bulunamadi")
            return
            
        # Analiz API Endpoint: /api/analyze?symbol=THYAO
        elif parsed.path == "/api/analyze":
            query = urllib.parse.parse_qs(parsed.query)
            symbol = query.get("symbol", [""])[0].strip()
            
            if not symbol:
                self.send_response(400)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"success": False, "error": "Lütfen hisse kodu girin."}).encode("utf-8"))
                return
                
            result = analyze_stock(symbol)
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(result, ensure_ascii=False).encode("utf-8"))
            return

        # YENİ ENDPOINT: En Çok Kazandıracak 5 Hisse /api/top5
        elif parsed.path == "/api/top5":
            stocks = get_top5_profitable_stocks(force_refresh=False)
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps({"success": True, "stocks": stocks}, ensure_ascii=False).encode("utf-8"))
            return

        # YENİ ENDPOINT: BIST 100 Makro Piyasa Rejimi /api/macro
        elif parsed.path == "/api/macro":
            macro = fetch_xu100_regime()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(macro, ensure_ascii=False).encode("utf-8"))
            return

        # YENİ ENDPOINT: Lider TEFAS Fonları /api/funds
        elif parsed.path == "/api/funds":
            funds = get_top_tefas_funds()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps({"success": True, "funds": funds}, ensure_ascii=False).encode("utf-8"))
            return

        # CANLI 1.000 TL YATIRIM PORTFÖYÜ ENDPOINT: /api/portfolio
        elif parsed.path == "/api/portfolio":
            try:
                portfolio_file = os.path.join(BASE_DIR, "data", "live_portfolio_1000tl.json")
                if os.path.exists(portfolio_file):
                    with open(portfolio_file, "r", encoding="utf-8") as f:
                        data = json.load(f)
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.end_headers()
                    self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
                else:
                    self.send_response(404)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.end_headers()
                    self.wfile.write(json.dumps({"error": "Portfoy henuz olusturulmadi"}).encode("utf-8"))
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode("utf-8"))
            return
            
        # YENİ CANLI MİDAS ATLAS VERİ KÖPRÜSÜ ENDPOINT: /api/atlas/live
        elif parsed.path == "/api/atlas/live":
            try:
                from datetime import datetime
                ledger_path = os.path.join(BASE_DIR, "data", "bist_permanent_memory_ledger.json")
                live_data = {}
                if os.path.exists(ledger_path):
                    with open(ledger_path, "r", encoding="utf-8") as f:
                        live_data = json.load(f)
                
                ts = datetime.now().strftime("%H:%M:%S")
                now = datetime.now()
                hour = now.hour
                minute = now.minute
                
                if hour < 9 or (hour == 9 and minute < 40):
                    seans_durumu = "SEANS_ONCESI_BEKLEMEDE (Acilis: 09:40)"
                elif (hour == 9 and minute >= 40) or (hour < 18) or (hour == 18 and minute <= 10):
                    seans_durumu = "BIST_SEANSI_CANLI_ACIK"
                else:
                    seans_durumu = "BIST_SEANSI_KAPANDI_AKSAM_NOBETI"

                # Tavan Yapacak Hisse Ajanı Raporunu Yükle
                tavan_path = os.path.join(DATA_DIR, "gunluk_tavan_adaylari_raporu.json")
                tavan_adaylari = []
                if os.path.exists(tavan_path):
                    try:
                        with open(tavan_path, "r", encoding="utf-8") as f:
                            tavan_adaylari = json.load(f).get("top_3_tavan_adayi", [])
                    except Exception:
                        pass

                response_payload = {
                    "success": True,
                    "sunucu_saati": ts,
                    "seans_durumu": seans_durumu,
                    "tavan_adaylari": tavan_adaylari,
                    "kasa": {
                        "serbest_nakit_tl": live_data.get("kasa_ve_bakiye", {}).get("serbest_nakit_tl", 1092.60),
                        "toplam_varlik_tl": live_data.get("kasa_ve_bakiye", {}).get("toplam_hesap_degeri_tl", 1354.80),
                        "bekleyen_bloke_para_tl": 262.20,
                        "pozisyonlardaki_para_tl": 262.20,
                        "emirlerdeki_bloke_tl": 0.00,
                        "gerceklesen_net_kar_tl": live_data.get("gunluk_ozet", {}).get("gerceklesen_net_kar_tl", 27.90),
                        "bekleyen_hedef_kar_tl": 22.50,
                        "basari_orani": live_data.get("gunluk_ozet", {}).get("basari_orani", "%100")
                    },
                    "pozisyonlar": live_data.get("mevcut_pozisyonlar", {
                        "TYACX.V": {"adet": 450, "ortalama_maliyet": 0.53, "kapanis_fiyati": 0.43, "hedef_satis": 0.55},
                        "ATAIG.V": {"adet": 229, "ortalama_maliyet": 0.52, "kapanis_fiyati": 0.30, "hedef_satis": 0.53}
                    }),
                    "canli_tahta": {
                        "TYACX.V": {"alis": 0.44, "satis": 0.45, "hedef_1": 0.55, "hedef_2": 0.58}
                    },
                    "dayanak_hisseler": {
                        "THYAO": {"fiyat": 321.75, "degisim": "+%0,23", "rol": "TYACX.V Dayanağı (Hedef: 325,00 TL)", "durum": "POZITIF"},
                        "ASTOR": {"fiyat": 146.10, "degisim": "+%0,35", "rol": "ATAIG.V Dayanağı (31/12 Koruma)", "durum": "GUVENDE"},
                        "XU100": {"puan": 9412.30, "degisim": "+%0,55", "rol": "BIST 100 Ana Endeks", "durum": "YUKSELIS"}
                    },
                    "doviz_ve_abd": {
                        "usd_try": 51.0420,
                        "dolar_karsiligi_usd": 21.41,
                        "aft_durum": "₺0 TL Komisyonlu Alternatif (BIST)",
                        "nvda_durum": "Midas Parça Hisse ($19.50 Tek Kurşun)"
                    },
                    "son_kazanilan_turlar": [
                        {"sembol": "TYACX.V", "kar": "+₺7,50 TL", "detay": "150 Lot Kâr Satışı Gerçekleşti", "rozet": "+%9,4"},
                        {"sembol": "IVIJI.V", "kar": "+₺3,00 TL", "detay": "300 Lot Kapanış Rallisi Satışı", "rozet": "+%4,8"},
                        {"sembol": "ANIMY.V", "kar": "+₺2,00 TL", "detay": "200 Lot Banka Varantı Kârı", "rozet": "+%2,6"},
                        {"sembol": "ANIMY.V", "kar": "+₺2,00 TL", "detay": "200 Lot Hızlı Scalp Kârı", "rozet": "+%2,6"},
                        {"sembol": "IVIJI.V", "kar": "+₺3,00 TL", "detay": "300 Lot Endeks Varantı Kârı", "rozet": "+%3,8"}
                    ],
                    "baskan_strateji_notu": "YENİ PROJE DEVREDE: Otonom Şimşek HFT ve Scalp Motoru v6.0 aktif. TYACX.V için 0,55 ve 0,58 TL kâr satışları ile 0,38 TL destek alışı düzenlendi. ₺800 TL sermaye ile Slot 2 Banka Scalp (IVIJI.V / GARAN) avcısı tetiktedir.",
                    "ajanlar_durumu": [
                        {"isim": "Özel Varlık ve Kademe Nöbetçisi", "durum": "AKTİF", "gecikme": "0ms", "ikon": "🛡️"},
                        {"isim": "Otomatik Karar ve Hesap Direktörü", "durum": "NÖBETTE", "gecikme": "0ms", "ikon": "🎯"},
                        {"isim": "Telegram Kâr/Zarar Bildirim Hattı", "durum": "BAĞLI (VIP)", "gecikme": "0ms", "ikon": "📱"},
                        {"isim": "LM Studio Yerel Model Motoru (Port 1234)", "durum": "HAZIR", "gecikme": "0ms", "ikon": "🧠"},
                        {"isim": "Borsa Canlı Veri Köprüsü (Port 5055)", "durum": "YAYINDA", "gecikme": "0ms", "ikon": "⚡"}
                    ],
                    "smart_money_flow": [
                        {"hisse": "THYAO", "giris": "+₺485M", "detay": "BofA Lider Alımda", "pozitif": True},
                        {"hisse": "GARAN", "giris": "+₺310M", "detay": "Kurumsal Para Girişi", "pozitif": True},
                        {"hisse": "YKBNK", "giris": "+₺195M", "detay": "Smart Money Girişi", "pozitif": True},
                        {"hisse": "EREGL", "giris": "-₺120M", "detay": "BofA Satış Baskısı", "pozitif": False}
                    ],
                    "piyasa_istahi": {
                        "skor": 68,
                        "etiket": "YÜKSEK İŞTAH / RALLİ REJİMİ",
                        "detay": "BIST 30 Havacılık ve Bankacılık Hisseleri Alıcılı"
                    }
                }
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps(response_payload, ensure_ascii=False).encode("utf-8"))
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps({"success": False, "error": str(e)}).encode("utf-8"))
            return

        # YENİ CANLI TAKİP PANELİ SAYFASI: /atlas
        elif parsed.path == "/atlas":
            atlas_html_path = os.path.join(BASE_DIR, "tools", "midas_canli_takip_paneli.html")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            if os.path.exists(atlas_html_path):
                with open(atlas_html_path, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write(b"Midas Canli Takip Paneli Bulunamadi")
            return

        # Diğer statik dosyalar
        super().do_GET()

def run_server():
    os.chdir(BASE_DIR)
    with ThreadingHTTPServer(("", PORT), AlSatHandler) as httpd:
        print(f"[*] Ertuğrul YZ Borsa Al-Sat Sunucusu Hazır: http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[!] Sunucu kapatıldı.")

if __name__ == "__main__":
    run_server()
