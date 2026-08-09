# Laudo Técnico de Auditoria — FlowNC (UI v4 / Editor / Lote / Biblioteca)

> **STATUS: CONSOLIDADO em `PLAN.md` (plano único) — 2026-06-15.** Este arquivo permanece **apenas como laudo técnico detalhado por item** (análise, causa, localização, riscos). O **plano de execução é o `PLAN.md`** (raiz): revisado, com decisões fechadas (I9 = 5ª tela; I2 = bloco→biblioteca + config multi-tipo), correções, melhorias e roadmap mockup-primeiro (8 changes C1–C8). Para executar, siga o `PLAN.md`, não este laudo.

## Contexto
O Mestre listou ~13 itens entre bugs, ajustes de UI/UX e uma nova funcionalidade. O objetivo é validar cada ponto contra o código real, apontar causa provável, localização, riscos e a melhor solução, e fechar com prioridades. Esta auditoria foi feita lendo os módulos `flownc/ui/` (editor_panel, compositor_v4, program_list_v4, lote_screen, codigos_screen, action_button, rail, main_window) e `flownc/core/` (matcher, scan, verifier, file_handler, library_store). Nada foi alterado — este é um laudo + roadmap para aprovação.

**Achado transversal:** vários itens que o Mestre relata como "bug" foram lidos pelo código como "implementado". Isso indica bugs de runtime/percepção que só se confirmam executando o app. Esses itens estão marcados como **necessita reprodução** — não como falsos.

---

## Itens auditados

### I1 — Aviso "estourado" no bloco de baixo ao começar a escrever (Inserir bloco)
- **Descrição:** ao digitar na seção de inserir/acionar bloco, o texto de aviso transborda sobre o bloco de baixo.
- **Validação:** Necessita reprodução (procede como sintoma visual; não confirmado no código).
- **Análise:** o campo de texto do bloco tem altura fixa (`setFixedHeight(82)`) e os avisos/prévia usam `setWordWrap(True)` ([compositor_v4.py](flownc/ui/components/compositor_v4.py) `_build_ins`, ~375–467). Em teoria não há overflow. O estouro real costuma vir de label sem `wordWrap` num caminho específico, label sem largura máxima, ou tooltip de validação renderizado fora do container.
- **Causas prováveis:** (1) o aviso é exibido como tooltip/label de erro que não respeita o layout; (2) falta `maximum width`/`size policy` no label de aviso quando a mensagem é longa; (3) o aviso aparece numa aba e empurra o conteúdo da aba vizinha por compartilharem o mesmo `QStackedWidget`/altura.
- **Solução recomendada:** padronizar todos os labels de aviso com `wordWrap` + `sizePolicy` vertical fixa e reservar a área do aviso (altura mínima estável), evitando "pulo" de layout. Confirmar com reprodução qual label específico transborda.
- **Benefícios:** estabilidade visual, sem texto sobreposto.
- **Localização:** `flownc/ui/components/compositor_v4.py` (aba Inserir bloco) e `flownc/ui/style.qss` (regras de label de aviso).
- **Riscos/Dependências:** baixo; só layout.
- **Observações:** capturar print no momento do estouro acelera o diagnóstico.

### I2 — Salvamento individual por tipo de edição + validação "Trocar por"
- **Descrição:** a seção de adicionar bloco não salva config individualmente; pede para preencher "trocar por"; cada tipo de edição deveria ter salvamento individual.
- **Validação:** Procede parcialmente.
- **Análise:** hoje o compositor monta um objeto `Edicao` (swap/ins/rename) e emite para o lote; **não há salvar por edição** — só "salvar configuração" global, que pelo `config_store` grava **apenas uma troca (swap)**, ignorando bloco e renomear ([config_store.py] / [compositor_v4.py] `_montar_edicao`, `_emit_add`). A validação que "pede trocar por" é o `_swap_ok()` exigindo destino (ou "× Remover").
- **Causas:** `config_store.save_config` foi desenhado só para swap (schema com 1 edição de troca); a UI de salvar fica no rodapé do lote, não por aba.
- **Solução recomendada:** estender o `config_store` para serializar os três tipos (swap/ins/rename) e expor um "salvar este modelo" por aba do compositor, de forma que bloco e renomear também virem configs reutilizáveis. Tratar "salvar bloco" como item da biblioteca de blocos (ver I5).
- **Benefícios:** reaproveitar edições montadas; menos retrabalho do operador.
- **Localização:** `flownc/core/config_store.py`, `flownc/ui/components/compositor_v4.py`, `flownc/ui/screens/lote_screen.py`.
- **Riscos/Dependências:** mexe no formato salvo em disco → exige `schema_version` e migração leve. Conecta com I5.
- **Observações:** decidir com o Mestre se "salvar individual" = nova config nomeada ou = novo item de biblioteca (recomendo biblioteca para blocos).

