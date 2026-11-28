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

:: 1. 15-Saniye BIST ve Emir Nöbetçisi
echo [*] BIST Surekli Arastirma ve Emir Nobetcisi baslatiliyor...
start /B "" pythonw "%CORE_DIR%\bist_continuous_research_and_order_sentinel.py"

:: 2. 10-Adim Ongorulu Kuant Senaryo Motoru
echo [*] 10-Adim Ongorulu Senaryo Karar Motoru baslatiliyor...
start /B "" pythonw "%CORE_DIR%\predictive_10_step_scenario_engine.py"

:: 3. Dinamik Emir Duzenleyici ve Piyasa Uyum Ajan Motoru
echo [*] Dinamik Emir Duzenleyici Motor baslatiliyor...
start /B "" pythonw "%CORE_DIR%\dynamic_order_adjuster_daemon.py"

:: 4. 7/24 Bas Yatirim ve Radar Direktoru
echo [*] 7/24 Bas Yatirim ve Radar Direktoru baslatiliyor...
start /B "" pythonw "%CORE_DIR%\autonomous_24_7_investment_scout.py"

echo.
echo ===============================================================================
echo [TAMAMLANDI] Tum otonom motorlar arka planda basariyla aktiflestirildi.
echo [KURAL] Her alisa aninda satis bagli, asla zararina satis yok, kasa kalkani devrede.
echo [TELEGRAM] Canli islemler Telegram Admin kanalina gonderilmektedir.
echo ===============================================================================
timeout /t 3 > nul
exit
