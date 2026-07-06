# Backlog de correções — Auditoria 2026-07-06

> **SUPERADO em 06/07/2026** — após a entrevista de refinamento, o backlog vigente é **`02-BACKLOG-REFINADO.md`** (decisões D1–D5 fechadas + novos requisitos de estado inicial e guia). Este arquivo fica só como histórico.

Derivado de `00-RELATORIO-AUDITORIA.md` + PEND-01..08. Uma tarefa por sessão, gate "pode seguir" entre tarefas. Nenhuma tarefa foi executada.

**Decisões do Mestre necessárias antes de certas tarefas (não são tarefas de agente):**
- **D1** (para T04): coluna Tipo — completar na UI ou remover do backend?
- **D2** (para T05): descrever qual alteração o botão do menu retrátil deveria ter recebido.
- **D3** (para T07): apontar a referência exata (print/commit) do layout anterior da lista.
- **D4** (para T01): a barra de ações (Copiar/Renomear/Duplicar/Apagar) permanece, ou sai inteira junto com o Acesso rápido?
- **D5** (para T12): aceitar testes embutidos como estão, ou extrair para arquivos dedicados?

---

## T01 — Remover o "Acesso rápido" do contrato visual

**Objetivo:** remover botão `#explorer-quick-btn`, menu `#explorer-quick-menu`, o JS (`toggleQuickAccessMenu` e chamadas relacionadas, incl. o fallback da linha ~2793) e o CSS (`explorer-actions-bar__quick`, `explorer-quick-menu`) do contrato.
**Contexto:** o Acesso rápido foi implementado na etapa C3 do plano UX Explorer mas o Mestre determinou a remoção (PEND-03). O contrato `01` é a UI real do app (carregada via QWebEngine).
**Arquivos:** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (linhas ~1671-1681, ~2780-2795, CSS da barra).
**Requisitos:** remover todo vestígio de quick access no HTML/JS/CSS; conforme D4, manter (ou remover) o restante da barra de ações; a lista e as demais ações continuam funcionando.
**Critérios de conclusão:** `grep -i "quick\|acesso rápido"` sem ocorrências no contrato (exceto se D4 mantiver a barra sem o botão); app abre e a tela Lote renderiza sem erro de JS.
**Restrições:** não tocar em `web_bridge.py` (é a T02), no restante do render da lista, nem em outras telas.
**Dependências:** decisão D4. Nenhuma tarefa.
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — remoção localizada de componente num único arquivo, sem lógica nova.
**Estimativa de contexto:** Pequeno.

## T02 — Remover `getQuickAccessFolders` da bridge e dos testes

**Objetivo:** remover o slot `getQuickAccessFolders()` de `flownc/ui/web_bridge.py` e os testes de quick access em `flownc/tests/test_web_bridge.py`.
**Contexto:** backend do Acesso rápido removido na T01 (PEND-03).
**Arquivos:** `flownc/ui/web_bridge.py` · `flownc/tests/test_web_bridge.py`.
**Requisitos:** nenhuma referência restante a quick access no Python; suíte pytest verde no venv `flownc/.venv`; ruff/mypy limpos.
**Critérios de conclusão:** `grep -ri "quick_access\|QuickAccess" flownc/` vazio; `pytest flownc/tests/` 100% verde.
**Restrições:** não alterar outros slots da bridge (duplicar/apagar/monitor de pasta) nem o core.
**Dependências:** T01 (o contrato não pode mais chamar o slot).
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — exclusão de método e testes correspondentes, verificável por pytest.
**Estimativa de contexto:** Pequeno.

## T03 — Atualizar DS e plano-base pós-remoção do Acesso rápido

**Objetivo:** atualizar o card da barra de ações no DS (`03-DESIGN-SYSTEM.html` ~linhas 2043-2092 e `04-DESIGN-SYSTEM.md`) removendo o Acesso rápido, e anotar no `PLANO-UNIFICADO-UX-EXPLORER.md` (Bloco C3) a revisão de 06/07.
**Contexto:** DS e contrato são espelhos; sem essa atualização o componente removido seria reimplementado como "dívida de sincronia" (PEND-03).
**Arquivos:** `docs/_canonico/03-DESIGN-SYSTEM.html` · `docs/_canonico/04-DESIGN-SYSTEM.md` · `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`.
**Requisitos:** DS coerente com o contrato pós-T01; nota de revisão datada no plano-base.
**Critérios de conclusão:** nenhum exemplo/estado de "Acesso rápido" no DS; plano-base registra a decisão.
**Restrições:** não alterar outros componentes do DS nem o contrato `01`.
**Dependências:** T01.
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — edição documental espelhando mudança já feita.
**Estimativa de contexto:** Pequeno.

