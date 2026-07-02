## Contexto

O ITEM-13 já introduziu `status` por alteração (validação) e `execucao` por programa (execução). A seleção sempre viveu separada em `selectedProgramIds` (`web_bridge.py:78`) e as alterações são derivadas dos chips. Portanto a separação **já existe de fato**; o ITEM-11 a torna **explícita e verificada**, sem mexer no render.

## Decisões

### 1. Agregação de avisos por programa = derivada, nunca armazenada
"Esse programa tem avisos?" é respondido contando na hora quantas alterações têm `status` de atenção (`nao_encontrada`/`conflito`/`orfa`). Não existe campo `p["temAvisos"]` ou similar. Motivo: evitar duas fontes de verdade (o `status` das alterações e um resumo que pode ficar desatualizado). O `summary.warnings` de `_recompute_summary` (`web_bridge.py:903`) já segue essa regra (conta `c.get("conflict")` na hora) e é mantido.

### 2. "Executando" e "parcial" não viram estado de backend
O `publish` é síncrono: quando retorna, a gravação já terminou. A animação de "barra enchendo"/spinner é efeito visual mantido no JS para dar percepção de progresso (decisão do Mestre) — não há estado `executando` no domínio. "Parcial" é `aplicadas < total` do `execucao`, calculado na hora. Nenhum enum novo, nenhum campo novo.

### 3. As 4 dimensões são ortogonais
Cada dimensão muda de forma independente das outras:
- Marcar/desmarcar um programa (seleção) não cria nem apaga alteração.
- Criar uma alteração (alterações) não marca programa nem executa.
- Executar (execução) não altera a seleção nem o número de chips.
- A validação (`status`) é por alteração; o programa só **agrega** visualmente.

Exceção conhecida e intencional: desmarcar um programa **remove-o do escopo** das alterações (`selectProgram`, `web_bridge.py:239`) — isso não fere a ortogonalidade porque é uma consequência de domínio (uma alteração sem nenhum programa marcado vira `orfa`), não um indicador representando duas dimensões.

## Alternativas descartadas
- Guardar `temAvisos`/`executando` como campos: rejeitado por criar segunda fonte de verdade (decisão 1/2 do Mestre).
- Religar chips/avisos aqui: fora de escopo — é dos itens 1/3/5/12.

## Riscos
Baixo. É reorganização conceitual + testes. O risco real seria alguém, no futuro, armazenar um agregado; os testes de ortogonalidade travam isso.
