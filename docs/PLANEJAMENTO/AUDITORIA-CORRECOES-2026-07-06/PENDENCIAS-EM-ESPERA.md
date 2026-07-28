# Pendências em espera — Correções do painel (item 4 da FILA)

> **Status: EM ESPERA até segunda ordem do Mestre (2026-07-28).**
> Não executar. Este documento apenas registra o que ficou pendente do backlog
> `02-BACKLOG-REFINADO.md`, verificado item a item nesta data. Retomar só quando o Mestre liberar.

## Contexto da verificação (2026-07-28)

Verificação real feita no contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e na bridge
`flownc/ui/web_bridge.py`. Descoberta: várias correções que pareciam prontas **não foram portadas para o
painel real** — foram tratadas apenas na maquete experimental (`docs/experimento-explorer/`, Rodadas 3/4),
que é isolada e não foi levada ao app. O backlog do item 4 mira o painel **real** (contrato `01`).

## Já concluídas (não fazem parte da espera)

- **T1** — "Acesso rápido" removido do contrato (grep `quick` no `01` = 0). ✅
- **T4** — Botão da linha já é textual "Editor 2D" (sem lápis). ✅
- **T12 / T13** — Guia automático 🗄️ arquivadas (14/07, decisão do Mestre).
- **T15–T18** — Arquivamento/sync ✅ desde 06/07.

## Pendentes — em espera até segunda ordem

| # | Tarefa | Verificação em 2026-07-28 |
|---|--------|---------------------------|
| 2 | Remover quick access da bridge | ❌ pendente — `web_bridge.py` ainda tem 16 referências a `quick` |
| 3 | Reordenar colunas + coluna **Tipo** | ❌ pendente — header da lista sem coluna "Tipo"; `f.type` não renderizado. **Precisa 1 decisão do Mestre:** indicadores viram coluna própria ou seguem junto do nome? |
| 5 | Alinhamento vertical fixo dos indicadores | ⚠️ não confirmado por grep — precisa revisão visual |
| 6 | Altura da lista (10 programas) + topo | ⚠️ não confirmado — precisa revisão visual em 1366×768 |
| 7 | Menus de ação fora do Editor 2D | ⚠️ não confirmado — precisa inspeção visual |
| 8 | Botão do menu retrátil retangular | ⚠️ não confirmado — precisa revisão visual |
| 9 | Estado inicial minimalista | ⚠️ não confirmado — precisa revisão visual |
| 10 | Pulsação laranja no botão "Adicionar pasta" | ❌ pendente — não há keyframes de pulsação nesse botão |
| 11 | Hierarquia visual + sidebar recolhida por padrão | ⚠️ não confirmado — precisa revisão visual |
| 14 | Atualizar DS + plano-base | ❌ pendente — depende das T1/T2 |

**Legenda:** ❌ confirmado pendente · ⚠️ não dá pra confirmar por grep, exige olho na tela renderizada.

## Como retomar

Quando o Mestre liberar: seguir a ordem e os passos atômicos do `02-BACKLOG-REFINADO.md`
(cada tarefa tem passos N.1→N.x + bloco de resiliência). A decisão da T3 (coluna de indicadores)
precisa ser respondida antes de tocar a tarefa 3.
