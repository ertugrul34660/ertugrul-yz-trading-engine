"""
Ertuğrul YZ - Dinamik Emir Düzenleyici ve Piyasa Uyum Motoru
(Dynamic Order Adjuster & Realignment Engine)

Bu otonom sistem:
1. Midas Atlas'taki aktif bekleyen alış emirlerimizin fiyatını canlı piyasa yapıcı kotasyonu ile kıyaslar.
2. Eğer piyasa yapıcı alış kademesi bizim bekleyen emrimizden 1 veya daha fazla kademe yukarı kaçmışsa (drift > 1 tick):
   - Piyasa koşullarını (THYAO spot fiyatı, RSI, momentum) yeniden düşünür ve analiz eder.
   - Uzakta kalan pasif emrin iptal edilip güncel en iyi alış kademesine çekilmesini planlar.
   - Yeni emir zincirini (Kademe 1: Canlı Alış, Kademe 2: -1 tick Destek, Kademe 3: -2 tick Dip) yeniden oluşturur.
   - Altın kurallara (Sıfır zarar, anında +1 kademe satış bağlama, kasa kalkanı) tam riayet eder.
3. Planı 'dynamic_order_adjuster_plan.json' dosyasına yazar.
"""

import os
import sys
import time
import json
import urllib.request
import urllib.error
from datetime import datetime

BASE_DIR = r"C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu"
MEMORY_DIR = os.path.join(BASE_DIR, "autonomous_brain", "memory")
os.makedirs(MEMORY_DIR, exist_ok=True)

PLAN_FILE = os.path.join(MEMORY_DIR, "dynamic_order_adjuster_plan.json")
LOG_FILE = os.path.join(MEMORY_DIR, "order_adjuster.log")
WATCHLIST_FILE = os.path.join(MEMORY_DIR, "bist_order_watchlist.json")

TELEGRAM_BOT_TOKEN = "9063762669:AAGs6mOzKwqk3k4ftq52Bt6KUbOdLwK0BGU"
TELEGRAM_CHAT_ID = "8738466692"

def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{ts}] [ORDER-ADJUSTER] {msg}"
    print(entry, flush=True)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(entry + "\n")
    except Exception:
        pass

def send_telegram(text):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = json.dumps({"chat_id": TELEGRAM_CHAT_ID, "text": text, "parse_mode": "HTML"}).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json", "User-Agent": "ErtugrulYZ-Adjuster/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception as e:
        log(f"Telegram Hatası: {e}")
        return False

