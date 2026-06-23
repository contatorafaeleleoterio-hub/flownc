# PLAN — FlowNC (PLANO ÚNICO E CANÔNICO)

status: pronto · última revisão: 2026-06-23 (pipeline 2–5 concluído)

> Atualização 2026-06-23: a change `nova-proposta-painel` fechou a fase de descoberta (blueprint aprovado). A direção WSD v2.0 foi validada zona a zona com o Mestre em 23/06/2026 — wireframes (GATE 1) ✅ aprovados. Change OpenSpec `mockup-painel-wsd-v2` criada e validada (`openspec validate --strict` ✓, 4/4 artefatos); aguarda `/opsx:apply` para construir `mockups/FlowNC_painel_final_aprovado.html`.

> **ESTE É O ÚNICO PLANO.** Substitui e unifica o laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` (que fica só como laudo técnico detalhado por item) e qualquer versão anterior deste `PLAN.md`. Para executar, siga **somente este arquivo**.
>
> Contexto completo: `docs/_canonico/CONTEXTO-FLOWNC.md` (fonte de verdade). Contrato visual: `docs/_canonico/PAINEL-LOTE-WSD-v2.md` (canônico descritivo, 24 decisões + guia de interações); mockup em construção: `mockups/FlowNC_painel_final_aprovado.html` (entregável do GATE 2). Estado entre sessões: `HANDOFF.md`.

## Regra de ouro (inegociável)
Nenhuma UI nasce no app sem estar **antes no mockup aprovado** (derivado da nova proposta de painel). Divergência mockup↔app = dívida a quitar. Verificação sempre no venv `flownc/.venv` (PySide6 6.11.1): `pytest` + `mypy` + `ruff` verdes, zero regressões.

---

## Parte A — Histórico concluído (não reabrir)
- **Fase 0 — Continuidade** ✅ — plano + `CONTEXTO-FLOWNC.md` + protocolos de sessão.
- **Fase 1 — Renomear programa** ✅ (2026-06-15) — change `renomear-programa-lote` **arquivada** (core `rename_file.py`, 3ª aba, conferência/publicação em 2 fases). 203 testes verdes.
- **Fase 2 — Padronizar cartões e ações** ✅ — change `padronizar-cartoes-e-acoes` **arquivada** (botão de ação único Editar/Duplicar/Excluir; cartões read-only; lista estilo Explorer).
- **Fase 3 — Logo e identidade** ✅ — change `sincronizar-logo-identidade` **arquivada** (símbolo do rail alinhado à marca; logo no topo/rail/janela).

> O app está **funcional**: 4 telas (Lote · Editor · Códigos · Histórico), fluxo Conferir→Publicar real, gravação atômica + SHA-256 sem backup, renomear no disco, EXE portátil.

---

## Parte B — Ciclo atual: auditoria revisada (13 itens do Mestre + 5 melhorias)
Origem: laudo de auditoria de 2026-06-15, **revisado e validado contra o código real** nesta sessão. Cada afirmação foi conferida em `flownc/ui/` + `flownc/core/`.

### B.0 — Decisões desta revisão (confirmadas com o Mestre)
- **I9 — Verificação = tela "Verificador em Lote"** (antes descrita como "5ª tela no rail"). Quebra o princípio "4 lugares fixos" → atualizar mockup + nova view **e** a spec `openspec/specs/rail-navegacao-4-telas/spec.md`. **Nota (GUIA §3):** o "rail" virou **gaveta retrátil reestruturada em grupos** (Dashboard + EDIÇÃO/FERRAMENTAS/REFERÊNCIA), não mais a lista plana de 5 telas; a spec `openspec/specs/rail-navegacao-4-telas/spec.md` está desatualizada (o próprio nome "4-telas" virou impreciso) e deve refletir a gaveta por grupos.
- **I2 — bloco→biblioteca + config multi-tipo**: blocos/renomear viram itens reutilizáveis da biblioteca (tela Códigos) **e** a configuração salva passa a serializar troca + bloco + renomear (hoje só troca).

### B.1 — O que foi verificado no código (laudo confere)
- **I4** — `codigos_screen.py:212`: só `ActionButton("del")`; sem editar. `_AddCodeDialog` é reutilizável.
- **I6** — `lote_screen.py:426`: `_btn_aplicar`/`_on_aplicar_marcados`/`_refresh_aplicar`; só habilita quando alguma edição está sem programas → redundante no fluxo normal.
- **I7/I10** — `_build_prog_expand` (`lote_screen.py:198`): linha do acordeão é só `nome + "×"/"desfazer"`, sem divisória/tamanho/data, fora do padrão `ActionButton`. Edição órfã fica em limbo (cartão âmbar bloqueia o CTA, sem ação inline).
- **I9** — motor pronto: `core/verifier.py:39` `MUST_NOT_EXIST` + `scan.count_occurrences` + `matcher.find_spans` (casamento com **borda de palavra CNC**: encontra `M09` sem casar dentro de `M091`). Falta só a UI + uma **camada fina de orquestração** (chama scan→verifier→matcher e monta o relatório código×programa, sem regra de negócio nova).
- **I2/P2** — `config_store.save_config` (`config_store.py:119`) levanta erro se `tipo != "swap"`.
- **P1** — `main_window.py:53` `_historico_entries` vive só em memória; perde tudo ao fechar.

### B.2 — Correções ao laudo (erros/inconsistências resolvidas)
1. **I9 ignorava o conflito com "4 telas"** → resolvido (vira 5ª tela, com spec + mockup atualizados).
2. **Prioridade contraditória I11 (Crítica) dentro de I12/I13 (Baixa)** → separado: corrigir o bug do Localizar (pequeno, após reprodução) não fica refém do redesenho do editor (grande, mockup-pesado).
3. **I2 estava "decidir com o Mestre"** → decidido (B.0).
4. **Sequência invertida** → o laudo sugeria começar pelos itens sem mockup; a regra atual é **mockup-primeiro + aprovação antes de qualquer execução**. Roadmap reescrito com esse gate.

### B.3 — Melhorias propostas (incorporadas)
- Agrupar itens acoplados em mudanças OpenSpec coerentes (I6↔I10, I3↔I4↔I5, I2↔P2, I7↔P4, I11↔I12↔I13). Cada grupo segue "uma change por vez".
- **Reproduzir I1 e I11 com o app rodando ANTES de codar** (não corrigir às cegas).
- Extrair componente único "linha de programa" (nome + data + tamanho + ação) reusado na lista, no acordeão (I7) e na Verificação (I9) — resolve P4.
- Autocomplete (`QCompleter`) + "salvar novo código" unificado entre Editor (`CodeCombo`) e Compositor (`LibDropdown`) — resolve I3/P3, com validação de formato (P5).

### B.4 — Legenda dos itens (o que cada código I/P significa)
> Os códigos `I1–I13` (itens do Mestre) e `P1–P5` (melhorias propostas) vêm do laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` (detalhe por item lá). Resumo de uma linha de cada um, para entender as tabelas abaixo sem abrir o laudo:
> - **I1** — Editor/Inserir bloco: o aviso "estoura" (transborda) o bloco de baixo ao começar a digitar → reservar área de aviso com altura estável.
> - **I2** — Permitir salvar configuração por tipo de edição (não só troca) + validar o campo "Trocar por".
> - **I3** — Digitar código direto no input "Trocar por"/"Substituir" sem ir à tela Códigos + sugerir salvar o código novo na biblioteca.
> - **I4** — Tela Códigos: adicionar botão "Editar" por linha (hoje só exclui).
> - **I5** — Biblioteca dividida em 2 seções: Códigos simples × Blocos.
> - **I6** — Botão "Aplicar aos marcados" não tem função no fluxo normal → remover.
> - **I7** — Acordeão de programas do cartão: botão excluir fora do padrão + falta divisória, tamanho e data do arquivo.
> - **I8** — Conformidade visual: revisar se todos os elementos seguem os tokens/padrões do design system.
> - **I9** — Nova funcionalidade Verificação: varre os programas marcados conferindo se códigos saíram (multi-código, relatório código×programa, motor já existente no core).
> - **I10** — Definir a ação ao excluir o último programa de um grupo (grupo vazio = "edição órfã").
> - **I11** — Editor: a função "Localizar código" não funciona (bug a reproduzir antes de corrigir).
> - **I12** — Editor: "Localizar" + botão "Um a um" ineficiente; painel ocupa espaço demais.
> - **I13** — Redesenho geral da seção de edição (UI minimalista, áreas separadas).
> - **P1** — Histórico vive só em memória → persistir em disco (JSON), senão some ao fechar o app.
> - **P2** — `config_store` só serializa troca (swap); falta bloco e renomear (liga com I2).
> - **P3** — Sem autocomplete (`QCompleter`) nos combos de código (liga com I3).
> - **P4** — Componente "linha de programa" duplicado entre lista e acordeão → extrair um só.
> - **P5** — Validar o formato ao salvar código novo (evitar lixo na biblioteca).

