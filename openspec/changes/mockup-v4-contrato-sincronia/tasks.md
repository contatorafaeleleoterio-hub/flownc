# Tarefas — mockup-v4-contrato-sincronia

Todas as edições em `mockups/painel-final.v4.html`, salvo onde indicado.

## 1. Compositor — aba "Trocar código" compacta (de `lote-compositor-edicoes-inline`)

- [x] 1.1 Aba "Trocar código" já é compacta no mockup (uma `comp-row`); compositor exige programas marcados para habilitar (espelha o app).
- [x] 1.2 Aba "➕ Inserir bloco" coerente; botão `ilOk` também exige programas marcados.

## 2. Cartão de edição — lista de programas inline (acordeão) + programas por edição

- [x] 2.1 Cada edição captura os programas marcados como escopo; cartão tem botão "N programas ▾" que **expande dentro do cartão** (`rc-prog-expand`), recolher volta ao tamanho.
- [x] 2.2 Por item: ✕ risca/restaura com "desfazer" (`toggleStruck`); remoções efetivadas ao recolher (`toggleCardProg`); contagem do botão reflete o total; aviso "sem programas".
- [x] 2.3 Sem popup flutuante (modelo novo nasceu inline); dropdowns inline origem→destino editáveis no cartão de troca (`cardsrc`/`carddst`). + botão "Aplicar aos marcados".

## 3. Balanceamento dos painéis (tela Lote)

- [x] 3.1 Painel direito flex 13 / esquerdo flex 12 (espelha o app); min-widths ajustados.

## 4. Configurações salvas = uma troca

- [x] 4.1 Config movida do topo para o painel ("Abrir/Salvar configuração"); abrir **preenche os campos do compositor** (não monta lote), aba "Trocar código" ativa.
- [x] 4.2 Menu "Abrir configuração" legível (fundo claro `cfgmenu` reaproveitado).
- [x] 4.3 Modal "Salvar configuração": salva a **troca montada** com um nome; menção a "Pasta de backup" removida (no grupo 5).

## 5. Remover backup do mockup — BREAKING (de `remover-backup`)

- [x] 5.1 Topo: remover o chip "📁 backup: … · mudar" (`chip-backup`) e seu CSS.
- [x] 5.2 Conferência: remover a `backup-line` ("🛡 Ao publicar: originais vão para … · Mudar pasta") e o CSS `.backup-line` (virou `.grava-line` com gravação atômica + SHA-256).
- [x] 5.3 Histórico: remover o caminho de backup das linhas e o botão/modal "↩ Restaurar originais" (`ovRestore`).
- [x] 5.4 Modal "Salvar configuração": remover o campo "Pasta de backup" (`cfgBackup`) e o botão "Mudar".
- [x] 5.5 Textos de intenção: ajustadas as notes (princípio 5 do cabeçalho, nota do Histórico, switch modal); a garantia exibida passa a ser só **gravação atômica + conferência dupla SHA-256**.
- [x] 5.6 JS: removidos `backupFolders`, `bki`, `backupFolder`, `changeBackup`, `reflectBackup`, o campo `backup` em `HIST`, `openRestore`/`restoreConfirm`/`restoreIdx`, e referências no publicar/conferir/histórico (sem variáveis órfãs; grep limpo).

## 6. Filtro "Todos os arquivos" (de `abrir-programas-filtro-todos`)

- [x] 6.1 N/A no mockup — o diálogo nativo de arquivos não existe no protótipo (`addProgs()` injeta exemplos); nada de filtro visível para refletir. Comportamento só vale no app (QFileDialog).

## 7. Processo "mockup primeiro" nos docs

- [x] 7.1 Em `CLAUDE.md` (raiz), registrado que o mockup v4 é o contrato e que toda alteração nasce primeiro no mockup.
- [x] 7.2 Em `docs/CONTEXTO-IA.md`, adicionada a nota de processo + corrigida a intro (backup → gravação atômica/SHA-256).
- [x] 7.3 Expurgo profundo do backup no corpo do `CONTEXTO-IA.md` (seções 2–13: topo, princípios, telas Lote/Conferência/Publicação/Histórico, regras e glossário). Também atualizado para "Editar Lote", proporção ~40/60, config=troca e programas por edição.

## 8. Verificação

- [ ] 8.1 Abrir `painel-final.v4.html` no navegador; console sem erros; tela Lote, Conferência e Histórico funcionando sem backup.
- [ ] 8.2 Conferir lado a lado mockup × app (tela Lote) — compositor compacto, acordeão inline, painel direito largo, configs por troca batendo.
- [ ] 8.3 Gate do Mestre: revisão visual final ("é esse").
