# Tarefas — lote-corrigir-vao-paineis

## 1. Confirmar a causa

- [ ] 1.1 Confirmar que o `minimumSizeHint` do painel Programas (fileira de botões do cabeçalho) é maior que metade da largura — medindo/inspecionando, ou reduzindo temporariamente os botões e vendo a divisão voltar ao normal.

## 2. Deixar o painel esquerdo encolher

- [ ] 2.1 Em `flownc/ui/components/program_list_v4.py`, fazer a fileira de ações do cabeçalho (`phead`) poder encolher — sem forçar uma largura mínima acima da metade (ex.: permitir quebra/encolhimento dos botões, rótulos mais curtos, ou container que não propague o mínimo).
- [ ] 2.2 Garantir que o painel Programas pode reduzir sua largura mínima abaixo de ~50% da tela mínima suportada (~1180px).

## 3. Igualar a divisão

- [ ] 3.1 Em `flownc/ui/screens/lote_screen.py`, ajustar a divisão dos dois painéis para o mesmo alvo do mockup (~50/50), mantendo `Expanding` nos dois.
- [ ] 3.2 Alinhar o número entre mockup e app (se virar 50/50 exato, ajustar o mockup `flex` na revisão — mockup-primeiro).

## 4. Verificação

- [ ] 4.1 Rodar `pytest` (venv `flownc/.venv`), `ruff` e `mypy` sem regressões.
- [ ] 4.2 Abrir o app e comparar com o mockup: os dois painéis ~50/50, sem vão central; testar redimensionando a janela (inclusive perto do mínimo ~1180px).
- [ ] 4.3 Gate do Mestre: revisão visual ("é esse").
