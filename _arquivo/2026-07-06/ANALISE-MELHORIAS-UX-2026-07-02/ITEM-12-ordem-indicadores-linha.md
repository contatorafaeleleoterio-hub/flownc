# ITEM 12 — Modelo de indicadores na linha (ordem de leitura) (P2)

## 1. Problema / objetivo
Ordem F-pattern: `[☑] [Nome] [✓ exec] [⚠ n] [chips…] [+N] [✎] [✕]`. Nome com largura mínima; badge `⚠ n` quando >1 aviso; ✎/✕ do **programa** à direita, distintos dos ✎/✕ dos chips; zona de ações à direita separada por espaçamento.

## 2. Comportamento atual (arquivo:linha)
- Ordem atual da `.exprow`: `[chk] [nm-line: dot + nome + ✓ + chips] [data] [tamanho] [.act: Editar/Excluir]` (`01-…html:2223-2228`). **CONFIRMADA.**
- Nome, `edited-mark ✓` e chips estão **todos** dentro de `.nm-line` (2225); não há badge `⚠ n` agregado (avisos aparecem só como chips warn). **CONFIRMADA (falta `⚠ n`).**
- Colunas data/tamanho (`col-dt`/`col-sz`) entre nome e ações (2226-2227) — a spec não as cita mas existem. **CONFIRMADA.**
- ✎/✕ do programa na `.act` à direita (2228); ✎/✕ dos chips ainda não existem no chip (item 1). **CONFIRMADA.**

## 3. Componentes envolvidos
`renderFiles` markup da linha (2222-2229), CSS de colunas (`.col-dt`/`.col-sz`), `.act`.

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html`, DS (badge `⚠ n`, ordem de indicadores da linha).

## 5. Estados envolvidos
Deriva de `execucao` (✓ exec), `chips` (avisos → `⚠ n`), `selecionado` (☑). Nenhum novo.

## 6. Impactos
- **Área de Trabalho:** ✅ reordenar indicadores + badge `⚠ n` + garantir largura mínima do nome.
- **Editor:** ❌.
- **Execução:** ✅ posição do `✓ exec` depende de `execucao` (item 5).

## 7. Dependências
Depende de **1, 3, 5** (chips, avisos, execução definidos). Coordena com **7** (ações do painel) e **4** (seleção).

## 8. Riscos / regressão
As colunas data/tamanho existentes conflitam com o layout linear da spec. Decidir se `[✓ exec][⚠ n]` entram antes das colunas ou se as colunas permanecem. Manter nome sem ser esmagado pelos chips (`min-width` no nome, `chips-cell{min-width:0}` já em 424).

## 9. Migração / alteração arquitetural
Nenhuma. Reordenação de markup + novo badge no DS.

## 10. Melhorias adicionais
Distinguir tamanho/posição dos ✎/✕ do programa vs do chip (spec) — reforça o item 1.

## 11. Validar com o Mestre
- Manter as colunas "Modificado/Tamanho" (existem hoje) ou remover para adotar a linha estritamente linear da spec?
- `✓ exec` e `⚠ n` antes dos chips (spec) — confirmar posição vs colunas.