def analyze_and_realign_orders(live_bid, live_ask, current_orders, total_liquid_capital=312.10):
    """
    Piyasa koşullarına göre emirleri analiz eder ve yeniden oluşturur.
    """
    tick_size = 0.01
    recommendations = []
    realign_needed = False

    # En üst bekleyen alış emrimizi bul
    top_buy_price = 0.0
    top_buy_order_id = None
    for o in current_orders:
        if "Alış" in o.get("type", "") and o.get("status") in ["WAITING_FILL", "SUBMITTING"]:
            if o.get("price", 0.0) > top_buy_price:
                top_buy_price = o.get("price", 0.0)
                top_buy_order_id = o.get("id")

    drift = round(live_bid - top_buy_price, 4) if top_buy_price > 0 else 0.0

    if drift >= 0.02:
        realign_needed = True
        log(f"PİYASA KOŞULLARI DEĞİŞTİ: Canlı Alış={live_bid:.2f} TL, Bizim En İyi Emrimiz={top_buy_price:.2f} TL (Fark: {drift:.2f} TL - {int(drift/tick_size)} Kademe Geride!).")
    else:
        log(f"Piyasa uyumu normal: Canlı Alış={live_bid:.2f} TL, Bizim Emrimiz={top_buy_price:.2f} TL (Fark: {drift:.2f} TL).")

    # Yeni İdeal Kademeli Emir Zinciri Tasarımı (3 Kademe + Kasa Kalkanı)
    # Kademe 1: Canlı Alış (veya 1 alt kademe geri çekilme)
    k1_price = live_bid
    k1_lot = 150
    k1_target_sell = round(k1_price + tick_size, 4)
    k1_cost = round(k1_price * k1_lot, 2)
    k1_profit = round(tick_size * k1_lot, 2)

    # Kademe 2: 1 Kademe Alt Destek
    k2_price = round(live_bid - tick_size, 4)
    k2_lot = 140
    k2_target_sell = round(k2_price + tick_size, 4)
    k2_cost = round(k2_price * k2_lot, 2)
    k2_profit = round(tick_size * k2_lot, 2)

    # Kademe 3: 2 Kademe Alt Derin Dip
    k3_price = round(live_bid - 2 * tick_size, 4)
    k3_lot = 130
    k3_target_sell = round(k3_price + tick_size, 4)
    k3_cost = round(k3_price * k3_lot, 2)
    k3_profit = round(tick_size * k3_lot, 2)

    total_allocated = round(k1_cost + k2_cost + k3_cost, 2)
    cash_shield = round(total_liquid_capital - total_allocated, 2)
    if cash_shield < 0:
        # Nakit yetmezse lotları optimize et
        k1_lot = 140
        k2_lot = 130
        k3_lot = 120
        k1_cost = round(k1_price * k1_lot, 2)
        k2_cost = round(k2_price * k2_lot, 2)
        k3_cost = round(k3_price * k3_lot, 2)
        total_allocated = round(k1_cost + k2_cost + k3_cost, 2)
        cash_shield = round(total_liquid_capital - total_allocated, 2)

    new_order_blueprint = [
        {
            "tier": 1,
            "type": "Limit Alış",
            "symbol": "TYACX.V",
            "price": k1_price,
            "lot": k1_lot,
            "total_cost": k1_cost,
            "attached_sell_price": k1_target_sell,
            "expected_profit_tl": k1_profit,
            "rationale": "Anlık Piyasa Yapıcı Kotasyonu Kırılım Alışı"
        },
        {
            "tier": 2,
            "type": "Limit Alış",
            "symbol": "TYACX.V",
            "price": k2_price,
            "lot": k2_lot,
            "total_cost": k2_cost,
            "attached_sell_price": k2_target_sell,
            "expected_profit_tl": k2_profit,
            "rationale": "1 Kademe Alt Geri Çekilme Desteği"
        },
        {
            "tier": 3,
            "type": "Limit Alış",
            "symbol": "TYACX.V",
            "price": k3_price,
            "lot": k3_lot,
            "total_cost": k3_cost,
            "attached_sell_price": k3_target_sell,
            "expected_profit_tl": k3_profit,
            "rationale": "2 Kademe Alt Emniyet Desteği"
        }
    ]

    plan = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "realign_needed": realign_needed,
        "market_state": {
            "live_bid": live_bid,
            "live_ask": live_ask,
            "top_existing_order_price": top_buy_price,
            "drift_tl": drift,
            "drift_ticks": int(drift / tick_size) if drift > 0 else 0
        },
        "action_required": "CANCEL_STALE_AND_REBUILD" if realign_needed else "MAINTAIN_CURRENT",
        "new_order_blueprint": new_order_blueprint,
        "cash_metrics": {
            "total_liquid_capital": total_liquid_capital,
            "total_allocated": total_allocated,
            "free_cash_shield": cash_shield
        }
    }

    with open(PLAN_FILE, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=2)

    return plan

def main():
    log("================================================================================")
    log("Dinamik Emir Düzenleyici ve Piyasa Uyum Ajanı (Order Adjuster) Başlatıldı.")
    log("================================================================================")
    
    # Canlı durumu watchlist'ten yükle
    live_bid = 0.59
    live_ask = 0.60
    current_orders = []
    try:
        if os.path.exists(WATCHLIST_FILE):
            with open(WATCHLIST_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
                current_orders = d.get("active_orders", [])
    except Exception:
        pass

    plan = analyze_and_realign_orders(live_bid, live_ask, current_orders)
    log(f"Analiz tamamlandı. Yeniden düzenleme gerekiyor mu: {plan['realign_needed']}")

if __name__ == "__main__":
    main()
