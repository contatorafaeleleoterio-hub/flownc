# Handoff — FlowNC — 30/06/2026

Status: **Refatoração e Otimização do Painel Concluídas.** Todos os 9 itens (01–09) foram totalmente implementados e testados, com 232 testes automatizados verdes e zero regressões.

Feito:
- **[x] ITEM-07 & ITEM-08 (Fase A — Máquinas & Comandos):** Configuração de 5 máquinas padrão e seletor de dialeto persistido no backend e frontend por máquina ativa. Snippets CRUD associados ao dialeto da máquina ativa.
- **[x] ITEM-02 & ITEM-03 & ITEM-04 (Fase B — Estado & Edição):** Contador de edições pendentes integrado no CTA "Conferir", descarte manual ("Limpar edições") e reset automático de modificações após publicação/cancelamento.
- **[x] ITEM-05 & ITEM-06 & ITEM-09 (Fase C — UI/UX & Modelos):** Marca verde/laranja discreta "Editado" baseada no estado dos chips, popover inteligente de setups e salvamento de modelos isolados por máquina com botão "Salvar modelo" dinâmico (acende quando há conteúdo e se desabilita se vazio), e menu lateral com avatar/nome neutro "Convidado".
- **[x] ITEM-01 (Fase D — Performance):** Delegamento de ouvintes de clique no editor (`#ecode`), cache em memória de leituras no Python baseado em `mtime` e leituras preguiçosas que varrem apenas arquivos em escopo de edições no scan de lote.

Próximo passo:
- Prosseguir com a documentação do lançamento do FlowNC e preparação final para o empacotamento em executável portátil (`FlowNC.exe`) via PyInstaller.

Blockers:
- Nenhum.

Arquivos-chave:
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- `flownc/ui/web_bridge.py`
- `flownc/core/file_handler.py`
- `flownc/core/machine_store.py`
- `flownc/core/models_store.py`