### I3 — Adicionar/digitar código direto no input "Trocar por" / "Substituir" (sem ir à tela Códigos) + sugerir salvar novo
- **Descrição:** permitir digitar código manualmente no dropdown de troca/substituição, mesmo fora da biblioteca; se não existir, sugerir salvar.
- **Validação:** Procede parcialmente.
- **Análise:** no **Editor**, os combos já são editáveis (`CodeCombo` com `setEditable(True)`, `NoInsert`) e aceitam texto livre ([code_combo.py]). No **Compositor (Lote)**, os campos de troca usam `LibDropdown` (seleção da biblioteca) — é aí que falta digitação livre + atalho "salvar novo código". Não há, em nenhum dos dois, o fluxo "código novo detectado → salvar na biblioteca?".
- **Causas:** `LibDropdown` foi pensado como seletor fechado; `CodeCombo` aceita texto mas não oferece persistir.
- **Solução recomendada:** unificar o comportamento — campo editável com autocomplete (`QCompleter`) sobre a biblioteca; ao confirmar um valor inexistente, exibir ação leve "Salvar 'XXX' na biblioteca?" que chama `library_store.save_library`. Aplicar tanto no Editor quanto no Compositor.
- **Benefícios:** menos troca de tela, captura natural de novos códigos, biblioteca cresce com o uso.
- **Localização:** `flownc/ui/components/code_combo.py`, `LibDropdown` (em `compositor_v4.py`), `flownc/core/library_store.py`.
- **Riscos/Dependências:** validar formato do código antes de salvar; conecta com I4/I5.
- **Referências:** padrão `QComboBox` editável + `QCompleter` (Qt Widgets); UX de "create on the fly" (combobox com opção "criar novo", comum em libs como react-select).

### I4 — Tela Códigos: adicionar opção de Editar
- **Descrição:** poder ajustar um código já salvo, não só excluir.
- **Validação:** Procede.
- **Análise:** a tela Códigos hoje é CRUD parcial — adicionar e excluir; **editar = excluir + re-adicionar** ([codigos_screen.py] `_on_adicionar`, `_on_remover`). Isso perde tags/descrição e quebra o fluxo.
- **Causas:** o `_build_row` só inclui botão "Excluir" (`ActionButton("del", …)`).
- **Solução recomendada:** adicionar `ActionButton("edit", …)` por linha reabrindo o diálogo `_AddCodeDialog` pré-preenchido; ao confirmar, substituir a entrada (a chave é `find`). Reaproveita o diálogo existente.
- **Benefícios:** correção de descrição/código sem perder dados; consistência com o padrão de cartões (Editar/Duplicar/Excluir).
- **Localização:** `flownc/ui/screens/codigos_screen.py`.
- **Riscos/Dependências:** baixo; lógica já existe em `save_library` (dedup por `find`).

### I5 — Biblioteca com 2 seções: Códigos e Blocos
- **Descrição:** separar biblioteca em "Códigos" e "Blocos".
- **Validação:** Procede (já há base no modelo de dados).
- **Análise:** o modelo `CodeEntry` já distingue bloco por `tags=["bloco"]` + `replace` preenchido (`tem_bloco`). A tela Códigos hoje mistura tudo numa lista só. Os "blocos" já aparecem como chips de modelo no Inserir bloco.
- **Causas:** falta de uma view dedicada que filtre por tag.
- **Solução recomendada:** dividir a tela Códigos em duas abas/seções (Códigos simples × Blocos), filtrando por `tem_bloco`. Blocos ganham editor multilinha; códigos mantêm find+descrição. Persistência continua no mesmo `library.json` (sem migração).
- **Benefícios:** organização clara; suporta I2 (salvar bloco) e I3 (salvar código novo) com destino certo.
- **Localização:** `flownc/ui/screens/codigos_screen.py`, `flownc/core/library_store.py`.
- **Riscos/Dependências:** baixo; é reorganização de view sobre dados já existentes.

