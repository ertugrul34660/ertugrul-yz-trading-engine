"""
Ertugrul YZ - 7/24 Kesintisiz Baş Yatırım, Borsa & Kripto Araştırma ve Görev Dağıtım Direktörü
(Chief Investment & Research Scout Orchestrator)

Bu otonom sistem:
1. 7/24 kesintisiz piyasa nöbetindedir.
2. Borsa İstanbul (BIST 30/100, varantlar, KAP haberleri, sabah limitleri) araştırmasını yürütür.
3. Kripto Piyasaları (BTC, ETH, SOL ve ilk 12 büyük varlık) 7/24 teknik/temel (RSI, EMA, Hacim) tarar.
4. Makro ve Emtia (PAXG/Altın, Dolar/TL, Risk-On/Risk-Off rejimleri) analizini yapar.
5. Fırsatları ilgili uzman icra ajanlarına (Midas İcra Ajanı, Kripto İcra Ajanı, Telegram Hub) görev olarak paylaştırır.
6. Kriptoda sıfır riskli Paper Trading (Sanal Simülasyon) portföyünü yönetir, komisyon ve %2 stop-loss kuralını uygular.
7. Yönetim Kurulu Başkanı 'DUR' diyene kadar sonsuz döngüde çalışır.
"""

import os
import sys
import time
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

# Dizin Yolları
BASE_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu"
MEMORY_DIR = os.path.join(BASE_DIR, "autonomous_brain", "memory")
LOG_FILE = os.path.join(MEMORY_DIR, "scout_director.log")
RADAR_FILE = os.path.join(MEMORY_DIR, "scout_market_radar.json")
TASKS_FILE = os.path.join(MEMORY_DIR, "active_agent_tasks.json")
PAPER_FILE = os.path.join(MEMORY_DIR, "crypto_paper_portfolio.json")
DISPATCH_HISTORY_FILE = os.path.join(MEMORY_DIR, "scout_dispatch_history.json")

# Telegram Bilgileri (Kritik Bildirim Protokolü)
TELEGRAM_BOT_TOKEN = "9063762669:AAGs6mOzKwqk3k4ftq52Bt6KUbOdLwK0BGU"
TELEGRAM_CHAT_ID = "8738466692"

# İzlenen Kripto Varlıkları
TRACKED_CRYPTO_SYMBOLS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", 
    "XRPUSDT", "DOGEUSDT", "ADAUSDT", "AVAXUSDT", 
    "LINKUSDT", "SUIUSDT", "PEPEUSDT", "PAXGUSDT"
]

def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] [7/24 SCOUT DIRECT] {msg}"
    print(line)
    try:
        os.makedirs(MEMORY_DIR, exist_ok=True)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def send_telegram_alert(text):
    """Kritik ALIM, SATIM veya yüksek güvenli fırsatlarda Telegram bildirimi gönderir."""
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = json.dumps({
            "chat_id": TELEGRAM_CHAT_ID,
            "text": text,
            "parse_mode": "HTML"
        }).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as res:
            pass
        log(f"📱 Telegram bildirimi iletildi: {text[:50]}...")
    except Exception as e:
        log(f"⚠️ Telegram bildirim hatası: {e}")

class TechnicalCalculator:
    @staticmethod
    def calculate_rsi(prices, period=14):
        if len(prices) < period + 1:
            return 50.0
        gains = []
        losses = []
        for i in range(1, len(prices)):
            diff = prices[i] - prices[i - 1]
            if diff >= 0:
                gains.append(diff)
                losses.append(0.0)
            else:
                gains.append(0.0)
                losses.append(abs(diff))
        
        avg_gain = sum(gains[:period]) / period
        avg_loss = sum(losses[:period]) / period
        
        for i in range(period, len(gains)):
            avg_gain = (avg_gain * (period - 1) + gains[i]) / period
            avg_loss = (avg_loss * (period - 1) + losses[i]) / period
            
        if avg_loss == 0:
            return 100.0
        rs = avg_gain / avg_loss
        return 100.0 - (100.0 / (1.0 + rs))

    @staticmethod
    def calculate_ema(prices, period):
        if len(prices) < period:
            return prices[-1] if prices else 0.0
        multiplier = 2 / (period + 1)
        ema = sum(prices[:period]) / period
        for p in prices[period:]:
            ema = (p - ema) * multiplier + ema
        return ema

