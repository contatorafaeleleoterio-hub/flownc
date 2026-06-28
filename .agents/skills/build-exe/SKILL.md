---
name: build-exe
description: Gera o executável portátil do FlowNC (FlowNC.exe) usando o PyInstaller e realiza os testes de validação. Use quando o usuário pedir para gerar executável, compilar, realizar build, atualizar o .exe ou criar versão portátil para teste.
license: MIT
metadata:
  author: Antigravity
  version: "1.0"
---

# Protocolo Operacional de Build e Validação do Executável (.exe)

Este protocolo define os passos necessários para compilar e validar o executável portátil do FlowNC, garantindo que a nova interface HTML (Web UI real) e todos os ativos de fontes e logos sejam empacotados corretamente de forma portátil.

---

## 1. Pré-requisitos
*   **Virtual Environment do Python:** Disponível na pasta `flownc/.venv`.
*   **PyInstaller Instalado:** Deve estar na versão 6.0+ no venv (validado com PyInstaller 6.20.0).
*   **Configurações do Build:** 
    *   Arquivo de especificação do PyInstaller: [FlowNC.spec](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/FlowNC.spec)
    *   Script PowerShell de automação: [build_exe.ps1](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/build_exe.ps1)

---

## 2. Passos para Geração do Build

### Método A: Execução via Script (Recomendado)
A partir de um terminal PowerShell no diretório do projeto:
```powershell
powershell -ExecutionPolicy Bypass -File flownc/build_exe.ps1
```
*Este script compila a aplicação forçando a saída para a pasta do projeto e copia os perfis operacionais e presets editáveis (`flownc/data/`) e as instruções (`flownc/PORTATIL_LEIA-ME.txt`) para a pasta final de distribuição.*

### Método B: Execução Manual do PyInstaller
Se optar por rodar o comando isoladamente a partir da raiz do projeto, você deve forçar o diretório de destino e de trabalho (`distpath` e `workpath`) para evitar discrepâncias:
```powershell
# Executa o PyInstaller com caminhos direcionados para flownc/
flownc\.venv\Scripts\python.exe -m PyInstaller --noconfirm --distpath "flownc/dist" --workpath "flownc/build" flownc/FlowNC.spec

# Copia os perfis de presets (data/) para a pasta final do executável
Copy-Item -Recurse -Force "flownc\data" "flownc\dist\FlowNC\data"

# Copia o informativo de distribuição
Copy-Item -Force "flownc\PORTATIL_LEIA-ME.txt" "flownc\dist\FlowNC\LEIA-ME.txt"
```

---

## 3. Validação e Teste (Smoke Test)

Após gerar o executável na pasta `flownc/dist/FlowNC/`, é obrigatório rodar um teste de integridade para garantir que a Web UI inicia perfeitamente sem falhas e sem crashs rápidos de importação.

Execute o seguinte comando no PowerShell:
```powershell
$exePath = "flownc\dist\FlowNC\FlowNC.exe"
Write-Host "Iniciando processo: $exePath"
$p = Start-Process -PassThru -FilePath $exePath
Start-Sleep -Seconds 5
if ($p.HasExited) {
    Write-Host "Erro: O executável parou de rodar. ExitCode: $($p.ExitCode)" -ForegroundColor Red
    exit 1
} else {
    Write-Host "Sucesso: O executável está rodando corretamente de forma estável!" -ForegroundColor Green
    Stop-Process -Id $p.Id -Force
    exit 0
}
```

*   **Critério de Sucesso:** O processo do executável deve continuar rodando estavelmente por no mínimo 5 segundos e a janela da interface gráfica (Web UI real carregando o painel de contrato canônico) deve se apresentar na tela.

---

## 4. Distribuição
A pasta final gerada e pronta para ser movida para pen drives ou distribuída para os programadores CNC é:
```
C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC
```
O executável principal é:
```
C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC\FlowNC.exe
```
