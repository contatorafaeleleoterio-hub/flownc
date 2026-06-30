## 1. Machine Context and Migration

- [ ] 1.1 Criar `flownc/core/machine_store.py` com indice de maquinas, slug seguro para Windows, maquina ativa e resolvedores de caminho.
- [ ] 1.2 Implementar criacao/listagem/selecao de maquinas com escrita atomica do indice.
- [ ] 1.3 Implementar migracao idempotente de `data/library.json`, `data/settings.json` e `data/presets/*.json` para `data/maquinas/<machine_id>/`.
- [ ] 1.4 Cobrir nomes duplicados, nomes invalidos, arquivos legados ausentes e JSON legado invalido.

## 2. Stores Scoped by Active Machine

- [ ] 2.1 Alterar o carregamento da biblioteca operacional para usar `library_path` da maquina ativa.
- [ ] 2.2 Alterar presets/modelos salvos para usar `presets_dir` da maquina ativa.
- [ ] 2.3 Definir e implementar o caminho de preferencias por maquina (`settings.json`) sem misturar preferencias globais.
- [ ] 2.4 Manter compatibilidade de leitura com dados legados copiados pela migracao.

## 3. Web Bridge Integration

- [ ] 3.1 Inicializar o contexto de maquina no `FlowNCBridge` e incluir `machines` e `activeMachineId` no estado inicial.
- [ ] 3.2 Adicionar slots para listar, criar e selecionar maquinas.
- [ ] 3.3 Ao selecionar maquina, recarregar biblioteca, modelos e preferencias e emitir atualizacao de estado.
- [ ] 3.4 Recusar troca de maquina quando houver lote/programas/edicoes pendentes, com erro operacional claro.

## 4. Snippet and Library CRUD

- [ ] 4.1 Conectar o modo de gerenciamento da paleta aos slots reais da bridge.
- [ ] 4.2 Implementar adicionar/editar/excluir snippets usando `library_store.py` da maquina ativa.
- [ ] 4.3 Garantir que dropdowns e paleta sejam re-renderizados apos qualquer mudanca na biblioteca.
- [ ] 4.4 Se necessario, introduzir `id` persistido por item com migracao compativel para bibliotecas antigas.

## 5. Contract JS Wiring

- [ ] 5.1 Substituir stubs visuais do seletor de maquina por chamadas reais da bridge.
- [ ] 5.2 Substituir stubs de gerenciamento de snippets por modal/fluxo real sem dialogos nativos do Chromium.
- [ ] 5.3 Preservar o contrato visual existente; qualquer ajuste visual novo deve nascer no DS antes do contrato.

## 6. Verification

- [ ] 6.1 Adicionar testes unitarios para `machine_store.py` e migracao.
- [ ] 6.2 Adicionar testes de isolamento de biblioteca e presets por maquina.
- [ ] 6.3 Adicionar testes da bridge para estado inicial, troca de maquina e bloqueio com lote pendente.
- [ ] 6.4 Rodar `pytest`, `ruff`, `mypy` e `python tools/visual_check.py check`.
