@echo off
chcp 65001 >nul
title ERTUĞRUL YZ - MIDAS CANLI YAYIN RADARI (PORT 8098)
cls
echo ====================================================================
echo   👑 ERTUĞRUL YZ HOLDİNG // FİNANS & BORSA KOMUTA MERKEZİ
echo   ⚡ MİDAS ATLAS CANLI YAYIN & SANİYE SANİYE PİYASA RADARI
echo ====================================================================
echo.
echo [1/2] Canlı Yayın Radarı Sunucusu (Port 8098) Başlatılıyor...
start "" pythonw "C:\Users\ertug\.gemini\antigravity\scratch\04-Finans-Borsa-ve-Ticaret\ertugrul-yz-alsat-botu\autonomous_brain\core\midas_live_stream_server.py"

timeout /t 2 /nobreak >nul

echo [2/2] Canlı Yayın Kokpiti Tarayıcıda Açılıyor...
start http://127.0.0.1:8098

echo.
echo [BAŞARILI] Kokpit Canlı Yayında! http://127.0.0.1:8098
echo Bu pencere kendini kapatıyor...
timeout /t 2 /nobreak >nul
exit