---

## Parte C — Fluxo de execução (passos atômicos)

> **Como ler esta parte (atomizada em 2026-06-17 etapa 3/5; FASE 1.5 + GATE 2 re-atomizados em 2026-06-23 etapa 3/5; resiliência de FASE 2+ adicionada em 2026-06-17 etapa 4/5; resiliência de FASE 1.5 + GATE 2 + P2.0 adicionada em 2026-06-23 etapa 4/5):** cada passo tem **um verbo de ação** e **um critério de conclusão mensurável** (entre `→` no fim). Nada de inferência: o critério diz exatamente quando o passo está feito. Cada passo traz também **✔ Verificar** (como confirmar o sucesso antes de avançar) e **✖ Se falhar** (fallback ou parada segura). Passos marcados **`[CRÍTICO]`** não podem ser pulados nem feitos "às cegas": se falharem, **parar e reportar ao Mestre**, nunca improvisar. A ordem é de cima para baixo; o **🚦 GATE** é parada obrigatória. As listas C.1 (conteúdo do mockup) e C.2 (escopo de cada change) são **referência de conteúdo**, não passos.
>
> **Regra de segurança transversal:** antes de qualquer passo que altere arquivos (`apply`, edição de código, migração de config, persistência), o repositório deve estar **limpo** (`git status` sem mudanças pendentes não commitadas) — assim qualquer falha se desfaz com `git restore`/`git checkout`. Se o passo falhar e deixar o working tree sujo, o fallback padrão é **reverter (`git restore .`) e reportar**, em vez de seguir por cima de um estado quebrado.

