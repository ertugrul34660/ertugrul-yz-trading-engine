"""
Ertuğrul YZ - Yüksek Frekanslı Mikro Scalp & Hızlı Büyüme Kataloğu
(Micro-Compounding Fast Growth Instruments Scanner)
"""

INSTRUMENT_CATALOG = {
    "bist_varants": [
        {
            "underlying": "THYAO",
            "symbol": "TYACX.V",
            "type": "Alım Varantı",
            "strike": 340.0,
            "tick_size": 0.01,
            "avg_return_per_tick": "%1.80 - %1.90",
            "liquidity_rating": "5/5 (Mükemmel)",
            "speed": "Saniyeler/Dakikalar",
            "advantage": "Sıfır Komisyon, Piyasa Yapıcı Kotasyonu Kesintisiz"
        },
        {
            "underlying": "AKBNK",
            "symbol": "IYACD.V",
            "type": "Alım Varantı",
            "strike": 70.0,
            "tick_size": 0.01,
            "avg_return_per_tick": "%1.70 - %2.10",
            "liquidity_rating": "4.8/5 (Çok Yüksek)",
            "speed": "1 - 5 Dakika",
            "advantage": "Bankacılık volatilite patlamalarında seri kademe"
        },
        {
            "underlying": "EREGL",
            "symbol": "EYACB.V",
            "type": "Alım Varantı",
            "strike": 35.0,
            "tick_size": 0.01,
            "avg_return_per_tick": "%1.60 - %1.85",
            "liquidity_rating": "4.7/5 (Çok Yüksek)",
            "speed": "2 - 10 Dakika",
            "advantage": "Dar spread, derin kademe, minimum kayma"
        }
    ],
    "crypto_micro_pairs": [
        {
            "pair": "SOL/TL",
            "platform": "Midas Kripto / Binance",
            "target_per_trade": "%1.80 - %2.50",
            "best_entry": "15m RSI < 32 & EMA 9 kesişimi",
            "advantage": "7/24 açık, volatilite çok yüksek"
        },
        {
            "pair": "XRP/TL",
            "platform": "Midas Kripto / Binance",
            "target_per_trade": "%1.50 - %2.00",
            "best_entry": "Hacim kırılımı & Kuruş kademesi",
            "advantage": "Sıkışma sonrası anlık +%2 iğneler"
        },
        {
            "pair": "BTC/TL",
            "platform": "Midas Kripto",
            "target_per_trade": "%1.50 - %1.80",
            "best_entry": "Destek seviyesinde limit alım",
            "advantage": "Maksimum sermaye güvenliği"
        }
    ]
}

if __name__ == "__main__":
    import json
    print(json.dumps(INSTRUMENT_CATALOG, indent=2, ensure_ascii=False))
