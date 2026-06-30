# Handoff — FlowNC — 30/06/2026

Status: **Projeto organizado para os 9 itens + planos anteriores arquivados.** Refactor do painel: TODOS os 9 itens (01–09) refinados pelo protocolo. Nenhum código do app alterado.

Feito (organização — 30/06 tarde):
- Arquivado em `_arquivo/2026-06-30/` (git mv, com `MANIFESTO.md`): plano anterior do Seletor de Máquina (`PLANO-REFAT-VISUAL.md`, 3 relatórios/protocolo de loop, change OpenSpec `seletor-maquina-backend`, `loop-state.json`); Editor 2D (7 arquivos de `docs/PLANEJAMENTO/`); `PLANO-EXECUCAO-HTML-COMO-UI-REAL.md` (estratégia concluída) + change vazia removida; pasta `pesquisa-mercado/`.
- "HTML como UI real" documentado como **arquitetura adotada** (Gates 0–6 feitos, falta Gate 7) em `07-ARQUITETURA.md`.
- Corrigidos índices/links: `AGENTS.md`, `07-ARQUITETURA.md`, ITEM-07/08 (caminho da biblioteca Fanuc → `_arquivo/`).
- Resultado: `docs/PLANEJAMENTO/` contém só o plano vivo dos 9 itens; OpenSpec sem changes ativas.

Feito (sessão anterior — planejamento):
- **ITENS 04–09 revisados pelo protocolo e reescritos completos** (`docs/PLANEJAMENTO/REFATORACAO-2026-06-29/`):
  - **04 (Limpar edições):** só casca de UI sobre `_reset_edits()` do ITEM-03; botão `.ghost` no footer `resumo-bar`, disabled espelhando `#btn-exec`. Sem backend novo.
  - **05 (Editado):** vira marca discreta ✓ derivada de `f.chips` no `nm-line` (NÃO coluna de grid — custosa/redundante); some sozinha no reset. Coluna física = passo condicional.
  - **06 (Modelos salvos):** acesso rápido pertence ao compositor (troca `<select>` por marcador+popover), não às setas; "acende" reusa o botão "Salvar modelo" + validação por aba. Exposto: **modelos não persistem hoje** (só a biblioteca de códigos) → persistência por máquina = passo backend condicional.
  - **07 (Config inicial):** biblioteca já semeada (89 entradas) + herança por máquina já funciona; trabalho = só o seed de install nova (`machine_store.py` 224-230) → MAQ-01..05 herdando a semente + fallbacks "torno-nardini"→"maq-01" + `command:"fanuc"`. Installs existentes intactos pelo guard de idempotência.
  - **08 (Seletor de comando):** faseado. Fase 1 = seletor real persistindo `command` no perfil (slot `setMachineCommand` espelhando `selectMachine`), Fanuc ligado, demais "Em breve". Fase 2 (gated) = motor de regras por dialeto + unificar `CODE_LIB` (constante JS) com a biblioteca por máquina.
  - **09 (Menu usuário):** trocar só `sbnav__foot` (1098-1104) por estado neutro "Convidado" + silhueta; **preservar copyright** `© Rafael Eleotério` (1105/1529) — titular ≠ usuário logado.
- **Índice `00-INDICE-E-ANALISE.md`:** linhas dos itens 4–9 → "pendente (plano revisado)".

- **Índice reorganizado em ORDEM DE EXECUÇÃO** (seção B do `00-INDICE-E-ANALISE.md`): tabela agora lista a sequência 1→9 por dependência/risco, em 4 fases. IDs dos arquivos (`ITEM-0N`) ficam estáveis. Seção D ajustada para mandar começar pela Ordem 1.

Onde parou: planejamento concluído — os 9 itens com plano completo, auditoria 4-lentes embutida e critério mensurável. Índice em ordem de execução. Nenhuma execução de código iniciada.

Próximo passo: **iniciar execução pela Ordem 1 = `ITEM-07` (config inicial)**. Sequência: A) 07→08 · B) 02→03→04 · C) 05→06→09 · D) 01. Dependências duras: 08⟵07, 04⟵03, 06(persist)⟵07, 05⟵03/04.

Blockers: nenhum.

Arquivos-chave: `docs/operacional/PROTOCOLO-DE-REVISAO-DE-PLANO.md`, `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/ITEM-0{1..9}-*.md`, `00-INDICE-E-ANALISE.md`.

Retomar com: "continuar" (executa a Ordem 1 = ITEM-07).