### I6 — Botão "Aplicar aos marcados" sem função → remover
- **Descrição:** botão "aplicar em marcado" está sem uso e deve sair.
- **Validação:** Procede (com ressalva técnica).
- **Análise:** existe `"Aplicar aos marcados"` ([lote_screen.py:426](flownc/ui/screens/lote_screen.py)); `_on_aplicar_marcados` atribui os programas marcados **às edições que estão sem programas**. No fluxo atual, ao montar uma edição o compositor já injeta os marcados, então toda edição nasce com escopo → o botão fica habilitado só em caso raro (ex.: config carregada sem programas). É funcional, mas **redundante e confuso** no uso normal.
- **Causas:** sobra de um fluxo anterior onde a edição podia nascer sem programas.
- **Solução recomendada:** remover o botão da UI e cobrir o caso residual automaticamente — quando uma edição entra sem programas e há marcados, atribuir na hora (ou exibir o aviso âmbar já existente "Sem programas"). Limpar `_btn_aplicar`, `_on_aplicar_marcados`, `_refresh_aplicar`.
- **Benefícios:** rodapé do lote mais limpo; menos ambiguidade.
- **Localização:** `flownc/ui/screens/lote_screen.py` (425–574).
- **Riscos/Dependências:** garantir que o caso "config carregada sem escopo" continue tratado (auto-atribuição ou aviso). Baixo risco.

### I7 — Botão excluir no dropdown "Programas" (dentro do cartão) fora do padrão + falta divisória/tamanho/data
- **Descrição:** o "×" do dropdown de programas (no cartão de edição) destoa do padrão de botões; lista crua, sem linha divisória, sem tamanho/data como na lista aprovada.
- **Validação:** Procede.
- **Análise:** o "dropdown Programas" é o acordeão dentro de cada `_EdicaoCard` ([lote_screen.py] `_build_prog_expand`, ~198). Hoje cada item é só `nome + botão "×"/"desfazer"` (toggle de strikethrough). Não usa `ActionButton`, não tem divisória, e não mostra tamanho/data — ao contrário da lista principal `ProgramListV4`, que tem colunas Modificado/Tamanho e linhas estilizadas (`#FileRow`, 50px).
- **Causas:** o acordeão foi feito como lista mínima de revisão, sem reaproveitar o componente de linha da lista principal.
- **Solução recomendada:** padronizar o item do acordeão com a mesma anatomia da lista aprovada — nome + Modificado + Tamanho + ação de remover usando o padrão `ActionButton("del")` (lixeira vermelha), com divisória sutil entre itens (1px `COLOR_BORDER`). Idealmente extrair um componente de "linha de programa" reutilizado nos dois lugares.
- **Benefícios:** consistência visual, informação útil na revisão (peso/data), menos código duplicado.
- **Localização:** `flownc/ui/screens/lote_screen.py` (`_EdicaoCard`), `flownc/ui/components/program_list_v4.py` (`_FileRow` como base), `flownc/ui/style.qss`.
- **Riscos/Dependências:** ler `stat()` por arquivo no acordeão (custo trivial). Conecta com I10.

### I8 — Revisar se todos os elementos seguem os padrões
- **Descrição:** varredura de conformidade visual.
- **Validação:** Procede como tarefa preventiva.
- **Análise:** há um design system real — `action_button.py` (kinds edit/dup/del), `theme.py` (tokens de cor/tamanho), `style.qss` (sem hex literal, tudo por token), `icons.py` (ícones vetoriais). Pontos fora do padrão já detectados: botão "Aplicar aos marcados" (`GhostBtnV4`), o "×" do acordeão (I7), e botões ad-hoc no editor (`↑`, `↓`, "Um a um", "Substituir todos") que não usam o padrão `ActionButton`.
- **Solução recomendada:** auditoria de conformidade dirigida — inventariar todo `QPushButton`/`QLabel` de aviso e classificar (primário laranja, secundário slate, ghost, del). Converter os divergentes para tokens/`ActionButton`. Fazer isso após I12/I13 (redesenho do editor) para não retrabalhar.
- **Benefícios:** identidade consistente, manutenção menor.
- **Localização:** transversal (`flownc/ui/`).
- **Riscos/Dependências:** baixo; cosmético, mas amplo.

