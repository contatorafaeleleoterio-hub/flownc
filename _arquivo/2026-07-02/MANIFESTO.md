# Manifesto de limpeza — 2026-07-02

| Origem | Destino | Motivo |
|---|---|---|
| `docs/operacional/PROTOCOLO-BUILD-EXE.md` | `_arquivo/2026-07-02/PROTOCOLO-BUILD-EXE.md` | Duplicado antigo; substituído por `docs/operacional/PROTOCOLO-DE-BUILD-EXE.md` (referenciado no CLAUDE.md) |
| `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/` (10 arquivos) | `_arquivo/2026-07-02/REFATORACAO-2026-06-29/` | Os 9 itens foram implementados e testados (30/06, 232 testes verdes). Auditoria pendente: `docs/PLANEJAMENTO/PLANO-VERIFICACAO-REFATORACAO.md` |
| `PLANO-DE-ACAO-LANCAMENTO.md` (raiz) | `_arquivo/2026-07-02/PLANO-DE-ACAO-LANCAMENTO.md` | Investigação do ".exe retrocedeu" concluída (era exe antigo); parte útil virou `PROTOCOLO-DE-BUILD-EXE.md` |
| `PLANO-REFACTOR-PALETA-BOTOES.md` (raiz) | `_arquivo/2026-07-02/PLANO-REFACTOR-PALETA-BOTOES.md` | Plano de 28/06 executado na refatoração concluída em 30/06 |

Nota: `docs/Protocolos/PROTOCOLO-REVISAO-VISUAL.md` **não foi arquivado** — foi refinado e movido para `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` (protocolo vivo de pós-implementação). Pasta `docs/Protocolos/` removida (vazia).

Restaurar: `git mv` de volta ao caminho de origem (histórico preservado; `git log --follow`).
