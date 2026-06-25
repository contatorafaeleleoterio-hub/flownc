## 1. Armazenamento e Migração no Core

- [x] 1.1 Modificar `_edicao_to_dict` e `_edicao_from_dict` em `config_store.py` para suportar a serialização/deserialização do campo `novo_nome` e aceitar o tipo `rename`
- [x] 1.2 Atualizar `save_config` para aceitar a gravação de qualquer tipo de edição (`swap`, `ins`, `rename`) sem restringir ao tipo `swap`
- [x] 1.3 Atualizar `load_config` para ser resiliente a formatos antigos, aceitando tanto listas JSON diretas na raiz quanto objetos com `schema_version` contendo apenas `swap`, retornando a primeira edição válida encontrada

## 2. Integração com o Compositor e LoteScreen

- [x] 2.1 Refatorar `CompositorV4.troca_atual()` para retornar a `Edicao` correspondente à aba ativa no compositor (sem programas/programas vazios)
- [x] 2.2 Atualizar `LoteScreen._on_salvar_config` para validar os campos com base na aba ativa e salvar o modelo correspondente de forma correta

## 3. Qualidade e Testes

- [x] 3.1 Adicionar testes unitários em `test_ui_smoke.py` para cobrir o salvamento e carregamento dos 3 tipos de configuração e a migração leve
- [x] 3.2 Rodar a suíte de testes (`pytest`) no venv e garantir 100% de sucesso
- [x] 3.3 Rodar `ruff check .` e `mypy` em `flownc` para certificar a conformidade do estilo do código e de tipos
