@echo off
chcp 65001 >nul
setlocal
title Publier sur GitHub
set "URL=https://github.com/Didgith2026/r408.git"

echo.
echo   Publication du site R408WEB sur GitHub
echo   (codes d'acces copies depuis l'espace formateur + modifications du site)

rem --- git : on ajoute les emplacements habituels au cas ou le PATH ne le contiendrait pas ---
set "PATH=%PATH%;%ProgramFiles%\Git\cmd;%LocalAppData%\Programs\Git\cmd"
where git >nul 2>&1
if errorlevel 1 (
  echo.
  echo   ERREUR : git n'est pas installe sur ce PC.
  echo   Installez-le d'abord : https://git-scm.com/download/win   puis relancez ce fichier.
  goto fin
)

rem --- ou se trouve le site ? ---
rem  1. dans le dossier de ce fichier s'il contient le site (outils\publier.ps1)
rem  2. sinon dans %USERPROFILE%\R408WEB, telecharge depuis GitHub la premiere fois
set "DEPOT=%~dp0"
if exist "%DEPOT%outils\publier.ps1" goto trouve
set "DEPOT=%USERPROFILE%\R408WEB\"
if exist "%DEPOT%outils\publier.ps1" goto trouve

echo.
echo   Le site n'est pas encore sur ce PC : telechargement depuis GitHub...
git clone "%URL%" "%USERPROFILE%\R408WEB"
if errorlevel 1 (
  echo.
  echo   ERREUR : telechargement impossible. Verifiez la connexion internet et votre acces GitHub.
  goto fin
)
goto lancer

:trouve
rem  retire le "\" final (il casserait la ligne de commande PowerShell)
if "%DEPOT:~-1%"=="\" set "DEPOT=%DEPOT:~0,-1%"
set "DEPOT_G=%DEPOT:\=/%"

rem  on recupere la derniere version publiee (sans ecraser quoi que ce soit : ff-only)
echo.
echo   Mise a jour depuis GitHub...
git -C "%DEPOT%" -c safe.directory="%DEPOT_G%" pull --ff-only --quiet
if errorlevel 1 echo   (mise a jour automatique impossible : le script verifiera lui-meme l'etat du depot)

:lancer
if "%DEPOT:~-1%"=="\" set "DEPOT=%DEPOT:~0,-1%"
powershell -NoProfile -ExecutionPolicy Bypass -File "%DEPOT%\outils\publier.ps1" -Depot "%DEPOT%" %*

:fin
echo.
echo   Appuyez sur une touche pour fermer cette fenetre.
pause >nul
