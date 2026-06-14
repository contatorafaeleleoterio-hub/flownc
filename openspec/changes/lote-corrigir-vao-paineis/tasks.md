# Tarefas — lote-corrigir-vao-paineis

> Atualização: o alvo passou de ~50/50 para **~40/60** (Programas/Editar Lote) — o painel
> direito é a área principal e ganha mais espaço. Mockup já está em `flex:2/3`.

## 1. Confirmar a causa

- [x] 1.1 Causa confirmada: a fileira de 4 botões do cabeçalho de Programas (numa só linha) forçava largura mínima > metade, e o `stretch` só distribui o extra — por isso o painel esquerdo dominava.

## 2. Deixar o painel esquerdo encolher

- [x] 2.1 Em `program_list_v4.py`, cabeçalho dividido em 2 linhas (título+chip / ações) e rótulos compactos ("Desmarcar", "+ Adicionar") — a fileira não força mais largura acima da metade.
- [x] 2.2 Painel Programas agora encolhe abaixo de ~40% sem cortar botões.

## 3. Igualar a divisão

- [x] 3.1 Em `lote_screen.py`, divisão dos painéis → stretch **2/3** (Programas/Editar Lote), `Expanding` nos dois; título do painel direito → "Editar Lote".
- [x] 3.2 Mockup e app alinhados no mesmo alvo (2/3) e rótulos compactos iguais.

## 4. Verificação

- [x] 4.1 `pytest` (186 verdes) e `ruff` ok; `mypy` sem novas regressões (6 erros pré-existentes em código não tocado).
- [ ] 4.2 Abrir o app e comparar com o mockup: ~40/60, sem vão; testar redimensionando perto do mínimo (~1180px).
- [ ] 4.3 Gate do Mestre: revisão visual ("é esse").
