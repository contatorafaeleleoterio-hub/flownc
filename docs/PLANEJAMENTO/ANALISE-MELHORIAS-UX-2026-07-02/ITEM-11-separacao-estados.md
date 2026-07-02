# ITEM 11 — Separação clara entre estados (P0 · fundação)

## 1. Problema / objetivo
Tornar explícitas 4 dimensões ortogonais de estado, cada uma com indicador próprio, e mover a validação do nível "programa" para o nível "alteração".

| Dimensão | Valores | Onde vive | Indicador |
|---|---|---|---|
| Seleção | sel/não | UI (`selectedProgramIds`) | checkbox + highlight |
| Alterações | vazio/possui | derivado `chips.length` | chips |
| Execução | nunca/executado/executando/parcial | domínio | ✓ / spinner / `n/m ✓` |
| Validação | ok/não-encontrado/não-aplicável/conflito | **por alteração** | ⚠ por alteração |

## 2. Comportamento atual (arquivo:linha)
- Seleção: separada em `selectedProgramIds` (`web_bridge.py:78,228`), highlight `.exprow.sel` (`01-…html:2223`). **CONFIRMADA.**
- Alterações: `chips.length` (`01-…html:2209`). **CONFIRMADA.**
- Execução: só flag global `executed` (`01-…html:1643`) — não há estado por-programa nem "executando"/"parcial". **CONFIRMADA (lacuna).**
- Validação: hoje é `conflict:bool` no chip (`01-…html:2323`) → é **por alteração** (bom), mas só binário. **CONFIRMADA.**

## 3. Componentes envolvidos
`renderFiles` (2196), `updateStats` (2361), badge de programa `edited-mark` (2225).

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html`, `web_bridge.py`, `07-ARQUITETURA.md` (documentar as 4 dimensões).

## 5. Estados envolvidos
`selectedProgramIds` (UI), `chips[].status` (novo, item 13), `programs[].execucao` (novo, item 13). Programa **agrega**: "possui avisos" = ∃ chip com status de falha (derivado, nunca armazenado).

## 6. Impactos
- **Área de Trabalho:** ✅ cada dimensão com indicador único; nada representa 2 dimensões.
- **Editor:** ❌ não se aplica.
- **Execução:** ✅ dimensão execução ganha "executando"/"parcial".

## 7. Dependências
Depende de **13** (precisa de `status` e `execucao`). Habilita **1, 3, 5, 12**.

## 8. Riscos / regressão
Baixo — é reorganização conceitual. Risco: duplicar fonte de verdade se algum aviso for armazenado. Regra: estados derivados sempre computados.

## 9. Migração / alteração arquitetural
Sem migração de dados; formalização. Documentar a tabela das 4 dimensões em `07-ARQUITETURA.md` (hoje há a máquina de estados do lote em 111-121, mas não a matriz ortogonal por programa/alteração).

## 10. Melhorias adicionais
Highlight da linha selecionada (`.exprow.sel`) e o `edited-mark ✓` (2225) hoje podem se confundir com "executado". Distinguir claramente "tem edição planejada" (✓ neutro) de "executado" (✓ verde) — ver item 5.

## 11. Validar com o Mestre
- Confirmar que "possui avisos" no nível do programa é só agregação visual (badge `⚠ n`), sem estado próprio.
