# Handoff — FlowNC — 28/06/2026

Status: Renovação do empacotamento PyInstaller e criação de protocolo/skill de build portátil concluídas.

Feito nesta sessão:
- **Build Portátil (.exe)**:
  - Removido `FlowNC-portatil.spec` obsoleto.
  - Tornou `FlowNC.spec` e `build_exe.ps1` portáteis com caminhos 100% relativos.
  - Corrigido `--distpath` no script para evitar que o executável fosse gerado fora de `flownc/dist/`.
  - Validou com smoke test estável o novo `FlowNC.exe` com a Web UI embarcada.
- **Protocolo & Automatização de Build**:
  - Criado o protocolo de distribuição e smoke test em `docs/operacional/PROTOCOLO-BUILD-EXE.md`.
  - Criada a Skill ativável por triggers em `.agents/skills/build-exe/SKILL.md` para execução automatizada em sessões futuras.

Onde parou: Todo o fluxo de empacotamento e validação do executável está homologado e automatizado por Skill.
Próximo passo: Prosseguir com novos aprimoramentos e validação da Web UI.