## T04 — Resolver a inconsistência da coluna Tipo

**Objetivo:** executar a decisão D1: **(a)** renderizar a coluna Tipo no contrato conforme DS, ou **(b)** remover o campo `"type"` de `_program_from_path` (`web_bridge.py:147`) e o teste `test_file_type_formatting.py`.
**Contexto:** etapa B1 ficou pela metade — o backend calcula o tipo mas a coluna nunca aparece na UI (PEND-05). Código morto ou feature incompleta, conforme a decisão.
**Arquivos:** (a) `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` + DS `03/04`; (b) `flownc/ui/web_bridge.py` + `flownc/tests/test_file_type_formatting.py`.
**Requisitos:** backend e UI coerentes entre si; pytest verde.
**Critérios de conclusão:** (a) coluna visível com tipo por extensão; (b) `grep '"type"' web_bridge.py` sem o campo de programa e teste removido.
**Restrições:** não mexer na grade além da coluna decidida; não antecipar a reversão de layout da T07.
**Dependências:** decisão D1. Se D1=(a), executar após T07 (o layout final define a grade).
**Complexidade:** Baixa (b) / Média (a).
**Modelo mínimo:** Modelo pequeno para (b); Modelo intermediário para (a) — altera grade CSS + render + DS em conjunto.
**Estimativa de contexto:** Pequeno (b) / Médio (a).

## T05 — Corrigir o botão do menu retrátil conforme especificação do Mestre

**Objetivo:** aplicar ao `#sbnav-toggle` a alteração descrita na decisão D2 (hoje não registrada em nenhum plano vigente).
**Contexto:** o botão existe com recolher/expandir, persistência e auto-recolhimento no importador, mas o Mestre reporta que a alteração solicitada não foi aplicada (PEND-04). Primeiro registrar a especificação no PEND-04, depois implementar via DS → contrato.
**Arquivos:** `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/PEND-04-botao-menu-retratil.md` · `docs/_canonico/03-DESIGN-SYSTEM.html` (gaveta retrátil ~682/1848/2914) · `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (~286-295, 1513, 2148+).
**Requisitos:** comportamento/visual idêntico à especificação D2; DS e contrato sincronizados.
**Critérios de conclusão:** validação visual do Mestre no app real.
**Restrições:** não alterar a lógica de persistência nem o auto-recolhimento do importador, salvo se D2 exigir.
**Dependências:** decisão D2 (bloqueada até o Mestre especificar). Nenhuma tarefa.
**Complexidade:** Média (indefinida até D2).
**Modelo mínimo:** Modelo intermediário — mexe em componente com estado persistido e espelhamento DS↔contrato.
**Estimativa de contexto:** Médio.

## T06 — Travar densidade: 10 programas visíveis em 1366×768

**Objetivo:** fixar altura de linha (`.exprow`) e altura mínima da `.explorer-wrap` no contrato e DS para garantir 10 linhas visíveis sem scroll da página.
**Contexto:** critério A2 do plano nunca foi garantido por contrato — não há altura travada (PEND-01). A remoção da barra de ações (T01/D4) e a reversão de layout (T07) mudam a altura disponível, por isso vem depois.
**Arquivos:** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (CSS ~470-500) · `docs/_canonico/03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md`.
**Requisitos:** com 15 programas em 1366×768, 10 linhas simultâneas visíveis; sem perda de legibilidade; medida documentada no DS.
**Critérios de conclusão:** verificação no app real (ou contrato aberto em viewport 1366×768) mostrando 10 linhas; revisão visual aprovada.
**Restrições:** não alterar colunas/ordem da grade (definidas em T07); não mexer em outras telas.
**Dependências:** T01 e T07.
**Complexidade:** Média.
**Modelo mínimo:** Modelo intermediário — ajuste dimensional com verificação visual em viewport real e sincronização DS.
**Estimativa de contexto:** Médio.

## T07 — Reverter o layout da lista à referência aprovada

**Objetivo:** ajustar a grade e o formato das linhas do explorer (CSS ~470-500 + render `renderFiles` ~3324-3361) para a referência apontada na decisão D3.
**Contexto:** o Mestre reprovou o layout resultante dos blocos B2/B3/B4 e quer o comportamento anterior (PEND-02). A referência exata (commit/print) precisa vir do Mestre; a reversão nasce no contrato (MOCKUP PRIMEIRO) e atualiza a anatomia da linha no DS.
**Arquivos:** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` · `docs/_canonico/03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md`.
**Requisitos:** lista idêntica à referência aprovada; funcionalidades preservadas (seleção, chips, avisos, editar/excluir); DS re-sincronizado.
**Critérios de conclusão:** comparação lado a lado com a referência aprovada pelo Mestre; pytest/QA sem regressão.
**Restrições:** não tocar na lógica de seleção/teclado/marquee (C1, aprovada); não tocar na busca (C2); não tocar na bridge.
**Dependências:** decisão D3; recomendado após T01 (barra já removida define o topo da área).
**Complexidade:** Alta.
**Modelo mínimo:** Modelo avançado — reestrutura a grade central da tela principal com alto risco de regressão visual e funcional.
**Estimativa de contexto:** Grande.

