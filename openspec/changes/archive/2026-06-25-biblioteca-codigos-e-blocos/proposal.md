## Why

A biblioteca de códigos CNC precisa ser mais flexível e integrada ao fluxo de trabalho operacional. Atualmente, os códigos e blocos estão misturados em uma única listagem e as linhas contam apenas com o botão de excluir. Além disso, ao configurar substituições ou inserções de blocos na aba do Lote, o usuário precisa digitar manualmente os códigos sem autocomplete, o que aumenta a taxa de erros, ou ir à tela de códigos apenas para cadastrar uma entrada nova. Esta mudança divide a biblioteca de forma lógica, adiciona a edição direta, equipa os campos do Compositor com autocompletar e validação e permite o salvamento rápido de novos códigos.

## What Changes

- **Divisão da Biblioteca**: Divisão visual em duas tabelas ou seções ("Códigos simples" e "Blocos de código") baseadas no booleano `tem_bloco` em `codigos_screen.py`.
- **Botão Editar**: Adição de `ActionButton("edit")` a cada linha da tabela de códigos, que abre o diálogo de edição `_AddCodeDialog` já preenchido.
- **Combos Editáveis e Autocomplete**: O widget de entrada de códigos do compositor (`CodeCombo`) passa a ser editável e utiliza `QCompleter` abastecido pelos itens da biblioteca cadastrados.
- **Salvar Novo Código via Compositor**: Ao digitar um código não cadastrado no compositor, exibe a opção de salvá-lo na biblioteca (validando o formato contra lixo ou caracteres inválidos e persistindo via `library_store`).

## Capabilities

### New Capabilities
<!-- Nenhuma nova especificação autônoma -->

### Modified Capabilities
- `tela-codigos-biblioteca`: A especificação de layout e interações da biblioteca de códigos é estendida para suportar duas seções e botões de edição por linha.
- `compositor-v4-abas`: A especificação do compositor do Lote passa a exigir autocomplete nos combos de código e fluxo de gravação rápida validada na biblioteca.

## Impact

- **Código**: `flownc/ui/screens/codigos_screen.py`, `flownc/ui/components/code_combo.py` e `flownc/ui/components/compositor_v4.py`.
- **Testes**: A suíte de testes de UI e biblioteca de códigos deve ser mantida verde.