### I9 — Nova funcionalidade: Verificação de código (varredura, multi-código, relatório, motor separado)
- **Descrição:** seção independente que varre os programas e confere se um/vários códigos (ex.: M09) foram removidos de todos — com relatório.
- **Validação:** Procede; **alto valor, baixo custo de núcleo** (motor já existe).
- **Análise:** o core já tem tudo para isso, sem duplicar lógica: `matcher.find_spans` (com boundary CNC, evita M9 casar M90), `scan.count_occurrences` (conta por arquivo, com `read_fn` injetável), `file_handler.read_file` (lê preservando encoding), e principalmente `verifier.run_configurable` com `VerificationType.MUST_NOT_EXIST` / `MUST_EXIST` / `COUNT_*`. O pedido do Mestre ("M09 saiu de todos?") é exatamente `MUST_NOT_EXIST`.
- **Causas:** só falta a UI e um orquestrador fino; o "motor de análise separado" pedido já está isolado em `core/` (independente do motor de publicação).
- **Solução recomendada:** nova tela "Verificação" (5ª no rail) que recebe os programas marcados + uma lista de códigos a checar (multi), roda a varredura via `scan`/`verifier` e exibe relatório por código × programa (presente/ausente/quantidade), com exportação opcional. Registrar a tela em `rail.py` (`VERIFICACAO = 4`) e `main_window.py` (`_stack.addWidget`). O motor fica separado do de edição (atende "sem erros duplos").
- **Benefícios:** conferência de QA do chão de fábrica (garantir remoção de M09/refrigeração etc.), independente da edição.
- **Localização (nova):** `flownc/ui/screens/verificacao_screen.py` (novo), reusando `core/scan.py`, `core/verifier.py`, `core/matcher.py`, `core/file_handler.py`; registro em `rail.py` + `main_window.py`.
- **Riscos/Dependências:** definir UX de entrada de múltiplos códigos (chips) e formato do relatório; reaproveitar `ProgramListV4` para escolher o escopo. Médio esforço de UI, baixo de núcleo.
- **Referências:** padrão "lint/检查 report" (lista de regras × arquivos); `MUST_NOT_EXIST` já é o equivalente a uma regra de lint.

### I10 — Ação ao excluir programa do grupo do dropdown (grupo vazio / edição órfã)
- **Descrição:** não há ação clara ao excluir um programa do grupo; grupo vazio deveria sair; a edição correspondente deveria sumir ou avisar.
- **Validação:** Procede.
- **Análise:** ao remover programas no acordeão, eles ficam riscados e a remoção é efetivada ao recolher ([lote_screen.py] `_toggle_risca`, `_build_prog_expand`). Quando a edição fica sem programas, o cartão vira âmbar com aviso "Sem programas — adicione ou remova esta edição", e o "CONFERIR LOTE" é bloqueado. **Não há remoção automática** nem decisão clara — fica num limbo.
- **Causas:** decisão de design deixou o cartão órfão visível para o usuário resolver, mas sem caminho de ação direto.
- **Solução recomendada (sugestão melhor):** quando a edição ficar sem programas, oferecer ação explícita inline no próprio aviso âmbar — dois botões: "Atribuir marcados" e "Remover edição". Opcional: confirmação "esta edição ficará sem programas e será removida — confirmar?" no momento de esvaziar. Evita o limbo e o bloqueio silencioso do CTA. Não remover automaticamente sem aviso (perda de trabalho).
- **Benefícios:** fluxo previsível; nada some sem o operador entender.
- **Localização:** `flownc/ui/screens/lote_screen.py` (`_EdicaoCard`, `_refresh_cta`).
- **Riscos/Dependências:** conecta com I6 (auto-atribuição) e I7 (UI do acordeão).

