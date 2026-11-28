#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ertuğrul YZ • Kurumsal Day-Trader Motoru (ORB & 2R Exit Planner)
Kaynak Entegrasyonu: C:\\Users\\ertug\\.copilot\\repos\\day-trader-skill
Görev: BIST 100/30 hisseleri ve Midas Atlas varantları için Açılış Aralığı Kırılımı (ORB)
ve 2R Kâr/Zarar matematiğini canlı icraya bağlamak.
"""

import sys
import os
import json
import datetime
from decimal import Decimal, ROUND_HALF_UP

class InstitutionalTradingEngine:
    def __init__(self, risk_reward_ratio=2.0):
        self.rr_ratio = Decimal(str(risk_reward_ratio))
        self.opening_range_minutes = 15  # İlk 15 dakika açılış aralığı (09:40 - 10:15)

    def calculate_orb_levels(self, bars):
        """
        bars: [{'time': '10:00', 'open': ..., 'high': ..., 'low': ..., 'close': ..., 'volume': ...}]
        İlk 15 dakikalık en yüksek (or_high) ve en düşük (or_low) seviyeleri belirler.
        """
        if not bars:
            return None
        or_high = max(Decimal(str(b['high'])) for b in bars)
        or_low = min(Decimal(str(b['low'])) for b in bars)
        or_mid = (or_high + or_low) / Decimal('2')
        return {
            'or_high': or_high,
            'or_low': or_low,
            'or_mid': or_mid
        }

    def check_entry_trigger(self, current_bar, orb_levels, avg_volume=None):
        """
        Açılış aralığı kırılımını (ORB) doğrular.
        Tetiklenme şartı: Mum kapanışının or_high üzerinde olması.
        """
        close_price = Decimal(str(current_bar['close']))
        or_high = orb_levels['or_high']
        
        if close_price > or_high:
            volume = current_bar.get('volume', 0)
            vol_confirmed = True
            if avg_volume and volume < avg_volume * 1.1:
                vol_confirmed = False  # Hacim teyidi yetersiz
            
            return {
                'triggered': True,
                'entry_price': close_price,
                'trigger_time': current_bar.get('time', 'ANLIK'),
                'volume_confirmed': vol_confirmed,
                'setup': 'ORB (Opening Range Breakout)'
            }
        return {'triggered': False, 'entry_price': None}

    def plan_exit(self, entry_price, orb_levels, custom_stop=None):
        """
        2R Matematiksel Kâr ve Çıkış Planı:
        - Stop-Loss: or_mid (Açılış aralığı ortası) veya özel destek.
        - Take-Profit: Giriş + (2 * Risk)
        """
        entry = Decimal(str(entry_price))
        stop = Decimal(str(custom_stop)) if custom_stop else orb_levels['or_mid']
        
        risk = entry - stop
        if risk <= 0:
            risk = entry * Decimal('0.02')  # %2 varsayılan koruma payı
            stop = entry - risk
            
        reward = risk * self.rr_ratio
        take_profit = (entry + reward).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        return {
            'entry': float(entry),
            'stop_loss': float(stop.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            'take_profit': float(take_profit),
            'risk_per_share': float(risk),
            'reward_per_share': float(reward),
            'rr_ratio': f"1:{self.rr_ratio}",
            'zero_loss_rule': True
        }

if __name__ == '__main__':
    engine = InstitutionalTradingEngine(risk_reward_ratio=2.0)
    print("✅ Ertuğrul YZ • Kurumsal Day-Trader ORB & 2R Motoru Hazır!")
    
    # Örnek Test: THYAO Açılış Aralığı
    mock_bars = [
        {'time': '10:00', 'high': 322.5, 'low': 320.0, 'close': 321.0, 'volume': 500000},
        {'time': '10:05', 'high': 323.0, 'low': 320.5, 'close': 322.0, 'volume': 420000},
        {'time': '10:10', 'high': 323.5, 'low': 321.0, 'close': 323.0, 'volume': 610000}
    ]
    orb = engine.calculate_orb_levels(mock_bars)
    print(f"ORB Seviyeleri: Yüksek: {orb['or_high']} | Düşük: {orb['or_low']} | Orta: {orb['or_mid']}")
    
    breakout_bar = {'time': '10:15', 'close': 324.0, 'volume': 850000}
    trigger = engine.check_entry_trigger(breakout_bar, orb)
    if trigger['triggered']:
        plan = engine.plan_exit(trigger['entry_price'], orb)
        print(f"🎯 Kırılım Tetiklendi! Plan: Giriş {plan['entry']} TL | Stop {plan['stop_loss']} TL | Kâr Hedefi {plan['take_profit']} TL (R:R {plan['rr_ratio']})")