## T08 — Restaurar e arquivar a pasta ANALISE-MELHORIAS-UX-2026-07-02

**Objetivo:** restaurar os 26 arquivos apagados sem commit (`git restore`) e movê-los com `git mv` para `docs/_arquivo/2026-07-06/ANALISE-MELHORIAS-UX-2026-07-02/` com entrada no `MANIFESTO.md`.
**Contexto:** a exclusão está pendente no working tree — protocolo de limpeza manda mover, nunca apagar (PEND-07.1).
**Arquivos:** `docs/PLANEJAMENTO/ANALISE-MELHORIAS-UX-2026-07-02/` (via git) · `docs/_arquivo/2026-07-06/`.
**Requisitos:** `git status` limpo quanto a essas exclusões; conteúdo íntegro no arquivo morto; manifesto com motivo.
**Critérios de conclusão:** pasta ausente de `docs/PLANEJAMENTO/`, presente em `docs/_arquivo/2026-07-06/`, commit registrado.
**Restrições:** não apagar conteúdo; não tocar em outros docs.
**Dependências:** Nenhuma.
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — operação mecânica de git sem decisão de conteúdo.
**Estimativa de contexto:** Muito pequeno.

## T09 — Adicionar cabeçalhos SUPERADO aos dois planos de origem

**Objetivo:** inserir no topo de `PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` e `RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md` o cabeçalho `SUPERADO — ver PLANO-UNIFICADO-UX-EXPLORER.md`.
**Contexto:** o plano unificado exige isso na sua seção Origem; nunca foi feito (PEND-07.2).
**Arquivos:** os dois `.md` em `docs/PLANEJAMENTO/`.
**Requisitos:** cabeçalho datado no topo, sem apagar conteúdo.
**Critérios de conclusão:** primeira linha de cada arquivo indica SUPERADO com o apontamento.
**Restrições:** não mover nem editar o corpo dos documentos.
**Dependências:** Nenhuma.
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — edição de duas linhas de texto.
**Estimativa de contexto:** Muito pequeno.

## T10 — Arquivar planos concluídos e o backup solto da pasta canônica

