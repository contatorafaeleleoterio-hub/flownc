# Manifesto de arquivamento — 2026-06-27

Rotina de limpeza (protocolo `docs/operacional/PROTOCOLO-DE-LIMPEZA.md`).
Arquivar ≠ apagar: arquivos movidos com `git mv` (histórico preservado).

| Caminho original | Novo caminho | Motivo |
|---|---|---|
| `docs/planos/MISAO-SISTEMA-FIEL-AO-CONTRATO.md` | `_arquivo/2026-06-27/docs/planos/MISAO-SISTEMA-FIEL-AO-CONTRATO.md` | Plano de alinhar a tela de Lote (QWidgets) ao contrato via port manual — abordagem abandonada pela decisão de renderizar o HTML direto (change `usar-html-contrato-como-ui-real`, que proíbe port manual). |
| `docs/Protocolos/PROTOCOLO-EXECUCAO-MISSAO-LOTE.md` | `_arquivo/2026-06-27/docs/Protocolos/PROTOCOLO-EXECUCAO-MISSAO-LOTE.md` | Protocolo de execução da mesma missão de port manual do Lote — superado pela UI-HTML. |
| `docs/Protocolos/README.md` | `_arquivo/2026-06-27/docs/Protocolos/README.md` | Índice da pasta `Protocolos/` referente à missão arquivada. |

**Mantidos na pasta `docs/Protocolos/`:** `PROTOCOLO-REVISAO-VISUAL.md` (decisão do Mestre).

## Restaurar
`git mv _arquivo/2026-06-27/<novo> <original>`. Histórico completo: `git log --follow <arquivo>`.
