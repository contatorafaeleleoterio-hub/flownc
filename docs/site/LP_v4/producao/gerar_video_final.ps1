# =====================================================================
# gerar_video_final.ps1 - VIDEO-01 da LP v4 (FlowNC)
# Entrada : producao\flow-scene.mp4  (cena baixada do Google Flow, 1080p)
# Faz     : cartela de abertura + legendas queimadas + remove audio +
#           encode do site (<=8MB) + WebM + teaser 720p (<=1,5MB) + posters
# Requisito: ffmpeg no PATH  ->  winget install Gyan.FFmpeg
# Rodar   : powershell -ExecutionPolicy Bypass -File docs\site\LP_v4\producao\gerar_video_final.ps1
# Ajustes : textos em producao\legendas\*.txt ; tempos nas tabelas abaixo
# ---------------------------------------------------------------------
# ATENCAO: os tempos assumem a cena aparada conforme LP_v4_guia-flow.md
# (clipes de 2,5/5/5/5/4/5/5s = 31,5s; master final = 2,5s cartela + cena).
# Se os seus cortes ficaram diferentes, ajuste 'a' e 'b' de cada legenda.
# =====================================================================
$ErrorActionPreference = 'Stop'

# --- localizar raiz do repo (4 niveis acima desta pasta) e trabalhar de la
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..\..')).Path
Set-Location $repo

$dir      = 'docs/site/LP_v4/producao'
$legDir   = "$dir/legendas"
$fontSemi = 'docs/site/assets/fonts/IBMPlexSans-SemiBold.ttf'
$fontBold = 'docs/site/assets/fonts/IBMPlexSans-Bold.ttf'
$scene    = "$dir/flow-scene.mp4"
$cartela  = "$dir/cartela.mp4"
$master   = "$dir/video-demo-master.mp4"
$siteMp4  = "$dir/flownc-demo.mp4"
$siteWebm = "$dir/flownc-demo.webm"
$teaser   = "$dir/hero-demo-loop.mp4"

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host 'ffmpeg nao encontrado. Instale com:  winget install Gyan.FFmpeg  (e reabra o terminal).'
    exit 1
}
if (-not (Test-Path $scene)) {
    Write-Host "Nao achei $scene - baixe a cena do Flow (1080p) com esse nome exato (guia, secao 6)."
    exit 1
}

function Check { if ($LASTEXITCODE -ne 0) { throw 'ffmpeg falhou no passo anterior.' } }
function SizeMB($p) { [math]::Round((Get-Item $p).Length / 1MB, 2) }

# --- legendas: arquivo, inicio, fim (segundos NO MASTER = cartela 2,5s + cena)
$caps = @(
    @{ f = 'leg1.txt'; a = '5.4';  b = '9.6';  size = '44'; y = 'h-150' },
    @{ f = 'leg2.txt'; a = '10.4'; b = '14.6'; size = '44'; y = 'h-150' },
    @{ f = 'leg3.txt'; a = '15.4'; b = '23.6'; size = '44'; y = 'h-150' },
    @{ f = 'leg4.txt'; a = '24.4'; b = '26.6'; size = '44'; y = 'h-150' },
    @{ f = 'leg5.txt'; a = '26.7'; b = '28.9'; size = '44'; y = 'h-150' },
    @{ f = 'leg6.txt'; a = '29.4'; b = '31.4'; size = '44'; y = 'h-150' },
    @{ f = 'fim.txt';  a = '31.6'; b = '33.9'; size = '64'; y = '(h-text_h)/2' }
)
# --- cortes do teaser (segundos NA CENA do Flow, sem cartela): digitacao+chips, scroll, relatorio, verdes
$tzr = @(
    @{ a = '9.5';  b = '14.5' },
    @{ a = '18.0'; b = '20.5' },
    @{ a = '26.9'; b = '28.4' },
    @{ a = '29.7'; b = '31.2' }
)

# ============ 1) cartela de abertura (2,5s, fundo escuro do DS) ============
Write-Host '[1/6] Cartela de abertura...'
$vfCart = "drawtext=fontfile=$fontBold" + ':textfile=' + "$legDir/cart1.txt" +
    ":fontcolor=white:fontsize=72:x=(w-text_w)/2:y=(h-text_h)/2-60:enable='gte(t,0.2)'" +
    ",drawtext=fontfile=$fontSemi" + ':textfile=' + "$legDir/cart2.txt" +
    ":fontcolor=0xA9B4C8:fontsize=40:x=(w-text_w)/2:y=(h-text_h)/2+55:enable='gte(t,0.6)'"
