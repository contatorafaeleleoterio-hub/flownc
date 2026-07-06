# Handoff

status: em_andamento
frente: plano-ux-explorer-granular
onde_parou: Concluida etapa F2 (Ajustar bridge/core para confirmar ou cancelar a edicao da chip)
proxima_etapa: G1 (Migrar o indice legado de maquinas)

## Feito nesta sessao
- D2/E1/E2 concluidas (merge nao destrutivo da pasta, auto-recolhimento da sidebar no importador, sidebar sem scroll em 1366x768).
- F1: lapis (`editChip`) nao remove mais a chip de imediato — estado `editingChip`/`.chip-editing` mantem a chip original visivel/travada ate `Salvar alteracoes` ou `Cancelar edicao` (botoes novos no compositor).
- F2: novo `FlowNCBridge.updateProgramEdit()` substitui a edicao corrigida no MESMO indice da lista (nao no fim), preservando a ordem das chips do programa; se a edicao era compartilhada com outro programa, so a fatia deste sai (a do outro fica intacta). `addEdit()` no contrato chama esse metodo quando ha chip em edicao.
- 3 testes novos em `test_web_bridge.py`; suite completa 267 passed, ruff limpo, `node --check` ok, mypy sem erros novos.

## Proximo passo
- Executar a etapa G1 (Migrar o indice legado de maquinas para MAQ-01..05) — ver `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md`.