### I11 — Editor: "Localizar código" (e outras funções) não funciona
- **Descrição:** a busca do editor não responde; possivelmente outras ações também.
- **Validação:** Necessita reprodução (código aparenta estar ligado).
- **Análise:** `cb_find.currentTextChanged → _on_find_text_changed` ([editor_panel.py:519](flownc/ui/editor_panel.py)); o handler conta ocorrências, realça e navega. `currentTextChanged` dispara ao digitar no combo editável. Logo, "não funciona" tende a ser bug de runtime específico, não código ausente.
- **Causas prováveis (hipóteses):** (1) arquivo acima de `_MAX_LINES_HIGHLIGHT` → realce desativado e a UI parece inerte (mostra "arquivo grande — realce desativado"); (2) `_combo_code` retornando vazio em algum estado; (3) realce aplicado mas com cor de baixo contraste/encoberto por QSS, dando impressão de "não achou"; (4) confusão entre "Localizar" (só navega/realça) e "Substituir" (campo `cb_repl`) — o "Localizar" não substitui por design.
- **Solução recomendada:** reproduzir com um arquivo real e observar `lbl_count`/`lbl_pos`. Se for (1), revisar o limite e dar feedback melhor; se (3), revisar contraste do `OccurrenceHighlighter` no `style.qss`. Tratar junto do redesenho I12/I13.
- **Benefícios:** função central do editor confiável.
- **Localização:** `flownc/ui/editor_panel.py` (`_on_find_text_changed`, `_navigate_to`, `OccurrenceHighlighter`), `flownc/ui/style.qss`.
- **Riscos/Dependências:** sem reprodução, correção é hipótese — não aplicar às cegas.

### I12 — Editor: "Localizar" + botão "Um a um" ("1 a 1") ineficiente; painel grande
- **Descrição:** o "Localizar" é um label seguido de combo e o passo-a-passo é o botão "Um a um"; layout grande e disperso. Sugestão do Mestre: o texto "Localizar" vira botão e remove-se o "1 a 1".
- **Validação:** Procede (UX).
- **Análise:** o editor tem 3 barras (cabeçalho, Localizar, Substituir/Inserir) + stepbar oculta + editor ([editor_panel.py] ~457–579). Muitos controles soltos (`↑ ↓`, "Substituir todos", "Um a um", "+ Inserir bloco") sem hierarquia clara. O "Um a um" e o "Localizar" não estão visualmente conectados, embora compartilhem navegação.
- **Causas:** crescimento incremental das toolbars sem redesenho.
- **Solução recomendada:** consolidar numa barra de busca/substituição compacta no estilo de editores modernos (campo + contador "n/N" + setas integradas + ações "Substituir/Substituir todos"). Transformar "Localizar" em ação real e descontinuar "Um a um" como botão separado, oferecendo o passo-a-passo como modo da própria barra (navegar + substituir atual). Ver I13.
- **Benefícios:** painel limpo, autointuitivo, menos cliques.
- **Localização:** `flownc/ui/editor_panel.py`, `flownc/ui/style.qss`.
- **Riscos/Dependências:** engloba I11; mudança de layout significativa — fazer com mockup primeiro (regra do projeto).
- **Referências:** find/replace widget do VS Code e do Qt Creator (campo único + contador + navegação inline) como padrão consolidado.

### I13 — Redesenho geral da seção de edição (UI/UX minimalista, áreas separadas, pesquisa de referências)
- **Descrição:** revisar toda a seção de edição para ficar mais simples/limpa, separar funções em áreas, com base em referências validadas (incl. GitHub).
- **Validação:** Procede (guarda-chuva de I11+I12).
- **Análise:** consolida os ajustes do editor num redesenho único, regido pela regra do projeto "MOCKUP PRIMEIRO" (`mockups/FlowNC_painel_final_aprovado.html` é o contrato). Estrutura sugerida: (a) cabeçalho do arquivo + salvar/desfazer; (b) barra única de busca/substituição compacta; (c) ação "Inserir bloco" destacada; (d) editor com gutter. Separar "buscar/substituir" de "inserir bloco" em áreas visuais distintas.
- **Solução recomendada:** produzir primeiro o mockup do editor, validar com o Mestre, depois portar ao app. Pesquisar referências (find/replace de VS Code, Qt Creator, editores G-code) para o padrão de barra compacta.
- **Benefícios:** experiência coerente, base para manutenção.
- **Localização:** `mockups/` (novo mockup do editor) → `flownc/ui/editor_panel.py`.
- **Riscos/Dependências:** maior esforço; depende de aprovação de mockup. Engloba I11, I12, parte do I8.
- **Referências:** a aprofundar com busca dirigida em GitHub (editores de G-code PySide/PyQt) se o Mestre autorizar.

---

