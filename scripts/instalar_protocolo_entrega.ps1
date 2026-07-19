# ==============================================================================
# instalar_protocolo_entrega.ps1 — Instalador de 1 Clique do Protocolo FlowNC
# ==============================================================================
# Este script registra o protocolo customizado "flownc-cmd://" no Registro do 
# Windows do usuário atual (HKCU). 
#
# Com isso, ao clicar nos botões "📂 Abrir no Explorer" ou "📝 Bloco de Notas"
# dentro do Painel Interativo de Entrega (file:///.../_sessao/entrega.html),
# o navegador dispara este comando no Windows, abrindo o Explorer selecionando
# o arquivo exato ou abrindo o Bloco de Notas instantaneamente!
# ==============================================================================

$ErrorActionPreference = "Stop"

Write-Host ">>> Instalando protocolo 'flownc-cmd://' no Registro do Windows (HKCU)..." -ForegroundColor Cyan

# Caminho do script manipulador
$scriptHandlerPath = Join-Path $PSScriptRoot "flownc_handler.ps1"

# Cria o script manipulador flownc_handler.ps1 que processa a URI recebida
$handlerCode = @'
param([string]$uri)

# Remove o prefixo flownc-cmd://
$raw = $uri -replace '^flownc-cmd://', '' -replace '/$', ''

# Decodifica URL encoding
Add-Type -AssemblyName System.Web
$decoded = [System.Web.HttpUtility]::UrlDecode($raw)

# Analisa a ação (explorer/select vs notepad)
if ($decoded -match '^explorer/select\?(.*)$') {
    $targetPath = $matches[1] -replace '/', '\'
    if (Test-Path $targetPath) {
        Start-Process "explorer.exe" -ArgumentList "/select,`"$targetPath`""
    } else {
        Start-Process "explorer.exe" -ArgumentList "`"$targetPath`""
    }
} elseif ($decoded -match '^notepad\?(.*)$') {
    $targetPath = $matches[1] -replace '/', '\'
    if (Test-Path $targetPath) {
        Start-Process "notepad.exe" -ArgumentList "`"$targetPath`""
    }
} elseif ($decoded -match '^explorer\?(.*)$') {
    $targetPath = $matches[1] -replace '/', '\'
    Start-Process "explorer.exe" -ArgumentList "`"$targetPath`""
}
'@

Set-Content -Path $scriptHandlerPath -Value $handlerCode -Encoding UTF8
Write-Host "✔ Manipulador criado em: $scriptHandlerPath" -ForegroundColor Green

# Comando que será executado pelo Windows ao chamar flownc-cmd://
$psExe = (Get-Command powershell.exe).Source
$commandString = "`"$psExe`" -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$scriptHandlerPath`" `"%1`""

# Registra no Registro do Usuário (HKCU — Não requer permissão de Administrador!)
$regPath = "HKCU:\SOFTWARE\Classes\flownc-cmd"

if (Test-Path $regPath) { Remove-Item $regPath -Recurse -Force }

New-Item -Path $regPath -Force | Out-Null
Set-ItemProperty -Path $regPath -Name "(Default)" -Value "URL:FlowNC Delivery Protocol"
Set-ItemProperty -Path $regPath -Name "URL Protocol" -Value ""

New-Item -Path "$regPath\shell\open\command" -Force | Out-Null
Set-ItemProperty -Path "$regPath\shell\open\command" -Name "(Default)" -Value $commandString

Write-Host "✔ Protocolo 'flownc-cmd://' registrado com sucesso no Registro do Windows!" -ForegroundColor Green
Write-Host "==========================================================================" -ForegroundColor Cyan
Write-Host "PRONTO! Agora os botões de Explorer e Bloco de Notas dentro de qualquer" -ForegroundColor White
Write-Host "painel 'entrega.html' abrirão instantaneamente com 1 clique no navegador!" -ForegroundColor White
Write-Host "==========================================================================" -ForegroundColor Cyan