& ffmpeg -hide_banner -loglevel warning -y -f lavfi -i 'color=c=0x0A0E1A:s=1920x1080:r=30:d=2.5' `
    -vf $vfCart -c:v libx264 -pix_fmt yuv420p $cartela
Check

# ============ 2) master: cartela + cena + legendas queimadas ============
Write-Host '[2/6] Master 1080p com legendas...'
$chain = @()
foreach ($c in $caps) {
    $chain += "drawtext=fontfile=$fontSemi" + ':textfile=' + "$legDir/$($c.f)" +
        ":enable='between(t,$($c.a),$($c.b))':fontcolor=white:fontsize=$($c.size)" +
        ":x=(w-text_w)/2:y=$($c.y):box=1:boxcolor=0x0A0E1A@0.82:boxborderw=18"
}
$capChain = $chain -join ','
$fc = '[0:v]scale=1920:1080,setsar=1,fps=30,format=yuv420p[v0];' +
      '[1:v]scale=1920:1080,setsar=1,fps=30,format=yuv420p[v1];' +
      "[v0][v1]concat=n=2:v=1:a=0,$capChain[vout]"
& ffmpeg -hide_banner -loglevel warning -y -i $cartela -i $scene `
    -filter_complex $fc -map '[vout]' -an -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p $master
Check

# ============ 3) encode do site (H.264, sem audio, faststart, <=8MB) ============
Write-Host '[3/6] MP4 do site...'
& ffmpeg -hide_banner -loglevel warning -y -i $master -an -c:v libx264 -profile:v high `
    -pix_fmt yuv420p -crf 23 -preset slow -movflags +faststart $siteMp4
Check
if ((SizeMB $siteMp4) -gt 8) {
    Write-Host '  Passou de 8MB - reencodando com CRF 26...'
    & ffmpeg -hide_banner -loglevel warning -y -i $master -an -c:v libx264 -profile:v high `
        -pix_fmt yuv420p -crf 26 -preset slow -movflags +faststart $siteMp4
    Check
}

# ============ 4) WebM (segunda fonte) ============
Write-Host '[4/6] WebM (pode demorar alguns minutos)...'
& ffmpeg -hide_banner -loglevel warning -y -i $master -an -c:v libvpx-vp9 -crf 32 -b:v 0 -row-mt 1 $siteWebm
Check

# ============ 5) teaser do Topo (720p, ~10s, sem legendas/cartela) ============
Write-Host '[5/6] Teaser 720p...'
$fcT = '[0:v]scale=1920:1080,setsar=1,fps=30[v];[v]split=4[t1][t2][t3][t4];' +
    "[t1]trim=start=$($tzr[0].a):end=$($tzr[0].b),setpts=PTS-STARTPTS[s1];" +
    "[t2]trim=start=$($tzr[1].a):end=$($tzr[1].b),setpts=PTS-STARTPTS[s2];" +
    "[t3]trim=start=$($tzr[2].a):end=$($tzr[2].b),setpts=PTS-STARTPTS[s3];" +
    "[t4]trim=start=$($tzr[3].a):end=$($tzr[3].b),setpts=PTS-STARTPTS[s4];" +
    '[s1][s2][s3][s4]concat=n=4:v=1:a=0,scale=1280:720,format=yuv420p[vout]'
& ffmpeg -hide_banner -loglevel warning -y -i $scene -filter_complex $fcT -map '[vout]' `
    -an -c:v libx264 -profile:v high -crf 26 -preset slow -movflags +faststart $teaser
Check
if ((SizeMB $teaser) -gt 1.5) {
    Write-Host '  Passou de 1,5MB - reencodando com CRF 30...'
    & ffmpeg -hide_banner -loglevel warning -y -i $scene -filter_complex $fcT -map '[vout]' `
        -an -c:v libx264 -profile:v high -crf 30 -preset slow -movflags +faststart $teaser
    Check
}

# ============ 6) posters ============
Write-Host '[6/6] Posters...'
& ffmpeg -hide_banner -loglevel warning -y -ss 16.0 -i $master -frames:v 1 -q:v 3 "$dir/flownc-demo-poster.jpg"
Check
& ffmpeg -hide_banner -loglevel warning -y -ss 1.0 -i $teaser -frames:v 1 -q:v 3 "$dir/hero-demo-poster.jpg"
Check

Write-Host ''
Write-Host '================= PRONTO ================='
Write-Host ("  {0}  ({1} MB)" -f $siteMp4,  (SizeMB $siteMp4))
Write-Host ("  {0}  ({1} MB)" -f $siteWebm, (SizeMB $siteWebm))
Write-Host ("  {0}  ({1} MB)" -f $teaser,   (SizeMB $teaser))
Write-Host ("  {0}" -f "$dir/flownc-demo-poster.jpg")
Write-Host ("  {0}" -f "$dir/hero-demo-poster.jpg")
Write-Host ("  master de arquivo: {0}" -f $master)
Write-Host 'Confira o checklist da secao 9 do LP_v4_guia-flow.md antes de mostrar ao Mestre.'
