# Backlog REFINADO (vigente) — 2026-07-06

> **Este documento SUBSTITUI o `01-BACKLOG.md`** após a entrevista de refinamento com o Mestre. Todas as decisões estão fechadas — nenhuma tarefa depende de suposição. Executar na ordem, uma por sessão, gate "pode seguir".
> Regras transversais: MOCKUP PRIMEIRO (DS `03/04` → contrato `01` → app), pytest/ruff/mypy verdes no venv `flownc/.venv`, revisão visual ao fim de tarefas visuais.

## Índice de acompanhamento (fonte única — riscar ao concluir, nunca remover nem renumerar)

1. Remover Acesso rápido do contrato — Tirar botão/menu/JS/CSS do `01`; barra permanece. — **Modelo pequeno**
2. Remover quick access da bridge — Excluir `getQuickAccessFolders` + testes. — **Modelo pequeno**
3. Reordenar colunas da lista + coluna Tipo — Aplicar ordem oficial da grade no `01`/DS. — **Modelo avançado**
4. Botão textual "Editor 2D" — Substituir o lápis pelo rótulo textual. — **Modelo pequeno**
5. Alinhamento vertical dos indicadores — Slots fixos; indicador menor não desloca os demais. — **Modelo intermediário**
6. Altura da lista (10 programas) + topo — Travar densidade e reorganizar o topo do painel. — **Modelo intermediário**
7. Menus de ações fora do Editor 2D — Verificar/remover réplica indevida. — **Modelo pequeno**
8. Botão do menu retrátil retangular — Redondo → retangular sutil, replicado no DS. — **Modelo pequeno**
9. Estado inicial minimalista — Textos curtos, botão redimensionado, tela limpa. — **Modelo intermediário**
10. Pulsação laranja no botão principal — Animação lenta até a primeira pasta. — **Modelo pequeno**
11. Hierarquia visual inicial — Controles discretos + sidebar recolhida por padrão. — **Modelo pequeno**
12. Guia automático pós-boas-vindas — Iniciar guia sozinho com mensagem de introdução. — **Modelo intermediário**
13. Revisão das etapas do guia — Corrigir etapa final e coerência do fluxo. — **Modelo intermediário**
14. Atualizar DS e plano-base — Barra sem quick access + exceção dos testes. — **Modelo pequeno**
~~15. Restaurar/arquivar ANALISE-MELHORIAS-UX — `git restore` + mover ao arquivo morto. — **Modelo pequeno**~~ ✅ 06/07
~~16. Cabeçalhos SUPERADO — Marcar os 2 planos de origem. — **Modelo pequeno**~~ ✅ 06/07
~~17. Arquivar planos concluídos + .bak — Lista aprovada → `_arquivo/2026-07-06/` (mantidos c/ ressalva: PLANO-VERIFICACAO-REFATORACAO, PLANO-CAPTURA-EMAIL, PLANO-UNIFICADO-UX-EXPLORER*). — **Modelo pequeno**~~ ✅ 06/07
~~18. Sincronizar PLAN.md e HANDOFF.md — Estado real + frente ativa = este backlog. — **Modelo pequeno**~~ ✅ 06/07

---

## Decisões fechadas na entrevista (06/07)

- **Barra de ações:** permanece, só o botão **Acesso rápido** sai.
- **Lista de programas — ordem oficial das colunas:** Checkbox · Programa · Área dos indicadores · **Tipo do arquivo** · Data de modificação · Tamanho · Botão **Editor 2D** · Botão Excluir. (Tipo imediatamente antes de Modificado.)
- **Botão de edição da linha:** deixa de ser só ícone de lápis; vira botão **textual "Editor 2D"** (consistência com o menu). Excluir permanece como está.
- **Menus de ações (editar/copiar etc.):** pertencem SÓ ao painel Editor lotes; **não podem existir no Editor 2D** — verificar e remover réplicas.
- **Altura da lista:** ≥10 programas visíveis; reorganizar/otimizar o topo do painel de configurações para liberar área, sem desorganizar a interface.
- **Indicadores:** alinhamento vertical idêntico em todas as linhas — indicador menor não pode deslocar os demais (colunas/slots fixos; qualquer abordagem estável serve).
- **Botão do menu retrátil:** hoje redondo; deve ser **retangular sutil**, replicado no Design System.
- **Estado inicial (sem pastas):** minimalista — textos curtos e diretos ("Adicionar pasta"), sem parágrafos explicativos; botão principal em destaque com **pulsação lenta em tom alaranjado** (aparece/desaparece) até a primeira pasta ser adicionada; demais controles discretos/levemente opacos; **menu lateral recolhido por padrão** na primeira utilização.
- **Guia de primeiros passos:** após a tela de boas-vindas ser confirmada, o guia inicia **automaticamente** (sem depender do botão de ajuda); começa com mensagem de introdução ("primeira utilização guiada" — texto ajustável); revisar TODAS as etapas — a **etapa final está incorreta/confusa** (destaques, botão esperado, sequência, coerência instrução↔interface).
- **Testes:** aceitar cobertura embutida em `test_web_bridge.py` como está; apenas registrar a exceção no plano-base.

## Tarefas (ordem de execução)

### 1. Remover o "Acesso rápido" do contrato — Modelo pequeno
Contrato `01`: remover `#explorer-quick-btn`, `#explorer-quick-menu`, `toggleQuickAccessMenu` + fallback (~2793) e CSS `explorer-actions-bar__quick`/`explorer-quick-menu`. Copiar/Renomear/Duplicar/Apagar ficam. Critério: grep sem ocorrências de quick access; tela Lote sem erro de JS. Não tocar na bridge.

