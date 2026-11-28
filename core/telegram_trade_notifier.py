import json
import urllib.request
import urllib.parse
from datetime import datetime

CONFIG_PATH = r"C:\Users\ertug\.gemini\antigravity\scratch\02-Otonom-Sistem-ve-Uzaktan-Kontrol\Ertugrul-YZ-Computer-Control-Center\engines\ertugrul-yz-agent\config.json"
CHAT_ID = "8738466692"

# KESİN YÖNETİM KURULU KURALI:
# Sadece "ALIS", "SATIS", "KAR" veya "HATA" olaylarında bildirim gönderilir.
# Rutin seans özetleri, durum pingleme, genel piyasa mesajları KESİNLİKLE ENGELLENİR.
ALLOWED_EVENT_TYPES = {"ALIS", "SATIS", "KAR", "HATA"}

def get_token():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            cfg = json.load(f)
            return cfg.get("telegram", {}).get("bot_token")
    except Exception as e:
        print(f"Token okuma hatası: {e}")
        return None

def send_telegram_raw(text):
    token = get_token()
    if not token:
        print("❌ Bot Token bulunamadı!")
        return False
    
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }
    data = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as res:
            if res.status == 200:
                print("✅ Telegram bildirimi başarıyla iletildi.")
                return True
    except Exception as e:
        print(f"❌ Telegram gönderim hatası: {e}")
        return False

def notify_trade_event(event_type, symbol, details):
    """
    Kullanıcı Kuralı: Sadece Alış, Satış, Kâr ve Hata durumlarında Telegram mesajı atılır.
    Kullanıcı Yeni Talimatı: Kripto bildirimleri tamamen kapatılmıştır.
    """
    sym_str = str(symbol).upper()
    # Kripto filtre kalkanı
    if any(c in sym_str for c in ["USDT", "BTC", "ETH", "SOL", "BINANCE", "KRIPTO", "DOGE", "XRP", "AVAX"]):
        print(f"ℹ️ Kripto Telegram bildirimi kullanıcı emri gereği engellendi: {symbol}")
        return False

    event_upper = str(event_type).upper()
    if event_upper not in ALLOWED_EVENT_TYPES:
        print(f"ℹ️ Telegram kuralı gereği '{event_upper}' bildirimi filtrelendi (Sadece Alış, Satış, Kâr, Hata gönderilir).")
        return False

    now_str = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    
    if event_upper == "ALIS":
        emoji = "🟢"
        title = "ALIŞ İŞLEMİ GERÇEKLEŞTİ"
    elif event_upper == "SATIS":
        emoji = "🔴"
        title = "SATIŞ İŞLEMİ GERÇEKLEŞTİ"
    elif event_upper == "KAR":
        emoji = "💰"
        title = "KÂR REALİZASYONU TAMAMLANDI"
    elif event_upper == "HATA":
        emoji = "⚠️"
        title = "SİSTEM HATA BİLDİRİMİ"
    else:
        emoji = "ℹ️"
        title = f"{event_upper} BİLDİRİMİ"

    msg = (
        f"{emoji} *ERTUĞRUL YZ • {title}*\n"
        f"📅 *Tarih / Saat:* `{now_str}`\n"
        f"🎯 *Varlık:* `{symbol}`\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"{details}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n"
        f"👑 *Ertuğrul YZ Otonom İcra Sistemi*"
    )
    return send_telegram_raw(msg)

if __name__ == "__main__":
    print("Telegram notifier kural filtresi aktif. Yalnızca ALIS, SATIS, KAR, HATA iletilir.")
