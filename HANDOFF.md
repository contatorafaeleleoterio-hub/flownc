# Handoff — FlowNC — 29/06/2026

Status: **Refatoração visual + backend de perfis/snippets CONCLUÍDOS e validados.** Próximo bloco = validar a integração ponta-a-ponta e build.

Feito (visual — esta sessão):
- Fases 0–3 do `PLANO-REFAT-VISUAL.md` fechadas: DS v2.4.0 (`03`/`04`), 13 itens no contrato `01`, QA verde. Relatórios em `docs/operacional/` (`RELATORIO-AUDITORIA-VISUAL.md`, `RELATORIO-CONCLUSAO-LOOP.md`, `baseline-qa.txt`).
- Ajustes pós-revisão do Mestre: botão recolher = só-seta circular centralizada (`.sbnav-toggle`); token `--h-ghost:34px` definido (corrige todos os botões fantasma); "Modelos salvos"+"Salvar modelo" movidos pro cabeçalho ao lado das abas.
- Commits visuais: `b8edac0`, `0f9dbfc`, `276095c`, `2f12b8f` (master, sem push).

Feito (backend — sessão anterior, commit `d330ca3`):
- `core/machine_store.py` (index.json, listar/criar máquina, migração idempotente); `app_paths.py` resolve caminhos da máquina ativa.
- `ui/web_bridge.py`: slots `listMachines`/`selectMachine`/`createMachine`/`saveSnippet`/`deleteSnippet`; suporte a `anchor` p/ inserção `after`.
- Contrato `01` ligado à ponte: seletor de máquina + paleta/autocomplete alimentados em tempo real; modais nativos `#modal-addmachine`, `#modal-snippet`, `#modal-delete-snippet`. 226/226 testes verdes.

Onde parou: visual e backend prontos no código; falta validar juntos no app real e empacotar.

Próximo passo: (1) smoke do app real (`flownc\.venv\Scripts\python.exe flownc/main.py`) exercitando trocar máquina + salvar/excluir snippet pela ponte; (2) se ok, build do EXE portátil (`docs/operacional/PROTOCOLO-BUILD-EXE.md`); (3) só então novas features do PRD. Mudança OpenSpec `openspec/changes/seletor-maquina-backend/` pode ser arquivada com `opsx:archive` se tudo bater.

Blockers: nenhum. Rodar python/git pela ferramenta **Bash/Git Bash** (PowerShell-Tool não captura console de subprocesso). Há baselines PNG em `_descarte/openspec-changes/.../baseline/` modificadas pelo `visual_check` — área obsoleta, ignorar.

Arquivos-chave: `flownc/core/machine_store.py`, `flownc/ui/web_bridge.py`, `flownc/core/app_paths.py`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.

Retomar com: "continuar".
