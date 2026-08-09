# ITEM 04 — Fluxo de seleção da lista de programas (P2)

## 1. Problema / objetivo
Row click = toggle seleção; ações explícitas por botão. `Shift+clique` = intervalo; `Ctrl/Cmd+clique` = toggle individual; ✎ = editor; ✕ = excluir; duplo clique = decisão em aberto. `stopPropagation` nos internos; linha inteira clicável (Fitts).

## 2. Comportamento atual (arquivo:linha)
- **Divergência central:** clicar na linha **abre o editor**, não seleciona — `rowEdit` chama `openEditor` (`01-…html:2280-2285`). Seleção só pelo checkbox `.chk` (`toggleSel` 2264, disparado no `.chk` 2224). **CONFIRMADA — inverte a convenção da spec.**
- `rowEdit` já ignora cliques em `.chk/.act/.chip/.chip-more/.exprow-expand` (2281) — base de `stopPropagation` presente. **CONFIRMADA.**
- Sem Shift/Ctrl+clique (sem seleção de intervalo). **CONFIRMADA.**
- ✎ "Editar" e ✕ "Excluir" já são botões na `.act` (2228). **CONFIRMADA.**

## 3. Componentes envolvidos
`rowEdit` (2280), `toggleSel`/`toggleAll` (2264-2274), `.exprow` (2223), `.act` (2228).

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html`, `web_bridge.py:selectProgram` (já suporta múltiplos), DS (estados de linha selecionável/hover).

## 5. Estados envolvidos
`selectedProgramIds` (item 11). Introduzir "âncora" da última seleção para Shift+intervalo (UI state).

## 6. Impactos
- **Área de Trabalho:** ✅ inverter comportamento do clique na linha (select em vez de abrir editor).
- **Editor:** ⚠ o editor deixa de abrir por clique na linha → passa a abrir só por ✎. Confirmar com item 8 (Editor 2D já usa "clique na linha = trocar arquivo aberto" no modo editor — `02-CONTEXTO §17.2`).
- **Execução:** ❌.

## 7. Dependências
Relaciona com **8** (o modo editor usa clique-na-linha como navegação). Precisa decidir sem conflito.

## 8. Riscos / regressão
Alto potencial de conflito com a ergonomia já firmada do Editor 2D (linha = navegar arquivo no modo `.editing`). Solução: **fora do modo editor**, clique na linha = seleciona; **dentro do modo editor**, clique = troca arquivo. Documentar.

## 9. Migração / alteração arquitetural
Nenhuma estrutural; mudança de handlers + âncora de seleção.

## 10. Melhorias adicionais
`cursor:pointer` + hover na `.exprow` (parte já há `.exprow.sel`); garantir área clicável total exceto zonas de ação.

## 11. Validar com o Mestre — **DECISÃO NECESSÁRIA**
- Clique na linha deve **selecionar** (spec) — isso remove "abrir editor por clique na linha" fora do modo editor. Confirmar (contradiz o comportamento atual).
- Duplo clique na linha = abrir editor (spec sugere) ou nada?

## ✅ DECISÃO DO MESTRE (02/07/2026)
- Clique na linha **passa a marcar/desmarcar o programa** (fora do modo editor). **O checkbox continua existindo e funcionando** — os dois selecionam. Editor abre só pelo ✎.
