# ITEM 07 — Configuração inicial do sistema

**Status:** pendente · **Tipo:** dados/backend · **Prioridade:** 7 · **Depende de:** —

## Objetivo
Sistema já inicializa com:
1. **Cinco máquinas padrão:** MAQ-01, MAQ-02, MAQ-03, MAQ-04, MAQ-05.
2. **Banco já preenchido** com todas as opções de snippets previamente mapeadas.

## Onde olhar
- `flownc/core/machine_store.py` — `ensure_machine_store_initialized` hoje cria/migra para `torno-nardini`. Trocar a semente para as 5 máquinas MAQ-01..05 (definir a ativa padrão). **Atenção à migração idempotente** já existente — não quebrar dados de quem já usa.
- `flownc/core/library_store.py` + `data_default/` — semear a biblioteca de snippets mapeados por máquina (ou um default compartilhado herdado por cada MAQ).
- Fonte dos snippets mapeados: `docs/PLANEJAMENTO/EDITOR-2D-BIBLIOTECA-FANUC.md` e correlatos.

## Escopo / tarefas
- [ ] Definir o conjunto-semente das 5 máquinas (nome, slug, comando padrão — ver ITEM 08).
- [ ] Semear `library.json` de cada máquina com os snippets mapeados.
- [ ] Migração idempotente e segura (não duplicar, não apagar dados existentes).
- [ ] Teste cobrindo "app novo → 5 máquinas + biblioteca semeada".

## Atenção
- Relação com a regressão "biblioteca editável" (ver CONTEXTO §17.2) — alinhar.
- Confirmar com o Mestre se as MAQ-01..05 substituem `torno-nardini` ou convivem.