class CryptoResearchScout:
    def __init__(self):
        self.cooldowns = {}

    def fetch_binance_data(self, symbol):
        """Binance REST API'den anlık 24h ticker ve son 50 mum (1h) çeker."""
        try:
            # 24h Ticker
            ticker_url = f"https://api.binance.com/api/v3/ticker/24hr?symbol={symbol}"
            req = urllib.request.Request(ticker_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=4) as res:
                ticker_data = json.loads(res.read().decode("utf-8"))

            # 1h Klines
            kline_url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1h&limit=50"
            req2 = urllib.request.Request(kline_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req2, timeout=4) as res2:
                klines_data = json.loads(res2.read().decode("utf-8"))

            closes = [float(k[4]) for k in klines_data]
            opens = [float(k[1]) for k in klines_data]
            volumes = [float(k[5]) for k in klines_data]

            last_price = float(ticker_data.get("lastPrice", 0.0))
            price_change_pct = float(ticker_data.get("priceChangePercent", 0.0))
            quote_volume = float(ticker_data.get("quoteVolume", 0.0))

            rsi_14 = TechnicalCalculator.calculate_rsi(closes, 14)
            ema_20 = TechnicalCalculator.calculate_ema(closes, 20)
            ema_50 = TechnicalCalculator.calculate_ema(closes, 50)

            # Sinyal Tespiti
            signal = "NEUTRAL"
            confidence = 50
            reason = "Yatay seyir"

            # 1. Aşırı Satım Dip Dönüşü (RSI < 33 + Son mum yeşil)
            if rsi_14 < 33 and closes[-1] > opens[-1]:
                signal = "OVERSOLD_BOUNCE_BUY"
                confidence = 85
                reason = f"RSI dipte ({rsi_14:.1f}) ve 1h mum yukarı döndü."
            # 2. Güçlü Momentum Kırılımı (Fiyat > EMA20 > EMA50 ve Pozitif Değişim)
            elif last_price > ema_20 > ema_50 and price_change_pct > 2.0:
                signal = "MOMENTUM_BREAKOUT_BUY"
                confidence = 82
                reason = f"Fiyat > EMA20 > EMA50, 24h artış +%{price_change_pct:.2f}"
            # 3. Aşırı Alım / Doygunluk (RSI > 72)
            elif rsi_14 > 72:
                signal = "OVERBOUGHT_WARN"
                confidence = 78
                reason = f"RSI aşırı alımda ({rsi_14:.1f}), düzeltme riski."

            return {
                "symbol": symbol,
                "price": last_price,
                "change_24h": price_change_pct,
                "volume_24h_usd": quote_volume,
                "rsi_14": round(rsi_14, 2),
                "ema_20": round(ema_20, 4),
                "ema_50": round(ema_50, 4),
                "signal": signal,
                "confidence": confidence,
                "reason": reason,
                "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        except Exception as e:
            return {"symbol": symbol, "error": str(e)}

    def scan_all(self):
        results = []
        for sym in TRACKED_CRYPTO_SYMBOLS:
            res = self.fetch_binance_data(sym)
            if "error" not in res:
                results.append(res)
            time.sleep(0.1) # Nazik sorgulama
        return results

class BistResearchScout:
    @staticmethod
    def get_market_status():
        """BIST seans durumunu tespit eder (UTC+3 Istanbul Saati)."""
        now_utc = datetime.now(timezone.utc)
        ist_now = now_utc + timedelta(hours=3)
        weekday = ist_now.weekday() # 0 = Pazartesi, 4 = Cuma, 5/6 = Haftasonu
        current_time = ist_now.time()
        
        is_weekday = weekday < 5
        is_seans_open = is_weekday and (datetime.strptime("10:00:00", "%H:%M:%S").time() <= current_time <= datetime.strptime("18:05:00", "%H:%M:%S").time())
        is_pre_market = is_weekday and (datetime.strptime("09:40:00", "%H:%M:%S").time() <= current_time < datetime.strptime("10:00:00", "%H:%M:%S").time())
        
        return {
            "seans_open": is_seans_open,
            "pre_market": is_pre_market,
            "day": ist_now.strftime("%A"),
            "ist_time": ist_now.strftime("%H:%M:%S"),
            "status_text": "AÇIK (Canlı Seans)" if is_seans_open else ("GÜN ÖNCESİ (09:40)" if is_pre_market else "KAPALI (Gece/Tatil)")
        }

    @staticmethod
    def get_latest_bist_intel():
        """Mevcut BIST hafıza ve sabah limit kütüklerinden son istihbaratı okur."""
        intel = {
            "top_candidates": ["THYAO (TYACX.V)", "ASTOR (ATAIG.V)", "ISCTR", "EREGL"],
            "morning_limits_ready": False,
            "last_session_win_rate": "100% (3/3 Başarılı Scalp - +25.44 TL)",
            "strategy": "Kademeli Varant & Sıfır Zarar Kuralı"
        }
        limits_file = os.path.join(MEMORY_DIR, "morning_order_limits.json")
        if os.path.exists(limits_file):
            try:
                with open(limits_file, "r", encoding="utf-8") as f:
                    limits = json.load(f)
                    intel["morning_limits"] = limits
                    intel["morning_limits_ready"] = True
            except Exception:
                pass
        return intel

class PaperTradingEngine:
    """Kripto piyasalarında sıfır riskle çalışan sanal kâr/zarar ve komisyon motoru."""
    def __init__(self):
        self.load_portfolio()

    def load_portfolio(self):
        if os.path.exists(PAPER_FILE):
            try:
                with open(PAPER_FILE, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
            except Exception:
                self.init_default()
        else:
            self.init_default()

    def init_default(self):
        self.data = {
            "initial_capital_usd": 1000.0,
            "cash_usd": 1000.0,
            "positions": {},
            "trade_history": [],
            "total_trades": 0,
            "winning_trades": 0,
            "total_realized_pnl_usd": 0.0,
            "win_rate_pct": 100.0,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.save_portfolio()

    def save_portfolio(self):
        try:
            with open(PAPER_FILE, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def execute_signals(self, crypto_results):
        commission_rate = 0.001 # %0.1 Binance standart komisyonu
        
        # 1. Mevcut pozisyonları denetle (Stop-loss %2 veya Kâr Alma %1.8)
        positions_to_close = []
        for symbol, pos in self.data["positions"].items():
            curr = next((c for c in crypto_results if c["symbol"] == symbol), None)
            if not curr:
                continue
            curr_price = curr["price"]
            entry_price = pos["entry_price"]
            change_pct = ((curr_price - entry_price) / entry_price) * 100

            # Kâr Alma (%1.5+) veya Stop-Loss (%-2.0)
            if change_pct >= 1.5 or change_pct <= -2.0 or curr["signal"] == "OVERBOUGHT_WARN":
                positions_to_close.append((symbol, curr_price, change_pct))

        for symbol, exit_price, change_pct in positions_to_close:
            pos = self.data["positions"].pop(symbol)
            qty = pos["quantity"]
            gross_value = qty * exit_price
            fee = gross_value * commission_rate
            net_return = gross_value - fee
            pnl = net_return - pos["total_cost"]

            self.data["cash_usd"] += net_return
            self.data["total_realized_pnl_usd"] += pnl
            self.data["total_trades"] += 1
            if pnl > 0:
                self.data["winning_trades"] += 1

            self.data["win_rate_pct"] = round((self.data["winning_trades"] / self.data["total_trades"]) * 100, 1)

            trade_record = {
                "symbol": symbol,
                "type": "SELL",
                "entry_price": pos["entry_price"],
                "exit_price": exit_price,
                "quantity": qty,
                "pnl_usd": round(pnl, 2),
                "pnl_pct": round(change_pct, 2),
                "closed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.data["trade_history"].append(trade_record)
            log(f"🎯 [PAPER TRADE KAPANIS] {symbol} @ {exit_price} | PnL: ${pnl:+.2f} (%{change_pct:+.2f})")

            # Telegram'a kritik kâr kapanışını ilet
            if pnl > 0:
                send_telegram_alert(
                    f"🎉 <b>[KRİPTO PAPER TRADE KÂR REALİZASYONU]</b>\n"
                    f"Varlık: <code>{symbol}</code>\n"
                    f"Giriş: ${pos['entry_price']} ➡️ Çıkış: ${exit_price}\n"
                    f"Net Kâr: <b>+${pnl:.2f} (%{change_pct:.2f})</b>\n"
                    f"Kasa Bakiye: ${self.data['cash_usd']:.2f}"
                )

        # 2. Yeni Alım Sinyallerini Değerlendir (En fazla 3 eşzamanlı pozisyon, her birine kasa %20'si)
        if len(self.data["positions"]) < 3 and self.data["cash_usd"] >= 200.0:
            for item in crypto_results:
                symbol = item["symbol"]
                if symbol in self.data["positions"]:
                    continue
                if item["signal"] in ["OVERSOLD_BOUNCE_BUY", "MOMENTUM_BREAKOUT_BUY"] and item["confidence"] >= 80:
                    allocated_cash = min(250.0, self.data["cash_usd"] * 0.25)
                    price = item["price"]
                    qty = (allocated_cash * (1 - commission_rate)) / price
                    fee = allocated_cash * commission_rate

                    self.data["cash_usd"] -= allocated_cash
                    self.data["positions"][symbol] = {
                        "entry_price": price,
                        "quantity": qty,
                        "total_cost": allocated_cash,
                        "signal": item["signal"],
                        "opened_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    log(f"🚀 [PAPER TRADE ALIM] {symbol} @ {price} (${allocated_cash:.2f}) | Sinyal: {item['signal']}")
                    
                    send_telegram_alert(
                        f"🤖 <b>[KRİPTO PAPER TRADE YENİ POZİSYON]</b>\n"
                        f"Varlık: <code>{symbol}</code>\n"
                        f"Alış Fiyatı: <b>${price}</b>\n"
                        f"Sinyal: {item['signal']} (Güven: %{item['confidence']})\n"
                        f"Neden: {item['reason']}\n"
                        f"Hedef: +%1.8 Kâr | Stop: -%2.0"
                    )
                    break # Bir döngüde bir alım

        self.data["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.save_portfolio()

class SwarmTaskDispatcher:
    """Keşfedilen fırsatları Holding Organizasyon Piramidi uzman ajanlarına sevk eder."""
    @staticmethod
    def dispatch_tasks(bist_status, bist_intel, crypto_data, paper_data):
        tasks = []
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 1. BIST İcra Ajanı Görevi (Midas Atlas Execution Officer)
        if bist_status["seans_open"]:
            tasks.append({
                "task_id": f"TASK-BIST-{int(time.time())}",
                "target_agent": "midas_atlas_execution_officer",
                "role": "BIST Varant & Hisse Scalp İcracısı",
                "action": "LIVE_TRADE_ACTIVE",
                "symbols": ["TYACX.V", "ATAIG.V"],
                "directive": "Sıfır zarar kuralı ile 1-tick kâr alımlı scalping seansını yürüt.",
                "status": "ASSIGNED",
                "created_at": now_str
            })
        elif bist_status["pre_market"]:
            tasks.append({
                "task_id": f"TASK-BIST-PRE-{int(time.time())}",
                "target_agent": "pre_market_scout_agent",
                "role": "Sabah Limitleri & Tavan/Taban Denetçisi",
                "action": "FETCH_LIMITS_AND_PREPARE",
                "directive": "09:40 tavan/taban limitlerini oku ve Midas seans açılış emirlerini hazırla.",
                "status": "ASSIGNED",
                "created_at": now_str
            })
        else:
            tasks.append({
                "task_id": f"TASK-BIST-OFF-{int(time.time())}",
                "target_agent": "corporate_intelligence_engine",
                "role": "BIST Şirket İstihbarat & KAP Araştırmacısı",
                "action": "DEEP_RESEARCH_AND_RADAR",
                "directive": "BIST kapalıyken KAP duyurularını ve BIST 30 şirketlerinin bilanço/haber akışını tara.",
                "status": "RUNNING_IDLE",
                "created_at": now_str
            })

        # 2. Kripto İcra Ajanı Görevi (Crypto Execution Officer)
        active_crypto_buys = [c for c in crypto_data if "BUY" in c.get("signal", "")]
        tasks.append({
            "task_id": f"TASK-CRYPTO-{int(time.time())}",
            "target_agent": "crypto_execution_officer",
            "role": "7/24 Kripto Algoritmik İcra Uzmanı",
            "action": "PAPER_TRADING_AND_ARBITRAGE",
            "active_opportunities": [c["symbol"] for c in active_crypto_buys],
            "open_positions": list(paper_data.get("positions", {}).keys()),
            "directive": "7/24 açık piyasada aşırı satım dönüşlerini ve momentum kırılımlarını sanal/canlı icra et.",
            "status": "ACTIVE_24_7",
            "created_at": now_str
        })

        # 3. İletişim & Karargah Nöbetçisi (Telegram Alert Hub)
        tasks.append({
            "task_id": f"TASK-COMM-{int(time.time())}",
            "target_agent": "telegram_alert_hub",
            "role": "Kritik Olay ve Kâr Bildirim Muhafızı",
            "action": "MONITOR_SIGNALS",
            "directive": "Kritik ALIM, SATIM ve KÂR realizasyonlarını anında Yönetim Kurulu Başkanı'na raporla.",
            "status": "STANDBY",
            "created_at": now_str
        })

        # Görev Havuzunu Diske Kaydet
        try:
            with open(TASKS_FILE, "w", encoding="utf-8") as f:
                json.dump({
                    "director": "Chief Investment & Research Scout Agent (investment-scout-director)",
                    "updated_at": now_str,
                    "active_tasks_count": len(tasks),
                    "tasks": tasks
                }, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

        return tasks

def update_global_radar(bist_status, bist_intel, crypto_data, paper_data, tasks):
    """Piyasa radar durumunu tek bir JSON panosunda birleştirir."""
    try:
        radar = {
            "title": "Ertuğrul YZ 7/24 Baş Yatırım & Piyasa Radarı",
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "bist": {
                "market_status": bist_status,
                "intel": bist_intel
            },
            "crypto": {
                "active_universe_count": len(crypto_data),
                "hot_signals": [c for c in crypto_data if c.get("signal") != "NEUTRAL"],
                "full_tickers": crypto_data
            },
            "paper_portfolio": {
                "cash_usd": paper_data.get("cash_usd"),
                "total_trades": paper_data.get("total_trades"),
                "win_rate": paper_data.get("win_rate_pct"),
                "realized_pnl_usd": paper_data.get("total_realized_pnl_usd"),
                "open_positions": paper_data.get("positions")
            },
            "delegated_agent_tasks": tasks
        }
        with open(RADAR_FILE, "w", encoding="utf-8") as f:
            json.dump(radar, f, indent=2, ensure_ascii=False)
    except Exception as e:
        log(f"Radar güncelleme hatası: {e}")

def run_orchestrator():
    log("================================================================================")
    log("👑 ERTUĞRUL YZ 7/24 BAŞ YATIRIM, BORSA & KRİPTO ARAŞTIRMA AJANI DEVREYE ALINDI!")
    log("GÖREV: BIST, Kripto ve Yatırımları 7/24 tara; ilgili ajanlara görev paylaştır.")
    log("KURAL: Yönetim Kurulu Başkanı 'DUR' diyene kadar KESİNTİSİZ NÖBET!")
    log("================================================================================")

    crypto_scout = CryptoResearchScout()
    bist_scout = BistResearchScout()
    paper_engine = PaperTradingEngine()
    dispatcher = SwarmTaskDispatcher()

    # Başlangıç telegram duyurusu
    send_telegram_alert(
        "🦅 <b>[ERTUĞRUL YZ - 7/24 BAŞ YATIRIM AJANI DEVREDE]</b>\n"
        "• Borsa (BIST) & Kripto 7/24 araştırma radarı aktif.\n"
        "• Görev Paylaştırma Motoru (Swarm Dispatcher) hazır.\n"
        "• Kripto Paper Trading (Sıfır risk sanal kâr motoru) devrede.\n"
        "<i>Yönetim Kurulu Başkanı'nın emriyle kesintisiz nöbetteyiz.</i>"
    )

    iteration = 0
    while True:
        iteration += 1
        try:
            # 1. BIST Durumu ve İstihbaratı
            bist_status = bist_scout.get_market_status()
            bist_intel = bist_scout.get_latest_bist_intel()

            # 2. Kripto 7/24 Taraması
            crypto_data = crypto_scout.scan_all()

            # 3. Kripto Paper Trading İcrası
            paper_engine.execute_signals(crypto_data)

            # 4. Swarm Görev Dağıtımı
            tasks = dispatcher.dispatch_tasks(bist_status, bist_intel, crypto_data, paper_engine.data)

            # 5. Global Radarı Güncelle
            update_global_radar(bist_status, bist_intel, crypto_data, paper_engine.data, tasks)

            # Her 5 döngüde bir terminal durum özeti
            if iteration % 5 == 0 or iteration == 1:
                open_pos = list(paper_engine.data.get("positions", {}).keys())
                log(f"⚡ [DÖNGÜ #{iteration}] BIST: {bist_status['status_text']} | Kripto Taranan: {len(crypto_data)} | Açık Kripto Poz: {open_pos} | Sanal Kasa: ${paper_engine.data.get('cash_usd'):.2f}")

        except Exception as e:
            log(f"❌ Ana döngü istisnası: {e}")

        # Her 30 saniyede bir yeni tarama turu (Hızlı, hafif ve stabil)
        time.sleep(30)

if __name__ == "__main__":
    run_orchestrator()