### FASE 1 — Descoberta e Proposição do Novo Painel ✅ CONCLUÍDA (2026-06-23)
> Blueprint conceitual e aprovação de wireframes concluídos. Não reabrir.

- **C1.1** ✅ Etapas 1–6 de `PLANO-NOVA-PROPOSTA-PAINEL.md` executadas → blueprint WSD v2.0 gerado na change `nova-proposta-painel`.
- **C1.2** ✅ Wireframes conceituais aprovados zona a zona pelo Mestre em 23/06/2026 (sessão de descoberta do painel WSD v2.0; as 24 decisões estão em `docs/_canonico/PAINEL-LOTE-WSD-v2.md`).

### 🚦 GATE 1 — Aprovação Conceitual (Wireframes) ✅ APROVADO (2026-06-23)
- **G.1** ✅ Mestre aprovou a estrutura zona a zona em 23/06/2026. Resultado registrado em `docs/_canonico/PAINEL-LOTE-WSD-v2.md` (24 decisões + guia de interações).

### FASE 1.5 — Mockup de Alta Fidelidade (HTML/CSS)
> Criação da casca interativa em HTML/CSS baseada nos wireframes aprovados (GATE 1 ✅), aplicando as regras estéticas do Design System. Cada sub-passo C1.4a–e é apresentado ao Mestre antes de avançar (regra "pausar a cada finalização"). Fonte de verdade visual: `docs/_canonico/design-system.html` (abreviado "DS" nesta seção); nunca reusar CSS de mockups anteriores (`painel_nova_proposta.html` etc.). As referências "tasks X.Y–Z.Z" nesta seção apontam sempre para `openspec/changes/mockup-painel-wsd-v2/tasks.md`.

- **C1.3** ✅ Plano operacional criado como OpenSpec change `mockup-painel-wsd-v2` (`openspec/changes/mockup-painel-wsd-v2/tasks.md`, 10 grupos / 24+ tasks, `openspec validate --strict` ✓).
- **C1.4a** ← **PASSO ATUAL** Criar `mockups/FlowNC_painel_final_aprovado.html` importando apenas tokens/componentes de `docs/_canonico/design-system.html` e montar grid das 5 zonas + menu gaveta retrátil (tasks 1.1–1.3) → arquivo abre no browser sem erros; grid das 5 zonas distinguíveis no layout; menu gaveta recolhe e expande.
  - ✔ Verificar: abrir arquivo no browser; nenhum erro de console; 5 zonas visíveis (menu · editor lote topo · área de trabalho · painel direito recolhido · rodapé); menu recolhe/expande.
  - ✖ Se falhar: descartar o HTML e recomeçar importando apenas `docs/_canonico/design-system.html`; nunca copiar CSS de mockups descartados.
- **C1.4b** Construir o Editor de Lote com segmented control de 4 abas e a Área de Trabalho com fila estática (tasks 2.1–3.3) → segmented control troca campos por aba sem alterar a altura da seção; fila exibe `O2500`–`O2503` com checkboxes, modificado, tamanho e `[+ Importar]`.
  - ✔ Verificar: trocar aba não empurra elementos abaixo; checkbox-mestre "selecionar tudo" marca/desmarca todos; `[+ Importar]` visível no estado vazio e com fila.
  - ✖ Se falhar: isolar a falha em qual aba ou elemento da linha; corrigir apenas esse elemento sem reescrever os demais.
- **C1.4c** Implementar chips na linha e painel direito de G-code com slide (tasks 4.1–5.3) → clicar "Adicionar edição aos arquivos" com linha(s) marcada(s) coloca chip na linha; clicar no chip expande detalhe inline; clicar no lápis abre painel G-code deslizando da direita com realce de sintaxe por família.
  - ✔ Verificar: chip aparece só nas linhas marcadas; `.exprow-expand` abre/fecha por clique no chip; slide do painel ~150–200ms; realce G=azul `--info`, M=laranja `--accent`, X/Y/Z=verde `--ok`, F/S/T=dourado `--warn`, comentário=cinza `--tx-3` itálico.
  - ✖ Se falhar: testar cada elemento JS isoladamente; se realce falhar, checar mapeamento dos tokens `--info`/`--accent`/`--ok`/`--warn`/`--tx-3` em `docs/_canonico/design-system.html`.
