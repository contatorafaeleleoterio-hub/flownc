# Handoff — FlowNC — 29/06/2026

Status: **Perfis de máquina isolados e CRUD de snippets concluídos com sucesso.**

Feito:
- Módulo `core/machine_store.py` criado: gerencia `index.json`, listagem, criação de máquina e migração idempotente.
- Resolvedores em `app_paths.py` atualizados para obter dinamicamente os caminhos da máquina ativa.
- Bridge Python `ui/web_bridge.py` atualizada com slots `listMachines`, `selectMachine`, `createMachine`, `saveSnippet`, `deleteSnippet`.
- Adicionado suporte a `anchor` para inserção com posição `after`.
- Front-end `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` sincronizado: o seletor de máquina e a paleta/autocomplete de snippets são alimentados em tempo real pela biblioteca do perfil ativo.
- Criados modais nativos `#modal-addmachine`, `#modal-snippet`, `#modal-delete-snippet`.
- Testes: mypy, ruff, `visual_check` e **226/226 testes verdes** no pytest (zero regressões).

Próximo passo:
- Realizar build do executável portátil para testes em chão de fábrica ou integrar novas funcionalidades do PRD.
