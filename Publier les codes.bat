@echo off
rem Double-cliquer apres avoir telecharge acces.js depuis l'espace formateur (Codes d'acces).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0outils\publier_codes.ps1"
echo.
pause