- **C1.4d** Construir barra de resumo no rodapé com contagens reais, fluxo Executar (confirmação → relatório) e tela Verificação com esqueleto + stubs das demais telas (tasks 6.1–7.2) → rodapé exibe contagens derivadas da fila visível; clicar "Confirmar" abre relatório por programa (sucesso/erro); menu roteia para tela Verificação (esqueleto com estado vazio).
  - ✔ Verificar: contagens no rodapé batem com a fila (não são valores hardcoded); relatório exibe ao menos uma linha de sucesso/erro por programa; tela Verificação abre pelo menu sem erro.
  - ✖ Se falhar: verificar se as contagens derivam de JS lendo o DOM; se o relatório não aparecer, depurar o fluxo de confirmação passo a passo.
- **C1.4e `[CRÍTICO]`** Conferir os 10 estados obrigatórios, adicionar animações e verificar completude contra as 24 decisões do canônico (tasks 8.1–8.3) → os 10 estados navegáveis no HTML sem quebrar; animações ~150–200ms ease-out com corte `prefers-reduced-motion`; conferência explícita das 24 decisões de `docs/_canonico/PAINEL-LOTE-WSD-v2.md` §3 e §4 concluída.
  - ✔ Verificar: navegar pelos 10 estados sem erros (vazio · importado · sem seleção · com seleção · chip planejado · chip expandido · conflito âmbar · erro bloqueante · confirmação · relatório final); animações presentes; divergências contra as 24 decisões anotadas e sincronizadas no doc espelho.
  - ✖ Se falhar num estado isolado: corrigir aquele estado sem tocar os demais e re-verificar todos os 10 no fim. ✖ Se a divergência for estrutural (uma zona inteira faltando, fluxo principal quebrado, ou mais de 3 decisões violadas): **parar e reportar ao Mestre antes de tentar corrigir** — não ajustar a estrutura sem aval, pois pode invalidar sub-passos anteriores já aprovados.

### 🚦 GATE 2 — Aprovação Visual e de Fluxo (Mockup) pelo Mestre **`[CRÍTICO]`**
- **G.2 `[CRÍTICO]`** Obter aprovação final do Mestre sobre `mockups/FlowNC_painel_final_aprovado.html` → Mestre responde "aprovado" explicitamente; **nenhum código Python em `flownc/` antes desta aprovação**.
  - ✔ Verificar: resposta textual explícita do Mestre aprovando (task 9.2 do change `mockup-painel-wsd-v2`).
  - ✖ Se o Mestre pedir ajustes pontuais (visual, texto, estado específico): identificar qual sub-passo C1.4a–e cobre o ajuste, corrigir apenas esse trecho e reapresentar somente a parte alterada. ✖ Se o Mestre rejeitar uma zona inteira ou a direção estrutural: **parar, não ajustar sem novo alinhamento** — abrir uma sessão de redesenho antes de qualquer modificação no HTML; a change `mockup-painel-wsd-v2` permanece aberta até nova aprovação. **NÃO iniciar a FASE 2 enquanto não houver aprovação.**
- **G.2a** Arquivar a change obsoleta `mockup-redesign-lote` via `/opsx:archive mockup-redesign-lote` (ou mover manualmente para `_descarte/`) → diretório `openspec/changes/mockup-redesign-lote/` ausente em `openspec/changes/` ativo.
  - ✔ Verificar: listar `openspec/changes/` e confirmar ausência de `mockup-redesign-lote/`.
  - ✖ Se falhar no `/opsx:archive`: mover a pasta manualmente para `_descarte/` como fallback.
- **G.2b** Atualizar `PLAN.md` fazendo duas mudanças: (1) na seção GATE 2, adicionar "✅ APROVADO ([data])" ao título; (2) na seção "Arquivos críticos", substituir a linha "Contrato visual:" pelo texto exato: `Contrato visual: \`mockups/FlowNC_painel_final_aprovado.html\` (aprovado pelo Mestre em [data])` → `PLAN.md` salvo com essas duas mudanças.
  - ✔ Verificar: abrir `PLAN.md`; GATE 2 tem "✅ APROVADO" no título; linha "Contrato visual:" cita `mockups/FlowNC_painel_final_aprovado.html` sem mencionar "em construção".
  - ✖ Se falhar: editar manualmente os dois trechos (buscar por "GATE 2" e por "Contrato visual:") e salvar.