**Objetivo:** propor ao Mestre a lista final e, após aprovação, `git mv` para `docs/_arquivo/2026-07-06/` + `MANIFESTO.md`: `PLANO-EXECUCAO-AUDITORIA-REFATORACAO.md`, `PROMPT-PROXIMA-SESSAO-UX-EXPLORER.md`, `PLANO-VERIFICACAO-REFATORACAO.md`, `PLANO-MELHORIAS-PAGINA-VENDAS.md`, `PLANO-CAPTURA-EMAIL.md` (conferir status antes) e `docs/_canonico/03-DESIGN-SYSTEM.html.bak.ciclo-1-tentativa-1`.
**Contexto:** limpeza da pasta viva conforme `PROTOCOLO-DE-LIMPEZA.md` (PEND-07.3/.4). Os planos `PLANO-UNIFICADO-UX-EXPLORER*.md` NÃO entram — só após quitar T01–T07.
**Arquivos:** os listados · `docs/_arquivo/2026-07-06/`.
**Requisitos:** aprovação explícita do Mestre da lista antes de mover; nada apagado; manifesto com motivos.
**Critérios de conclusão:** pasta `docs/PLANEJAMENTO/` só com docs vivos; canônica sem `.bak`; commit registrado.
**Restrições:** não tocar em `REDESIGN-GERAL/`, `PLANO-BETA-TESTADORES.md`, `PLANO-PAINEL-ADMIN.md`, `Manual_Programacao_Fanuc_CNC.md`, canônicos.
**Dependências:** Nenhuma (mas os planos UX Explorer só se arquivam após T01–T07).
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — movimentação de arquivos com lista pré-aprovada.
**Estimativa de contexto:** Pequeno.

## T11 — Sincronizar PLAN.md e HANDOFF.md com o estado real

**Objetivo:** atualizar os dois arquivos: PLANO-01/02/03/04 concluídos (com ressalva das divergências desta auditoria) e frente ativa = `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/`.
**Contexto:** hoje cada um aponta como "próximo" o que o outro dá como concluído (PEND-08).
**Arquivos:** `PLAN.md` · `HANDOFF.md` (raiz).
**Requisitos:** coerência entre os dois; HANDOFF ≤20 linhas; apontar o backlog desta pasta como próximo trabalho.
**Critérios de conclusão:** leitura de "continuar" leva direto à próxima tarefa do backlog sem contradição.
**Restrições:** não alterar as regras de processo do PLAN.md.
**Dependências:** Nenhuma (idealmente após T01/T02 para refletir progresso, mas pode ser feita já).
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — edição documental curta.
**Estimativa de contexto:** Muito pequeno.

## T12 — Testes dedicados do monitor de pasta e ações do explorer (condicional)

**Objetivo:** se D5 = extrair: mover os testes de folder monitor e ações do explorer de `test_web_bridge.py` para `test_folder_monitor.py` e `test_web_bridge_explorer_actions.py`. Se D5 = aceitar: registrar exceção no plano-base e encerrar.
**Contexto:** o plano §5 pedia arquivos dedicados; a cobertura existe embutida (PEND-06). Divergência apenas organizacional.
**Arquivos:** `flownc/tests/test_web_bridge.py` (+ novos arquivos) ou `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md` (exceção).
**Requisitos:** pytest 100% verde após qualquer movimentação; nenhum teste perdido.
**Critérios de conclusão:** contagem de testes idêntica antes/depois; suíte verde.
**Restrições:** não alterar o comportamento dos testes nem o código de produção.
**Dependências:** decisão D5; se extrair, executar após T02 (para não mover testes que serão removidos).
**Complexidade:** Baixa.
**Modelo mínimo:** Modelo pequeno — recorte e colagem de testes com verificação por pytest.
**Estimativa de contexto:** Pequeno.

---

## Ordem de execução sugerida

| # | Tarefa | Categoria | Bloqueio |
|---|---|---|---|
| 1 | T01 | Desbloqueadora (libera T02/T03/T06) | D4 |
| 2 | T02 | Desbloqueadora/limpeza de código | — |
| 3 | T04 | Bug (inconsistência backend×UI) | D1 |
| 4 | T05 | Comportamento | D2 |
| 5 | T07 | Interface | D3 |
| 6 | T06 | Interface | após T07 |
| 7 | T03 | Interface/DS | — |
| 8 | T12 | Limpeza | D5 |
| 9 | T08 | Limpeza | — |
| 10 | T09 | Limpeza | — |
| 11 | T10 | Limpeza | aprovação da lista |
| 12 | T11 | Documentação | — |

> T08, T09 e T11 não têm bloqueio nenhum — servem de tarefas imediatas enquanto as decisões D1–D4 não saem.
