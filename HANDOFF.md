# Handoff — FlowNC — 02/07/2026

Status: **P0 (fundação) COMPLETA + 1º item P1 fechado.** ITEM-13, 11, 10 e 01 implementados e arquivados. 248 testes verdes, ruff limpo.

Feito nesta sessão:
- **ITEM-11** (4 dimensões ortogonais de estado): matriz documentada em `07-ARQUITETURA.md`; regras (avisos derivados, "executando" só-visual, "parcial" derivado); 5 testes de ortogonalidade (`test_dimensoes_estado.py`). Change arquivada; spec `dimensoes-estado-lote`.
- **ITEM-10** (acúmulo independe da seleção): `selectProgram` deixou de podar `_edits` ao desmarcar (decisão do Mestre: alteração fica; remove só pelo ✕). Teste antigo reescrito + 3 regressões. Princípio 6 no `02-CONTEXTO §10`. Change arquivada; spec `acumulo-alteracoes-por-programa`.
- **ITEM-01** (anatomia do chip): ícone + resumo ≤20 + ✎/✕ on-hover + tooltip 500ms + teclado. DS `03/04` v2.6.0 (CSS + 2 demos: "Estados" e "Listas e cartões") → contrato `01` idêntico à cópia aprovada. Sem mudança de backend (✎ reusa `switchTab`+`removeProgramEdit`). Change arquivada; spec `chip-alteracao`.
- **Playbook para itens VISUAIS** criado em `00-ORDEM-DE-EXECUCAO.md` (script Python p/ editar o HTML gigante sem lê-lo; DS→contrato idênticos; reuso > backend; só pytest p/ regressão).

Onde parou: ITEM-01 fechado e arquivado. Nenhuma change OpenSpec ativa. Nada commitado ainda (fazer no commit de fim de sessão).

Próximo passo: **ITEM-03** (diferenciar chip × aviso) — item VISUAL, seguir os 6 passos + playbook visual. Ler `00-ORDEM-DE-EXECUCAO.md` primeiro.

Blockers: nenhum.

Retomar com: "continuar"
