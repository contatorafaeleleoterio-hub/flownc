# =====================================================================
# gerar_final.ps1 - Finaliza o VIDEO-01 da LP v4 (FlowNC)
# Entrada : producao\video01-raw.webm  (gerado por gravar.py; ja traz
#           cartelas, legendas e cursor embutidos - nada a queimar)
# Saidas  : flownc-demo.mp4 (site, <=8MB, sem audio, faststart)
#           flownc-demo.webm
#           hero-demo-loop.mp4 (teaser ~9s, 720p, <=1,5MB)
#           flownc-demo-poster.jpg + hero-demo-poster.jpg
# Requisito: ffmpeg no PATH  ->  winget install Gyan.FFmpeg
# Rodar   : powershell -ExecutionPolicy Bypass -File docs\site\LP_v4\VIDEO-01\gerar_final.ps1
# =====================================================================
$ErrorActionPreference = 'Stop'
$dir  = Join-Path $PSScriptRoot 'producao'
$raw  = Join-Path $dir 'video01-raw.webm'
$mp4  = Join-Path $dir 'flownc-demo.mp4'
$webm = Join-Path $dir 'flownc-demo.webm'
$teas = Join-Path $dir 'hero-demo-loop.mp4'

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host 'ffmpeg nao encontrado. Instale:  winget install Gyan.FFmpeg  (e reabra o terminal).'; exit 1
}
if (-not (Test-Path $raw)) {
    Write-Host "Nao achei $raw - rode antes:  flownc\.venv\Scripts\python.exe docs\site\LP_v4\VIDEO-01\gravar.py"; exit 1
}
function Check { if ($LASTEXITCODE -ne 0) { throw 'ffmpeg falhou.' } }
function MB($p) { [math]::Round((Get-Item $p).Length / 1MB, 2) }

# --- Teaser: trecho mais forte do vídeo = chips brotando (WOW) + a cena 4b das
# múltiplas alterações, terminando no rodapé com 66. Ajuste se o ritmo mudar.
# Mapa do bruto (46,8s — cartela 3s + SPEED 0.6, ajuste 2026-07-19; eventos do
# mapa antigo reescalados por t = 3 + (t-2)*1.2): 0-3 cartela+barra · 4 vazio ·
# 8 lista · 11 seleção · 15 chips G54 · 18,6 monta T · 22,2 múltiplos+66 ·
# 26 gaveta · 29 confirmar · 32-40 gravando · 42 relatório · 44 fecho.
$teaserStart = 14.4
$teaserDur   = 10.8
$posterAt    = 22.8   # lista com alterações variadas + legenda "66 alterações"

Write-Host '[1/5] MP4 do site (1080p, sem audio)...'
& ffmpeg -hide_banner -loglevel warning -y -i $raw -an -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" `
    -c:v libx264 -profile:v high -crf 23 -preset slow -movflags +faststart $mp4
Check
if ((MB $mp4) -gt 8) {
    Write-Host '  >8MB, reencodando CRF 26...'
    & ffmpeg -hide_banner -loglevel warning -y -i $raw -an -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" `
        -c:v libx264 -profile:v high -crf 26 -preset slow -movflags +faststart $mp4
    Check
}

Write-Host '[2/5] WebM (pode demorar)...'
& ffmpeg -hide_banner -loglevel warning -y -i $raw -an -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30" `
    -c:v libvpx-vp9 -crf 34 -b:v 0 -row-mt 1 $webm
Check

Write-Host '[3/5] Teaser 720p (loop do Topo)...'
& ffmpeg -hide_banner -loglevel warning -y -ss $teaserStart -t $teaserDur -i $raw -an `
    -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" `
    -c:v libx264 -profile:v high -crf 26 -preset slow -movflags +faststart $teas
Check
if ((MB $teas) -gt 1.5) {
    Write-Host '  >1,5MB, reencodando CRF 30...'
    & ffmpeg -hide_banner -loglevel warning -y -ss $teaserStart -t $teaserDur -i $raw -an `
        -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" `
        -c:v libx264 -profile:v high -crf 30 -preset slow -movflags +faststart $teas
    Check
}

Write-Host '[4/5] Poster principal...'
& ffmpeg -hide_banner -loglevel warning -y -ss $posterAt -i $mp4 -frames:v 1 -update 1 -q:v 3 (Join-Path $dir 'flownc-demo-poster.jpg')
Check
Write-Host '[5/5] Poster do teaser...'
& ffmpeg -hide_banner -loglevel warning -y -ss 1.0 -i $teas -frames:v 1 -update 1 -q:v 3 (Join-Path $dir 'hero-demo-poster.jpg')
Check

Write-Host ''
Write-Host '================= PRONTO ================='
Write-Host ("  {0}  ({1} MB)" -f $mp4,  (MB $mp4))
Write-Host ("  {0}  ({1} MB)" -f $webm, (MB $webm))
Write-Host ("  {0}  ({1} MB)" -f $teas, (MB $teas))
Write-Host ("  {0}" -f (Join-Path $dir 'flownc-demo-poster.jpg'))
Write-Host ("  {0}" -f (Join-Path $dir 'hero-demo-poster.jpg'))