## Melhorias preventivas (não solicitadas, identificadas na auditoria)
- **P1 — Histórico não é persistido em disco.** As publicações vivem só em memória (`MainWindow`), perdidas ao fechar o app. Risco de perda de rastreabilidade. Recomenda-se persistir em JSON (como a biblioteca). **Prioridade: Alta** (é dado de auditoria do operador).
- **P2 — `config_store` só serializa troca (swap).** Bloco e renomear não podem ser salvos como configuração — conecta com I2. **Média.**
- **P3 — Sem autocomplete (`QCompleter`) nos combos de código.** Digitação livre existe, mas sem sugestão — conecta com I3. **Média.**
- **P4 — Componente de "linha de programa" duplicado** entre `ProgramListV4` e o acordeão do cartão (I7). Extrair um único componente reduz manutenção. **Média.**
- **P5 — Validação de formato ao salvar código novo** (I3): impedir lixo na biblioteca. **Baixa.**

## Refatorações / padronizações sugeridas
- Extrair componente único de linha de programa (nome + data + tamanho + ação) reutilizado na lista principal, no acordeão e na futura tela de Verificação.
- Migrar botões ad-hoc do editor para o padrão `ActionButton`/tokens (I8).
- Unificar o comportamento dos campos de código (Editor `CodeCombo` × Compositor `LibDropdown`) num único widget editável com autocomplete + "salvar novo".
- Padronizar a área de aviso (altura reservada + `wordWrap`) em todo o app para evitar "pulos" e estouros de layout (raiz comum de I1).

---

## Resumo executivo
O FlowNC está estruturalmente saudável: o núcleo de busca/varredura/verificação (`matcher`, `scan`, `verifier`, `file_handler`) é sólido e reutilizável, e há um design system real. Os itens do Mestre se dividem em três blocos: **(a) acertos de UI/UX e padrão** (I1, I7, I8, I10, I12, I13) — médio esforço, alto retorno de usabilidade; **(b) capacidades de biblioteca/edição** (I2, I3, I4, I5) — esforço médio, mexem em persistência; **(c) nova feature de Verificação** (I9) — alto valor, baixo custo de núcleo porque o motor já existe. Dois itens reportados como bug (I1 estouro, I11 localizar) precisam de reprodução no app antes de correção, para não corrigir às cegas. A regra do projeto "MOCKUP PRIMEIRO" se aplica especialmente ao redesenho do editor (I12/I13).

## Prioridades sugeridas
- **Crítica:** I11 (localizar do editor — função central; reproduzir e corrigir). 
- **Alta:** I1 (estouro de aviso), I6 (remover "Aplicar aos marcados"), I9 (Verificação de código — alto valor/baixo custo), I10 (fluxo de edição órfã), I4 (editar código na biblioteca), P1 (persistir histórico).
- **Média:** I7 (padronizar acordeão com data/tamanho/divisória), I3 (digitar+salvar código no input), I5 (biblioteca em 2 seções), I2 (salvar edição individual / config completa), P2, P3, P4.
- **Baixa:** I8 (conformidade visual ampla — fazer após I12/I13), I12/I13 (redesenho do editor via mockup), P5.

> Observação de sequência: I12/I13 são "Baixa" em urgência mas grandes em escopo e englobam I11/I8 — recomendo tratá-los como um projeto à parte (mockup primeiro), enquanto os itens Alta/Média avançam em paralelo.

---

## Verificação (como validar depois de implementar)
- Rodar `pytest` no venv `flownc/.venv` (PySide6 6.11.1) — manter verde, zero regressões.
- Smoke manual do app: reproduzir I1 e I11 antes/depois; conferir remoção de I6; testar a tela de Verificação (I9) com um lote real procurando "M09".
- Para mudanças de persistência (P1/P2): abrir/fechar o app e confirmar que histórico/configs sobrevivem.
- `ruff` + `mypy` limpos.

## Próximo passo proposto
Este laudo é a entrega solicitada. Para execução, sugiro começar pelos itens **Crítica/Alta** que não dependem de mockup — I6 (remoção limpa), I4 (editar código), I9 (tela de Verificação reusando o core), P1 (persistir histórico) — e tratar o redesenho do editor (I11/I12/I13) como faixa separada via mockup. Cada item vira uma mudança OpenSpec individual (uma por vez), conforme o fluxo do projeto.