- **G.2c** Atualizar `HANDOFF.md` registrando mockup aprovado e próximo passo = FASE 2 / change C1 (`limpeza-rodape-lote`) → `HANDOFF.md` salvo com estado pós-GATE e próxima change da FASE 2 listada.
  - ✔ Verificar: `HANDOFF.md` contém "mockup aprovado" e "próxima change: limpeza-rodape-lote".
  - ✖ Se falhar: reescrever manualmente conforme template padrão.
- **G.2d** Rodar `openspec validate mockup-painel-wsd-v2 --strict` a partir da **raiz do projeto** (a mesma pasta onde está este `PLAN.md`) → comando termina com código 0 sem erros de validação.
  - ✔ Verificar: `$LASTEXITCODE` igual a 0 no PowerShell após o comando; nenhuma mensagem de erro no output.
  - ✖ Se falhar: o output indicará qual artefato está inválido (ex.: `proposal.md` faltando campo, spec sem cenário); corrigir o artefato apontado e rerodar. Se o comando não for reconhecido (erro "openspec não encontrado"), verificar se o CLI do OpenSpec está instalado na máquina — consultar `openspec/README.md` ou o Mestre.
- **G.2e** Rodar `/opsx:archive mockup-painel-wsd-v2` → pasta `openspec/changes/mockup-painel-wsd-v2/` movida para `openspec/changes/archive/`.
  - ✔ Verificar: `openspec/changes/mockup-painel-wsd-v2/` ausente; `openspec/changes/archive/mockup-painel-wsd-v2/` presente.
  - ✖ Se falhar: verificar se há specs não atualizadas citadas no archive; atualizar e rearquivar.

### FASE 2 — Execução por change OpenSpec (uma por vez, ordem C1→C8)
> Padrão de cada change Cn (4 passos atômicos): **propose → apply → verificar → archive**. Itens e escopo de cada uma estão na tabela C.2. C6 não tem mockup e não depende do mockup aprovado — pode ser executada em qualquer ordem após **P2.0** (único item sem mockup; sua execução não depende da posição de outras changes).
>
> **Contexto:** as changes C1–C8 e os itens I1–I13/P1–P5 foram escritos contra o app ATUAL. O mockup aprovado (GATE 2) pode ter mudado zonas, removido ou fundido elementos. O passo P2.0 abaixo é a barreira obrigatória antes de executar qualquer change.

- **P2.0 `[CRÍTICO]`** Revisar o escopo de cada change C1–C8 da tabela C.2 contra `mockups/FlowNC_painel_final_aprovado.html` aprovado e anotar o que mudou, sumiu ou se fundiu → tabela C.2 atualizada com escopo pós-mockup; nenhuma change marcada para execução sem ter passado por esta revisão.
  - ✔ Verificar: cada linha da tabela C.2 foi confrontada com o mockup aprovado; linhas obsoletas marcadas com ~~riscado~~ e motivo; linhas com escopo alterado atualizadas.
  - ✖ Se uma change inteira se tornar irrelevante (ex.: elemento não existe no mockup novo): marcar como obsoleta, anotar o motivo na tabela e **reportar ao Mestre** antes de eliminar — pode haver implicação de escopo que precisa de decisão. ✖ Se o escopo tiver crescido além do que a tabela C.2 original previa: criar nova proposta OpenSpec antes de iniciar o `apply`. **Não pular P2.0 com "vai dar certo" — a FASE 2 depende desta calibração.**

Para **cada** change `Cn` na ordem C1 → C2 → C3 → C4 → C5 → C6 → C7 → C8 (confirmar **repo limpo** antes de iniciar cada change):
- **Cn.a** Rodar `/opsx:propose` descrevendo o escopo da linha Cn em C.2 → pasta `openspec/changes/<nome-da-change>/` criada com `proposal.md` + `tasks.md`.
  - ✔ Verificar: pasta criada com os dois arquivos; `tasks.md` cobre o escopo da linha Cn em C.2.
  - ✖ Se falhar: refinar a descrição e rodar `/opsx:propose` de novo; não seguir para o `apply` sem proposta válida.
- **Cn.b** Rodar `/opsx:apply` na change → todas as tasks de `tasks.md` marcadas `[x]`.
  - ✔ Verificar: nenhuma task `[ ]` restante.
  - ✖ Se falhar: se uma task quebrar o código, **parar nessa task**, reverter o que ela tocou (`git restore`) e reportar — não pular para a próxima task nem "improvisar" a implementação.
- **Cn.c `[CRÍTICO]`** Rodar `pytest` + `ruff` + `mypy` no venv `flownc/.venv` → 3 comandos terminam com código 0, zero regressões.
  - ✔ Verificar: os 3 comandos saem com código 0; nº de testes ≥ ao da change anterior (sem testes sumindo).
  - ✖ Se falhar: **não arquivar a change**. Corrigir até verde; se a regressão não for trivial, reverter a change inteira (`git restore .`) e reabrir o `apply`. Esta é a barreira de qualidade — nunca avançar para `Cn.d` com vermelho.
