## Context

`painel-final.v4.html` foi aprovado em 2026-06-11 como contrato visual único. Desde então,
as changes `lote-compositor-edicoes-inline`, `remover-backup` e `abrir-programas-filtro-todos`
foram propostas/implementadas no app, mas o mockup não foi atualizado — ele ainda contém
backup em todas as telas, compositor antigo, lista de programas em popup e "configuração =
lote inteiro". O objetivo é fazer o mockup voltar a ser o espelho fiel do produto e fixar o
processo "mockup primeiro".

## Goals / Non-Goals

**Goals:**
- Mockup integralmente alinhado às 3 changes de origem (compositor inline, sem backup, filtro).
- Mockup funcional como protótipo (o JS de demo continua coerente após remover backup).
- Processo "mockup primeiro" registrado nos docs de contexto.

**Non-Goals:**
- Não alterar `flownc/` (o app já foi implementado pelas changes de origem).
- Não criar design novo: apenas portar decisões já tomadas; nada de versões antigas.
- Não rever requisitos de negócio das changes de origem (já aprovados lá).

## Decisions

- **Fonte de verdade por área:** cada bloco de markup/JS do mockup é editado para casar com
  o `proposal.md` da change de origem correspondente (citada na tarefa), evitando reinterpretação.
- **Remoção de backup é total no mockup:** remover elemento, CSS órfão e referências no JS
  (objeto `HIST`, `backupFolders`, `changeBackup`, `reflectBackup`, `backup-line`, modal
  Restaurar). A garantia exibida vira só "gravação atômica + conferência dupla SHA-256".
- **Configuração = uma troca:** ao carregar uma config, preencher os campos do compositor em
  vez de montar o lote; ajustar textos do modal "Salvar configuração" (sem pasta de backup).
- **Acordeão inline:** a lista de programas de uma edição expande dentro do cartão; remover o
  caminho de popup flutuante no JS de render do lote.
- **Filtro "Todos os arquivos":** como o diálogo nativo não aparece no mockup, refletir só no
  texto/legenda de "+ Adicionar programa(s)…" quando houver menção a filtro.
- **Processo:** acrescentar nota curta em `CLAUDE.md` e `docs/CONTEXTO-IA.md` ("mockup primeiro").

## Risks / Trade-offs

- **Risco:** remover backup do JS pode quebrar o protótipo (variáveis órfãs). Mitigação:
  abrir no navegador após a edição e conferir console limpo + telas funcionando.
- **Trade-off:** o mockup perde a narrativa "toda gravação tem volta"; em troca fica fiel ao
  produto real (sem falsa promessa de versionamento dentro do app).
- **Risco:** divergências sutis entre mockup e app passarem batido. Mitigação: revisão visual
  do Mestre ao final (gate), com o mockup aberto lado a lado com o app.
