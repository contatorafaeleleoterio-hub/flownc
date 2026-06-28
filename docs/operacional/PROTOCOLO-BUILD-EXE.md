# PROTOCOLO-BUILD-EXE — Protocolo de Geração e Validação de Executável (.exe)

Este protocolo define os passos operacionais para compilar, atualizar e validar o executável portátil do **FlowNC** usando o PyInstaller e sua interface Web embarcada.

---

## 1. Localização dos Arquivos Relevantes

*   **Configuração de Build (PyInstaller Spec):**
    ```
    C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\FlowNC.spec
    ```
*   **Script de Build Automatizado (PowerShell):**
    ```
    C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\build_exe.ps1
    ```
*   **Dados e Perfis de Máquinas (Presets):**
    ```
    C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\data
    ```

---

## 2. Processo de Execução do Build

### Execução via Script
A partir de um terminal PowerShell no diretório do projeto:
```powershell
powershell -ExecutionPolicy Bypass -File flownc/build_exe.ps1
```
*O script garante que a compilação do executável ocorra na pasta correta (`flownc/dist/FlowNC/`) e copia a pasta `data/` de presets operacionais juntamente com o arquivo informativo portátil.*

---

## 3. Validação de Inicialização (Smoke Test)

Após a geração do executável, execute o teste de validação para certificar-se de que a aplicação se comporta de forma estável e a interface abre sem falhas de carregamento:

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

---

## 4. Distribuição
A pasta final gerada e pronta para cópia em pen drive é:
```
C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC
```
O executável principal é:
```
C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC\FlowNC.exe
```