- **Cn.d** Rodar `/opsx:archive` na change → pasta movida para `openspec/changes/archive/`.
  - ✔ Verificar: pasta em `openspec/changes/archive/`; specs vivas afetadas atualizadas (D.2).
  - ✖ Se falhar: se o archive reclamar de specs desatualizadas, atualizar a spec citada e rearquivar; só então sincronizar docs (D.3).

Passos específicos a executar **dentro** do `apply` de cada change (critério extra de conclusão + resiliência):
- **C1 (`limpeza-rodape-lote`)** — Remover `_btn_aplicar`/`_on_aplicar_marcados`/`_refresh_aplicar` e adicionar 2 ações inline ao aviso órfão → grep por `_btn_aplicar` em `lote_screen.py` retorna 0 ocorrências.
  - ✔ Verificar: grep `_btn_aplicar` = 0; os 2 botões inline funcionam no aviso órfão. ✖ Se falhar: reverter `lote_screen.py` e refazer; risco baixo.
- **C2 (`biblioteca-codigos-e-blocos`)** — Dividir biblioteca por `tem_bloco`, adicionar `ActionButton("edit")` e combo editável com `QCompleter` → `codigos_screen.py` tem 2 seções e botão edit por linha.
  - ✔ Verificar: 2 seções visíveis; botão edit abre `_AddCodeDialog` pré-preenchido. ✖ Se falhar: reverter `codigos_screen.py`; conferir que `library.json` não foi corrompido (mesmo formato, sem migração).
- **C3 (`config-edicao-multitipo`) `[CRÍTICO]`** — Fazer `config_store` serializar swap + bloco + renomear com `schema_version` e migrar config antigo → salvar config de tipo `bloco` não levanta erro.
  - ✔ Verificar: salvar/abrir config dos 3 tipos sem erro; **abrir um config antigo (só swap) ainda funciona** (migração leve OK). ✖ Se falhar: **risco de dados** — fazer backup dos `.json` de config antes de mexer; se a migração corromper, restaurar o backup e parar. Não sobrescrever config antigo sem teste de leitura passando.
- **C4 (`linha-de-programa-unica`)** — Extrair componente único de linha (base `program_list_v4._FileRow`) usado em lista, acordeão e Verificação → um único componente referenciado nos 3 lugares.
  - ✔ Verificar: um só componente importado nos 3 lugares; lista/acordeão/Verificação renderizam igual a antes. ✖ Se falhar: reverter e refatorar em passos menores (um consumidor por vez).
- **C5 (`tela-verificacao`) `[CRÍTICO]`** — Criar `ui/screens/verificacao_screen.py`, registrar `VERIFICACAO` em `rail.py`, ligar no `main_window` e atualizar a spec `rail-navegacao-4-telas` → tela abre pelo menu e procura "M09" num lote.
  - ✔ Verificar: tela abre pelo menu; busca real por "M09" devolve relatório código×programa; spec atualizada. ✖ Se falhar: reusar `scan`/`verifier`/`matcher` existentes (não reescrever motor); se o registro no `rail.py`/`main_window` quebrar a navegação, reverter e religar a tela isoladamente antes de tentar a busca.
- **C6 (`persistir-historico`)** — Persistir `_historico_entries` em JSON (`json_store`) e carregar no início → fechar e reabrir o app mantém o histórico.
  - ✔ Verificar: fechar e reabrir mantém o histórico; arquivo JSON válido em disco. ✖ Se falhar: se o JSON corromper na leitura, o app deve **degradar para histórico vazio** (não travar na abertura); reverter se a inicialização quebrar.
- **C7 (`editor-busca-substituir`) `[CRÍTICO]`** — Reproduzir I11/I1 com o app rodando ANTES de codar, redesenhar o editor e reposicionar `EdSave` → bug Localizar reproduzido e depois não reproduz; aviso não transborda.
  - ✔ Verificar: o bug I11/I1 reproduz ANTES da correção e **não reproduz depois**; aviso com altura fixa não transborda. ✖ Se falhar: **se não conseguir reproduzir o bug primeiro, NÃO corrigir às cegas** — reportar ao Mestre. Change pesada: reverter por inteiro se o redesenho regredir os testes.
- **C8 (`conformidade-visual`)** — Varrer `QPushButton`/`QLabel` divergentes e padronizar com tokens/`ActionButton` → grep não acha estilos inline fora do design system. Executar **depois de C7**.
  - ✔ Verificar: grep por estilos inline fora dos tokens = 0; visual inalterado. ✖ Se falhar: reverter e padronizar por arquivo, conferindo cada tela no app após cada lote de mudanças.

