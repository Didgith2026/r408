# Publie les codes d'acces des eleves.
# Source : 1) le presse-papiers (bouton "Copier le contenu" de l'espace formateur), sinon
#          2) le dernier acces*.js / acces*.txt du dossier Telechargements de Windows.
# Le contenu est verifie, ecrit dans js\acces.js, puis git add / commit / push.
param(
  [string]$Telechargements = "",
  [string]$Depot = (Split-Path -Parent $PSScriptRoot),
  [switch]$SansPublier
)
$ErrorActionPreference = "Stop"
$motif = "window\.ACCES\s*=\s*\{[\s\S]*codes:\s*\["
try {
  # git peut manquer du PATH d'une console ouverte avant son installation
  $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")

  $txt = $null; $origine = ""
  $clip = Get-Clipboard -Raw -ErrorAction SilentlyContinue
  if ($clip -and $clip -match $motif) { $txt = $clip; $origine = "presse-papiers (bouton Copier le contenu)" }

  if (-not $txt) {
    if (-not $Telechargements) { $Telechargements = (New-Object -ComObject Shell.Application).NameSpace('shell:Downloads').Self.Path }
    $f = Get-ChildItem -Path $Telechargements -File -ErrorAction SilentlyContinue |
         Where-Object { $_.Name -match '^acces.*\.(js|txt)$' } | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($f) {
      $c = Get-Content -Raw -Encoding UTF8 $f.FullName
      if ($c -match $motif) { $txt = $c; $origine = "fichier $($f.FullName)" }
    }
  }
  if (-not $txt) {
    throw ("Rien a publier. Dans l'espace formateur > Codes d'acces, cliquez sur 'Copier le contenu' (ou 'Telecharger acces.js'), puis relancez ce script.`n" +
           "Dossier Telechargements regarde : $Telechargements")
  }

  $n = ([regex]::Matches($txt, 'h:\s*"[0-9a-f]{64}"')).Count
  Write-Host ""
  Write-Host "Source : $origine"
  Write-Host "Codes d'acces contenus : $n"
  if ($n -eq 0) { Write-Host "ATTENTION : aucun code, l'acces a la formation sera LIBRE pour tout le monde." -ForegroundColor Yellow }

  $cible = Join-Path $Depot "js\acces.js"
  if (-not (Test-Path (Split-Path $cible))) { throw "Dossier introuvable : $(Split-Path $cible)" }
  $txt = ($txt.Trim() -replace "`r`n", "`n") + "`n"
  [IO.File]::WriteAllText($cible, $txt, (New-Object Text.UTF8Encoding $false))
  Write-Host "Ecrit dans $cible"
  if ($SansPublier) { Write-Host "(SansPublier : rien n'est envoye)"; return }

  Set-Location $Depot
  git add js/acces.js
  git diff --cached --quiet
  if ($LASTEXITCODE -eq 0) { Write-Host "Ce contenu est deja celui qui est en ligne : rien a publier." -ForegroundColor Yellow }
  else {
    git commit -q -m "Codes d'acces eleves mis a jour"
    git push
    if ($LASTEXITCODE -ne 0) { throw "git push a echoue (voir le message ci-dessus)." }
    if ($f) { Move-Item $f.FullName ($f.FullName + ".publie") -Force }   # ne sera pas repris par erreur la prochaine fois
    Write-Host ""
    Write-Host "Publie. Les codes sont actifs en ligne dans 1 a 2 minutes (https://didgith2026.github.io/r408/)." -ForegroundColor Green
  }
} catch {
  Write-Host ""
  Write-Host "ERREUR : $($_.Exception.Message)" -ForegroundColor Red
}
