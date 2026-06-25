## Context

Atualmente, `codigos_screen.py` exibe todos os itens da biblioteca de forma plana em uma tabela unificada. O Compositor em `lote_screen.py` usa inputs simples onde o usuário digita os códigos manualmente.

Esta proposta adiciona autocomplete aos combos de códigos nas abas de configuração, permite a gravação de novos códigos a partir do compositor e divide a visualização da biblioteca na tela Códigos em duas seções distintas (Códigos simples e Blocos).

## Goals / Non-Goals

**Goals:**
- Dividir a exibição da biblioteca da tela Códigos em duas tabelas/seções independentes baseadas no campo `tem_bloco` de cada item.
- Adicionar o botão "Editar" (`ActionButton("edit")`) ao lado de cada registro na tabela de códigos, reaproveitando o diálogo `_AddCodeDialog`.
- Implementar autocomplete (`QCompleter`) no widget `CodeCombo` do compositor.
- Permitir salvar um código digitado que não esteja cadastrado na biblioteca através de validação de formato.

**Non-Goals:**
- Migrar o formato de armazenamento dos dados em disco (`library.json`).
- Alterar o comportamento dos validadores do núcleo de análise do G-code.

## Decisions

### 1. Separação de Seções na Tela Códigos
Em `codigos_screen.py`, dividiremos os itens em duas categorias usando `item.tem_bloco`. Renderizaremos duas tabelas distintas. Se não houver itens em uma das tabelas, exibiremos um estado vazio correspondente.

### 2. Botão Editar por Linha
Adicionaremos `ActionButton("edit")` a cada linha da tabela. Ele disparará o diálogo `_AddCodeDialog` inicializado com os dados atuais do item (código, descrição, se é bloco). Ao confirmar, ele chamará o método de atualização do banco de dados/store correspondente em vez do cadastro de novos itens.

### 3. Combos Editáveis com `QCompleter`
O widget `CodeCombo` será configurado para ser editável (`setEditable(True)`). Criaremos um `QCompleter` e o alimentaremos com a lista de códigos simples ou blocos (conforme a restrição do campo, ex: `ins-block` só exibe blocos, `sub-from`/`to` e `rem-code` exibem códigos simples).

### 4. Salvar Novo Código e Validação
Ao digitar um código novo que não está no autocomplete, o compositor exibirá um pequeno link ou botão "Cadastrar na biblioteca". Ao ser acionado, o sistema validará o formato usando uma regex (ex: `^[a-zA-Z][0-9]{1,4}$` para códigos simples) e gravará o registro via `library_store.save_library`.

## Risks / Trade-offs

- **[Risk]** Autocomplete interferir na digitação direta. → **Mitigação**: O `QCompleter` será configurado com `QCompleter.CompletionMode.PopupCompletion` para exibir as sugestões de forma discreta sem forçar o preenchimento automático indesejado.