### C.1 — Conteúdo a aparecer no mockup (referência da FASE 1)
- **Menu (gaveta por grupos — GUIA §3):** incluir "Verificador em Lote" + nova view de Verificação (antes descrito como "5º item do rail").
- **Códigos:** duas seções (Códigos simples × Blocos, por `tem_bloco`); botão **Editar** por linha (diálogo pré-preenchido); input de código **editável com autocomplete** + ação "Salvar 'XXX' na biblioteca?".
- **Lote:** remover "Aplicar aos marcados"; acordeão com **nome + Modificado + Tamanho + lixeira (`del`) + divisória 1px**; aviso de edição órfã com **2 botões inline**: "Atribuir marcados" e "Remover edição".
- **Editor:** **barra única de busca/substituição compacta** (campo + contador `n/N` de "ocorrência atual / total" + setas anterior/próxima + botões "Substituir"/"Substituir todos"); remover o botão "Um a um" (vira um modo dessa barra); "Inserir bloco" em **área separada**; **reservar a área de aviso** (altura fixa mesmo vazia + quebra de linha `wordWrap`) → resolve I1. **Mover o botão `Salvar` para uma barra própria colada acima da caixa de edição, alinhado à esquerda** (ajusta apenas o Salvar dentro do bloco já marcado no HTML do mockup como "Mudança v4/2"; os botões `Salvar como…` / ↶ desfazer / ↷ refazer continuam no cabeçalho — refino do resto adiado).
- **Verificação (nova view):** escopo = programas marcados; **chips de códigos a checar** (multi); **relatório código × programa** (presente/ausente/quantidade); export adiado.

### C.2 — Escopo de cada change da FASE 2 (referência)
| # | Change | Itens | Mockup? | Núcleo |
|---|--------|-------|---------|--------|
| C1 | `limpeza-rodape-lote` | I6 + I10 | sim | remover `_btn_aplicar`/`_on_aplicar_marcados`/`_refresh_aplicar`; aviso órfão com 2 ações inline em `_EdicaoCard`/`_refresh_cta` |
| C2 | `biblioteca-codigos-e-blocos` | I5 + I4 + I3 (+P3,P5) | sim | 2 seções por `tem_bloco`; `ActionButton("edit")` reusando `_AddCodeDialog`; combo editável + `QCompleter` + "salvar novo" via `library_store.save_library`; mesmo `library.json` (sem migração) |
| C3 | `config-edicao-multitipo` | I2 + P2 | sim | `config_store` passa a serializar os 3 tipos — troca (`swap`), inserir bloco e renomear — com campo `schema_version`; **migração leve** = ao abrir um arquivo de config antigo (só troca), converter para o formato novo sem quebrar; botão "salvar este modelo" dentro de cada aba; bloco vira item da biblioteca |
| C4 | `linha-de-programa-unica` | I7 + P4 | sim | extrair componente único de linha (base `program_list_v4._FileRow`) usado na lista, no acordeão e na Verificação; `stat()` por arquivo |
| C5 | `tela-verificacao` | I9 | sim | nova tela `ui/screens/verificacao_screen.py` reusando `scan`/`verifier`/`matcher`/`file_handler`; registrar a nova tela no índice de navegação (constante `VERIFICACAO` em `rail.py`) + ligá-la no `main_window` + atualizar a spec `rail-navegacao-4-telas` |
| C6 | `persistir-historico` | P1 | **não** | persistir `_historico_entries` em JSON (padrão `json_store`); carregar no início; **único item sem mockup** |
| C7 | `editor-busca-substituir` | I11 + I12 + I13 + I1 (+parte I8) | sim (pesado) | redesenho do editor conforme mockup; **reproduzir I11/I1 com o app rodando antes de codar**; revisar `_MAX_LINES_HIGHLIGHT` (limite de linhas com realce) e o contraste do `OccurrenceHighlighter` (realce das ocorrências encontradas); **reposicionar o elemento `EdSave` (botão Salvar) do cabeçalho `head` para uma barra própria colada acima do elemento `editor`, alinhado à esquerda** — `EdSave`/`head`/`editor` são os IDs desses elementos no mockup/QSS |
| C8 | `conformidade-visual` | I8 | leve | varrer `QPushButton`/`QLabel` divergentes → tokens/`ActionButton`; **depois de C7** |

### FASE 3 — Verificação final e fecho
- **F3.1 `[CRÍTICO]`** Rodar `pytest` no venv `flownc/.venv` → termina com código 0, zero regressões.
  - ✔ Verificar: código 0; nº de testes ≥ histórico (146+). ✖ Se falhar: não declarar pronto; identificar a change culpada (bisect por archive) e corrigir antes de fechar.
- **F3.2** Rodar `ruff` no venv → termina com código 0 (sem erros).
  - ✔ Verificar: código 0. ✖ Se falhar: rodar `ruff --fix` para o trivial; o resto corrigir à mão.
