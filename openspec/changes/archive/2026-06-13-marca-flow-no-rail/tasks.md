## 1. Ícone da marca

- [x] 1.1 Adicionar `kind="flowmark"` em `flownc/ui/icons.py`: três linhas horizontais arredondadas, larguras decrescentes (~100%/70%/45%), alinhadas à direita, espaçamento uniforme
- [x] 1.2 Conferir renderização em tamanhos pequenos (18–24px)

## 2. Aplicar no rail

- [x] 2.1 Em `flownc/ui/components/rail.py`, trocar `icon_pixmap("dot", 18, …)` por `icon_pixmap("flowmark", …)` na cor azul da identidade
- [x] 2.2 Ajustar tamanho/centralização no topo do rail

## 3. Verificação

- [x] 3.1 Smoke `test_ui_smoke.py`: rail instancia com a marca sem erro
- [x] 3.2 pytest + mypy + ruff (venv `flownc/.venv`) — zero regressões
- [x] 3.3 Conferência visual: marca aparece no topo do rail, legível no fundo escuro
