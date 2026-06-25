## 1. Remoção do Botão Global

- [x] 1.1 Remover a instanciação e o posicionamento de `self._btn_aplicar` no layout da toolbar em `lote_screen.py`
- [x] 1.2 Remover o método `_on_aplicar_marcados` em `lote_screen.py`
- [x] 1.3 Remover o método `_refresh_aplicar` de `lote_screen.py` e remover sua invocação dentro do fluxo de renderização (`_render_lote` / `_refresh_cta`)

## 2. Ações Inline no Card Órfão

- [x] 2.1 Declarar o sinal `atribuir_marcados = Signal()` na classe `_EdicaoCard` de `lote_screen.py`
- [x] 2.2 Substituir o aviso simples do card por um layout contendo a mensagem e dois botões inline ("Atribuir marcados" e "Remover edição")
- [x] 2.3 Conectar os cliques dos botões inline: conectar "Remover edição" ao sinal `excluir.emit` e "Atribuir marcados" ao sinal `atribuir_marcados.emit`
- [x] 2.4 Em `lote_screen.py`, conectar o sinal `atribuir_marcados` do card ao novo método `self._on_atribuir_marcados(i)` durante a instanciação
- [x] 2.5 Implementar o método `_on_atribuir_marcados(self, idx: int)` em `lote_screen.py` para atribuir os programas selecionados à edição órfã

## 3. Validação e Qualidade

- [x] 3.1 Rodar a suíte de testes (`pytest`) a partir do diretório `flownc` e garantir 100% de aprovação
- [x] 3.2 Rodar `ruff check .` em `flownc` e garantir que o código continue em conformidade
- [x] 3.3 Rodar `mypy` em `flownc` e certificar-se de que a tipagem no core continua válida
