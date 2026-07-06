> **DECIDIDO (entrevista 06/07)** — especificação vigente e tarefa correspondente em `02-BACKLOG-REFINADO.md`. Este PEND é o registro do achado da auditoria, não a spec.

# PEND-01 — Lista não exibe 10 programas visíveis

**Severidade:** 🔴 · **Origem:** etapa A2 do plano UX Explorer · **Status:** pendente de correção

## O que foi pedido
Em 1366×768, a lista de programas do explorer deve exibir **10 programas visíveis sem scroll da página** (scroll interno da lista é permitido; a meta vale para a lista, não para a tela).

## Estado verificado (2026-07-06)
- Commit `7b3536b` deu a A2 como concluída, mas o Mestre confirma visualmente que a meta não é atingida no app.
- No contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` a linha `.exprow` (linha 484) **não tem altura travada** (`min-height`/`height`); a densidade depende de padding e do conteúdo dos chips, então a meta não é garantida por contrato.
- Blocos acima da lista (busca + barra de ações + cabeçalhos) consomem altura e reduzem as linhas visíveis.

## Correção esperada (não executar sem "pode seguir")
1. Medir no app real (1366×768) quantas linhas cabem hoje e o que consome a altura.
2. Travar a densidade no DS (`03/04`) e no contrato: altura de linha fixa + altura mínima da `.explorer-wrap` que garanta 10 linhas.
3. Considerar o impacto da remoção da barra de ações (PEND-03) — remove ~40px e ajuda na meta. Executar PEND-03 antes.

## Arquivos
`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (CSS `.exprow`/`.explorer-wrap`, ~linhas 470-500) · `docs/_canonico/03-DESIGN-SYSTEM.html` · `flownc/ui/` (HTML embutido).

## Critério de conclusão
Com 15 programas carregados em 1366×768, 10 linhas visíveis simultaneamente na lista, validado no app real + protocolo de revisão visual.