- **F3.3** Rodar `mypy` no app no venv → termina com código 0 no escopo do app.
  - ✔ Verificar: código 0 no escopo do app. ✖ Se falhar: corrigir tipos; se for limitação conhecida de stub, anotar e reportar (não suprimir em massa).
- **F3.4** Fazer smoke do C1 → "Aplicar aos marcados" não aparece na tela Lote do app.
  - ✔ Verificar: abrir o app e confirmar ausência do botão. ✖ Se falhar: reabrir C1 (a remoção não chegou ao app).
- **F3.5** Fazer smoke do C2 → biblioteca mostra 2 seções e o botão Editar abre o diálogo pré-preenchido.
  - ✔ Verificar: 2 seções + Editar pré-preenchido no app. ✖ Se falhar: reabrir C2.
- **F3.6** Fazer smoke do C5 → Verificação procurando "M09" num lote real devolve o relatório código×programa.
  - ✔ Verificar: relatório correto num lote real. ✖ Se falhar: reabrir C5; conferir reuso de `scan`/`verifier`/`matcher`.
- **F3.7** Fazer smoke do C6 → fechar e reabrir o app mantém o histórico.
  - ✔ Verificar: histórico persiste após reabrir. ✖ Se falhar: reabrir C6; checar caminho/escrita do JSON.
- **F3.8** Fazer smoke do C7 → o bug I1/I11 reproduzido antes não reproduz depois.
  - ✔ Verificar: o cenário que reproduzia o bug não reproduz mais. ✖ Se falhar: reabrir C7 (correção incompleta).
- **F3.9** Sincronizar `docs/_canonico/CONTEXTO-FLOWNC.md` e `HANDOFF.md` com o estado final → ambos refletem as changes arquivadas.
  - ✔ Verificar: os dois docs citam todas as changes C1–C8 arquivadas. ✖ Se falhar: completar a sincronia antes de encerrar a sessão.

---

## Parte D — Critérios transversais (valem para todo passo)
- **D.1** Toda verificação roda no venv `flownc/.venv` (PySide6 6.11.1) → `pytest` + `ruff` + `mypy` verdes, zero regressões. **Comandos exatos (rodar a partir da pasta `flownc/`, onde está o `pyproject.toml`):**
  - testes: `.venv\Scripts\python.exe -m pytest`
  - lint: `.venv\Scripts\python.exe -m ruff check .`
  - tipos: `.venv\Scripts\python.exe -m mypy` (o alvo já vem do `pyproject.toml` → `[tool.mypy] files = ["core"]`; não passar caminho à mão)
  - "código 0" = o comando termina sem erro (no PowerShell, `$LASTEXITCODE` igual a 0 logo após rodar).
- **D.2** Toda change termina com `/opsx:archive` → pasta em `openspec/changes/archive/` e specs vivas afetadas atualizadas.
- **D.3** Todo fecho de change sincroniza `docs/_canonico/CONTEXTO-FLOWNC.md` + `HANDOFF.md` → os dois citam a change recém-arquivada.
- **D.4 (resiliência)** Antes de todo passo que escreve arquivos, repo deve estar limpo; fallback padrão em qualquer falha que suje o working tree = **reverter (`git restore .`) e reportar**, nunca seguir por cima de estado quebrado.
- **D.5 (resiliência)** Passos **`[CRÍTICO]`** (C1.4e, G.2, P2.0, todos os `Cn.c`, C3, C5, C7, F3.1) são paradas obrigatórias: se falharem, **parar e reportar ao Mestre** — proibido pular ou improvisar. (G.1 já concluído ✅)

## Arquivos críticos
- Contrato visual: `docs/_canonico/PAINEL-LOTE-WSD-v2.md` (canônico descritivo, 24 decisões); mockup em construção: `mockups/FlowNC_painel_final_aprovado.html` (torna-se contrato oficial após GATE 2).
- UI: `flownc/ui/screens/{lote_screen,codigos_screen,editor_panel,historico_screen}.py`, `flownc/ui/components/{compositor_v4,program_list_v4,code_combo,rail}.py`, `flownc/ui/{main_window.py,style.qss}`.
- Núcleo (reuso, não duplicar): `flownc/core/{verifier,scan,matcher,file_handler,config_store,library_store,json_store}.py`.
- Specs: `openspec/specs/{rail-navegacao-4-telas,tela-codigos-biblioteca,tela-lote-layout,editor-de-arquivo}/spec.md`.

## Próximo passo (retomar a sessão por aqui)
Rodar `/opsx:apply mockup-painel-wsd-v2` — começar pela task 1.1 (criar `mockups/FlowNC_painel_final_aprovado.html` importando apenas tokens/componentes de `docs/_canonico/design-system.html`). Apresentar ao Mestre parte a parte (regra "pausar a cada finalização") e aguardar GATE 2 antes de qualquer código em `flownc/`.