### 2. Remover `getQuickAccessFolders` da bridge e testes — Modelo pequeno
`flownc/ui/web_bridge.py` + testes de quick access em `flownc/tests/test_web_bridge.py`. Critério: `grep -ri quick flownc/` vazio; pytest verde. Depende da 1.

### 3. Reordenar colunas da lista e exibir a coluna Tipo — Modelo avançado
Contrato `01` (CSS grid ~475/484 + `renderFiles` ~3324-3361) + DS `03/04` (anatomia da linha): aplicar a ordem oficial (decisões acima). O backend já fornece `"type"` (`web_bridge.py:147`) — só renderizar. Não tocar em seleção/teclado/marquee nem busca. Critério: colunas na ordem exata, tipo visível por extensão, pytest/QA sem regressão, revisão visual.

### 4. Substituir o lápis pelo botão textual "Editor 2D" — Modelo pequeno
Na linha da lista (contrato `01`, `btn-rowedit` ~3355) e no DS: botão textual "Editor 2D" na posição definida pela tarefa 3 (penúltima coluna). Excluir intacto. Depende da 3 (posição da coluna).

### 5. Alinhamento vertical fixo dos indicadores — Modelo intermediário
Contrato `01` (célula `chips-cell`/`warn-slot` e CSS): slots de largura estável para que indicador menor não desloque os demais; alinhamento idêntico entre todas as linhas. Preservar overflow `+N` e `chip-editing`. Critério: com mistura de indicadores curtos/longos, colunas visuais permanecem alinhadas. Depende da 3.

### 6. Altura da lista: 10 programas visíveis + reorganização do topo — Modelo intermediário
Contrato `01`: travar altura de linha e área da `.explorer-wrap`; reorganizar o topo do painel de configurações (busca, barra de ações, cabeçalhos) para liberar altura. Meta: ≥10 linhas visíveis em 1366×768 sem scroll da página, sem perder legibilidade. DS atualizado com as medidas. Depende das 1, 3, 4 e 5 (altura final da linha).

### 7. Garantir que os menus de ações não existam no Editor 2D — Modelo pequeno
Verificar no contrato `01` se a barra de ações/menus do Lote foi replicada na superfície do Editor 2D (`.editwrap`); remover qualquer réplica. Critério: ações de arquivo só no painel Editor lotes.

### 8. Botão do menu retrátil retangular sutil — Modelo pequeno
DS `03` (gaveta retrátil canônica) + contrato `01` (`.sbnav-toggle` ~286-295): trocar o formato redondo por retangular sutil, mantendo posição no meio da divisão, rotação do ícone e persistência. Critério: visual aprovado pelo Mestre; DS e contrato espelhados.

### 9. Estado inicial minimalista (sem pastas) — Modelo intermediário
Contrato `01` (superfície de estado vazio da tela Lote): reduzir textos a instruções curtas ("Adicionar pasta"), remover explicações longas, redimensionar o botão grande. Critério: tela limpa, foco óbvio na primeira ação; revisão visual.

### 10. Pulsação laranja no botão principal até a primeira pasta — Modelo pequeno
Contrato `01` + DS: animação CSS de pulsação lenta (tom alaranjado, fade in/out contínuo) no botão "Adicionar pasta", ativa só enquanto não houver pasta; respeitar `prefers-reduced-motion`; só `transform`/`opacity`. Depende da 9.

### 11. Hierarquia visual inicial + menu recolhido por padrão — Modelo pequeno
Contrato `01`: enquanto não houver pasta, demais botões discretos/levemente opacos e sidebar recolhida por padrão na primeira utilização (sem sobrescrever a preferência salva depois). Depende da 9.

### 12. Guia automático após a tela de boas-vindas — Modelo intermediário
Contrato `01` (+ `web_bridge.py` se a persistência exigir): ao confirmar as boas-vindas na primeira execução, iniciar o guia automaticamente com mensagem de introdução ("primeira utilização guiada"). Sem depender do botão de ajuda; reinício pela Ajuda continua funcionando.

### 13. Revisão e correção das etapas do guia — Modelo intermediário
Contrato `01` (máquina de estados do tutorial): revisar todas as etapas — destaques, botão esperado, sequência, coerência instrução↔interface — e corrigir especialmente a etapa final (comportamento incorreto/confuso). Critério: fluxo completo início→fim sem inconsistência, validado no app real. Depende da 12 (e das tarefas visuais 3-6/9-11, que mudam as âncoras).

### 14. Atualizar DS e plano-base (Acesso rápido + exceção de testes) — Modelo pequeno
DS `03/04`: card da barra de ações sem Acesso rápido. `PLANO-UNIFICADO-UX-EXPLORER.md`: nota de revisão 06/07 (C3 sem quick access) + exceção aceita dos testes embutidos. Depende das 1 e 2.

### 15. Restaurar e arquivar a pasta ANALISE-MELHORIAS-UX — Modelo pequeno
`git restore` dos 26 arquivos apagados sem commit + `git mv` para `docs/_arquivo/2026-07-06/` + `MANIFESTO.md`. Nada apagado.

### 16. Cabeçalhos SUPERADO nos planos de origem — Modelo pequeno
Topo de `PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` e `RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md`: `SUPERADO — ver PLANO-UNIFICADO-UX-EXPLORER.md`.

### 17. Arquivar planos concluídos e backup solto — Modelo pequeno
Propor lista final (PEND-07.3/.4: planos concluídos + `03-DESIGN-SYSTEM.html.bak.ciclo-1-tentativa-1`), aprovar com o Mestre, `git mv` para `docs/_arquivo/2026-07-06/` + manifesto. Planos UX Explorer só após as tarefas 1-14.

### 18. Sincronizar PLAN.md e HANDOFF.md — Modelo pequeno
Estado real + frente ativa = este backlog (`02-BACKLOG-REFINADO.md`). HANDOFF ≤20 linhas.
