@echo off
chcp 65001 > nul
title Ertuğrul YZ - Tam Otonom Alım-Satım ve Kuant Karar Sistemi
color 0B

echo ===============================================================================
echo        🦅 ERTUĞRUL YZ - TAM OTONOM BORSA, VARANT & KRİPTO SİSTEMİ
echo ===============================================================================
echo [BILGI] 2. Kat Finans ve Borsa Karargahi otonom motorlari devreye aliniyor...
echo.

set BASE_DIR=C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu
set CORE_DIR=%BASE_DIR%\autonomous_brain\core

:: 1. Sonsuz Nöbetçi ve Öz-İyileştirici (Infinite Watchdog - Tüm Yeni Daemons'ı Canlı Tutar)
echo [*] Sonsuz Nobetci ve Oz-Iyilestirici baslatiliyor...
start /B "" pythonw "%CORE_DIR%\infinite_watchdog_sentinel.py"

:: 2. 7/24 Kripto Nöbetçisi (SOL/TL, BTC, ETH)
echo [*] 7/24 Kripto Nobetcisi baslatiliyor...
start /B "" pythonw "%CORE_DIR%\crypto_sentinel_daemon.py"

:: 3. 10.000 Senaryo Onaylı Haftalık İcra Ajanı (Pazartesi Seansı & Varant Hedefleri)
echo [*] Haftalik Icra Direktoru baslatiliyor...
start /B "" pythonw "%CORE_DIR%\weekly_execution_agent.py"

:: 4. Makro Ekonomi Takvimi ve 24 Saat Erken Uyarı Nöbetçisi
echo [*] Makro Ekonomi Takvimi Nobetcisi baslatiliyor...
start /B "" pythonw "%CORE_DIR%\macro_calendar_sentinel.py"
start /B "" pythonw "%CORE_DIR%\early_warning_macro_sentinel.py"

:: 5. Kesintisiz Ekran ve Midas Nöbetçisi
echo [*] Kesintisiz Ekran Nobetcisi baslatiliyor...
start /B "" pythonw "%CORE_DIR%\kesintisiz_ekran_nobetcisi.py"

:: 6. Kokpit Web Sunucusu (Port 5055)
echo [*] Kokpit Web Sunucusu baslatiliyor...
start /B "" pythonw "%BASE_DIR%\core\server.py"

:: 7. BIST ve Kuant Karar Motorları
echo [*] BIST Surekli Arastirma ve Emir Nobetcisi baslatiliyor...
start /B "" pythonw "%CORE_DIR%\bist_continuous_research_and_order_sentinel.py"
start /B "" pythonw "%CORE_DIR%\predictive_10_step_scenario_engine.py"
start /B "" pythonw "%CORE_DIR%\autonomous_24_7_investment_scout.py"

:: 8. Midas Atlas Dogrudan Canli Yayin ve SSE Koprusu (Direct Stream Bridge)
echo [*] Midas Atlas Dogrudan Canli Yayin Koprusu baslatiliyor...
start /B "" pythonw "%CORE_DIR%\midas_direct_stream_bridge.py"

:: 9. Kalici Canli Veri Takip ve Kar Alarmi Ajani (Permanent Live Stream Sentinel)
echo [*] Kalici Canli Veri Takip Ajani baslatiliyor...
start /B "" pythonw "%CORE_DIR%\kalici_canli_veri_takip_ajani.py"

echo.
echo ===============================================================================
echo [TAMAMLANDI] Tum otonom ajanlar ve nobetciler arka planda basariyla aktiflestirildi.
echo [KURAL] Otomatik devam etme devrede. Asla kullanicidan komut beklemez.
echo ===============================================================================
timeout /t 3 > nul
exit
