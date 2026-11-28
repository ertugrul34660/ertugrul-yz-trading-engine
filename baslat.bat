@echo off
title Ertugrul YZ - Otonom Finans ve Borsa Sistemi
cd /d "%~dp0"

echo ========================================================
echo        ERTUGRUL YZ - OTONOM AJANLAR VE BORSA MOTORU
echo ========================================================
echo.
echo [1/3] Kalici hafiza yukleniyor...
echo [2/3] Tum otonom ajanlar ve nobetciler baslatiliyor...
start "" /b python autonomous_brain\core\otonom_ajan_yoneticisi.py

timeout /t 2 >nul
echo [3/3] Borsa Arayuzu aciliyor: http://localhost:5055
start http://localhost:5055

echo.
echo Tum ajanlar basariyla aktif edildi. Bu yardimci pencere kapatiliyor...
timeout /t 1 >nul
exit
