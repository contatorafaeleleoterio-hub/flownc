# Handoff — FlowNC — 28/06/2026

Status: Renovação do empacotamento PyInstaller concluída e validada (corrigida discrepância de diretórios que impedia a inicialização da Web UI).

Feito nesta sessão:
- **Renovação de Build do Executável (.exe)**:
  - Excluído o arquivo de especificação obsoleto `flownc/FlowNC-portatil.spec`.
  - Reconstruído o arquivo `flownc/FlowNC.spec` substituindo os caminhos absolutos locais do PC de desenvolvimento por caminhos relativos genéricos e portáteis.
  - Corrigida discrepância de pastas do PyInstaller: o script `flownc/build_exe.ps1` foi ajustado com `--distpath` e `--workpath` para forçar o build para dentro de `flownc/dist/` (antes caía na raiz em `dist/` do workspace, fazendo com que o executável antigo de `flownc/dist/FlowNC/` rodasse em branco por não ter o HTML da Web UI embarcado).
  - Executado o novo build e validado o funcionamento do `FlowNC.exe` gerado em `flownc/dist/FlowNC/`, confirmando que ele inicializa com sucesso e traz todos os recursos embutidos.

Onde parou: O empacotamento portátil do executável foi unificado e está 100% pronto e portátil para distribuição offline.
Próximo passo: Prosseguir com a fase final de validação manual da aplicação Web UI embarcada ou novos aprimoramentos de interface.
