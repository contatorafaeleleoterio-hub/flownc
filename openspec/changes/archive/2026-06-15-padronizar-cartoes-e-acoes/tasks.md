## 1. Setup e Ícones

- [x] 1.1 Adicionar o ícone vetorial `trash` desenhado via QPainter no arquivo `flownc/ui/icons.py`.
- [x] 1.2 Declarar o componente `ActionButton` em `flownc/ui/components/__init__.py`.

## 2. Componente ActionButton e QSS

- [x] 2.1 Criar o novo arquivo `flownc/ui/components/action_button.py` definindo a classe `ActionButton(QPushButton)` com ícone vetorial e texto.
- [x] 2.2 Adicionar estilização para `#ActBtn` no arquivo QSS `flownc/ui/style.qss`, definindo bordas, sombras, espaçamentos e suporte para a classe de perigo/alerta (`act-btn--del` ou propriedade/Dynamic Property `danger`).

## 3. Redesenho do _EdicaoCard

- [x] 3.1 Modificar o layout do `_EdicaoCard` em `flownc/ui/screens/lote_screen.py` para tornar a substituição simples (`swap`) puramente textual e de leitura (remover LibDropdowns).
- [x] 3.2 Atualizar as ações do `_EdicaoCard` para utilizar o novo `ActionButton` (Editar, Duplicar, Excluir) em um grupo horizontal.
- [x] 3.3 Garantir que clicar no botão "Editar" de qualquer cartão emita o sinal `editar` propagando o índice correto da edição.

## 4. Banner e Integração na LoteScreen

- [x] 4.1 Criar o banner de edição em curso no topo do compositor na classe `LoteScreen` em `flownc/ui/screens/lote_screen.py` com mensagem "Editando edição [N]" e botão "Cancelar".
- [x] 4.2 Alterar dinamicamente o texto do botão do compositor de "+ Adicionar ao lote" para "Atualizar" quando uma edição estiver ativa.
- [x] 4.3 Aplicar a propriedade visual `is-editing` no `_EdicaoCard` ativo e forçar atualização de estilo.
- [x] 4.4 Implementar a ação de atualizar a edição ao clicar em "Atualizar" no compositor e limpar o estado ao cancelar ou concluir a edição.

## 5. Lista de Arquivos (ProgramListV4)

- [x] 5.1 Atualizar a tabela/lista `ProgramListV4` em `flownc/ui/components/program_list_v4.py` para exibir colunas no estilo do Windows Explorer (Nome, Tamanho, Data de Modificação).
- [x] 5.2 Alterar a ação do arquivo de "Abrir" para "Editar".
- [x] 5.3 Remover o botão de lixeira (excluir) da lista de arquivos de `ProgramListV4`.

## 6. Biblioteca de Códigos (codigos_screen.py)

- [x] 6.1 Atualizar a listagem de códigos em `flownc/ui/screens/codigos_screen.py` para usar o `ActionButton` unificado com lixeira vermelha na ação de excluir.

## 7. Histórico de Publicações

- [x] 7.1 Garantir a contagem e exibição do histórico de renomeações no resumo das publicações em `flownc/ui/screens/historico_screen.py`.

## 8. Verificação e Testes

- [x] 8.1 Executar a suíte de testes com `pytest` no ambiente virtual para validar zero regressões.
- [x] 8.2 Rodar analisadores estáticos `ruff` e `mypy` no ambiente virtual.
