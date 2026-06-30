# Seletor de Máquina — Backend (ponteiro)

> Este arquivo existe apenas para satisfazer o caminho literal previsto no checklist da Fase 2
> (`PROTOCOLO-EXECUCAO-LOOP.md`). A proposta de backend foi redigida no **formato OpenSpec correto**
> como uma *mudança* (change), não como um spec solto.

**Artefatos canônicos da proposta:** `openspec/changes/seletor-maquina-backend/`
- `proposal.md` — motivação e escopo (perfil isolado por máquina, CRUD de snippets, chaveamento, migração).
- `design.md` — decisões técnicas.
- `tasks.md` — plano de implementação.
- `specs/` — deltas: `perfis-maquina-isolados`, `lote-configuracoes-salvas`, `tela-codigos-biblioteca`, `topo-global-configuracao`.

Cobertura exigida pelo checklist (toda em `proposal.md`/`design.md`):
1. Estrutura de pastas por máquina em `data/maquinas/`.
2. Sincronização do CRUD de snippets com `library_store.py`.
3. Lógica de chaveamento ao alternar a máquina ativa.
4. Migração de `library.json` e `settings.json` para a estrutura isolada.

Nenhum código Python de backend foi alterado nesta fase (apenas documentação).
