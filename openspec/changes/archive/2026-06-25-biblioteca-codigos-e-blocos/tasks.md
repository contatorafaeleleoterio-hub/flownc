## 1. Separação da Biblioteca e Edição de Códigos

- [x] 1.1 Modificar `codigos_screen.py` para dividir a listagem em duas tabelas separadas: "Códigos simples" e "Blocos de código", baseando-se no booleano `tem_bloco` de cada item
- [x] 1.2 Inserir `ActionButton("edit")` em cada linha de ambas as tabelas
- [x] 1.3 Configurar o clique de Editar para carregar o diálogo `_AddCodeDialog` pré-preenchido e efetuar a atualização do registro no banco ao confirmar

## 2. Autocomplete e Cadastro no Compositor

- [x] 2.1 Configurar o widget de combo de código (`CodeCombo` / `QComboBox`) no compositor para aceitar digitação livre e conectar a um `QCompleter` abastecido pelos códigos ou blocos correspondentes
- [x] 2.2 Implementar a lógica de validação de formato de código usando expressão regular para barrar cadastros inválidos ou lixo na biblioteca
- [x] 2.3 Adicionar a opção "Salvar na biblioteca" na interface quando o usuário digitar um código válido e inexistente, persistindo os dados em `library.json`

## 3. Qualidade e Testes

- [x] 3.1 Rodar a suíte de testes (`pytest`) no venv a partir de `flownc` e garantir 100% de sucesso
- [x] 3.2 Rodar `ruff check .` em `flownc` para certificar a conformidade do estilo do código
- [x] 3.3 Rodar `mypy` em `flownc` para validar a ausência de inconsistências de tipo no core
