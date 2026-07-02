# ITEM 13 — Modelo conceitual de dados (P0 · fundação)

## 1. Problema / objetivo
Formalizar o modelo `Programa` / `Alteracao` / `ResultadoExecucao` para suportar status por alteração, execução parcial (contadores + timestamp) e derivar avisos em vez de armazená-los. Base para os itens 5, 10, 11.

## 2. Comportamento atual (arquivo:linha)
- Estado da ponte: `Programa` = `{id,name,path,mod,size,chips}` (`flownc/ui/web_bridge.py:121`; helper `_program_from_path`). **CONFIRMADA.**
- Edições vivem em `self._edits: list[tuple[str, Edicao]]` (`web_bridge.py:144`) e são projetadas em `chips` por programa. **CONFIRMADA.**
- Execução: flag global JS `let executed=false` (`01-…html:1643`); não há por-programa `execucao`. Chip vira `applied` só pela flag global (`01-…html:2174`). **CONFIRMADA.**
- Avisos: derivados na hora (`chips.filter(c=>c.conflict)` em `updateStats` `01-…html:2363`) — já derivados, não armazenados. **CONFIRMADA (bom).**

## 3. Componentes envolvidos
Estado JSON da ponte; `chips` no HTML (`renderFiles` `01-…html:2196`); resumo (`updateStats` 2361).

## 4. Arquivos envolvidos
`flownc/ui/web_bridge.py` (schema do estado), `flownc/core/` (tipos de `Edicao`), `docs/_canonico/07-ARQUITETURA.md` (tabela do estado JSON), `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (consumo).

## 5. Estados envolvidos
- `programs[].chips[]` — escreve ponte (`createEdit`/`runCheck`/`publish`), lê JS.
- `edits[]` (`self._edits`) — escreve ponte, resumo em `summary`.
- **Falta:** campo `status` por chip padronizado e `execucao: ResultadoExecucao|null` por programa.

## 6. Impactos
- **Área de Trabalho:** ✅ campo `status` do chip + `execucao` por programa.
- **Editor:** ❌ não se aplica.
- **Execução:** ✅ `runCheck`/`publish` passam a preencher `status` e `execucao` (aplicadas/total/timestamp).

## 7. Dependências
Nenhuma a montante. É pré-requisito de **11, 10, 5, 3, 1**.

## 8. Riscos / regressão
Mudar o schema JSON quebra o render se o HTML não for sincronizado na mesma leva. Manter retrocompat lendo `edits`/`chips` como hoje. Testes de serialização da ponte.

## 9. Migração / alteração arquitetural
Sim, justificada: introduzir união discriminada em `Edicao` por tipo (sub/ins/ren/rem) já parcialmente existe no core — confirmar e padronizar `status ∈ {pendente,valida,executada,nao_encontrada,nao_aplicavel,conflito}`. Hoje o único sinal é `conflict:bool` (`01-…html:2323`) — insuficiente para os 6 estados da spec.

## 10. Melhorias adicionais
Alinhar os nomes com a tabela "Estados da alteração" já existente em `07-ARQUITETURA.md:103-109` (Rascunho/Válida/Órfã/Conflito) — a spec propõe 6 estados; unificar vocabulário para não criar um terceiro dicionário.

## 11. Validar com o Mestre
- Adotar exatamente os 6 status da spec **ou** mapear para os 4 já documentados em `07-ARQUITETURA.md`?
- `execucao` por programa deve persistir entre sessões (Histórico) ou só na sessão?

## ✅ DECISÃO DO MESTRE (02/07/2026) — lista de **5 situações**
Unificar as duas listas numa só, com um sinal visual próprio para cada:

| # | Situação (`status`) | Significado | Sinal | Publica? |
|---|---------------------|-------------|-------|----------|
| 1 | `pendente` | montei, ainda não executei | chip normal | ✅ |
| 2 | `aplicada` | executou e deu certo | chip verde ✓ | — (já feita) |
| 3 | `nao_encontrada` | o código não existe naquele programa | aviso ⚠ | ✅ (0 ocorrência) |
| 4 | `conflito` | mesmo código com dois destinos no mesmo programa | aviso ⚠ vermelho | ❌ bloqueia |
| 5 | `orfa` | alteração sem nenhum programa marcado | aviso ⚠ | ❌ bloqueia |

- **"Rascunho" descartado:** no FlowNC a alteração só entra completa; o estado quase nunca aparece.
- Mapeamento com `07-ARQUITETURA.md:103-109`: `Válida→pendente`, `Órfã→orfa`, `Conflito→conflito` (mantidos); acrescidos `aplicada` e `nao_encontrada` (execução).
- Esta lista de 5 é a **fonte única** de decisão de render dos itens 1, 3, 5, 12.
