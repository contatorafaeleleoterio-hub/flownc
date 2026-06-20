# CONTEXTO-FLOWNC — Fonte de verdade única (ler isto primeiro)

**Versão: 1.4.4** · Última consolidação: 2026-06-20

> **Para a IA/agente:** ao iniciar uma sessão, leia **apenas** este arquivo + `HANDOFF.md` (e o `CLAUDE.md`, que é automático). Não varra o projeto. Só abra outros arquivos quando a tarefa específica exigir. Este documento concentra tudo que foi decidido — mantê-lo enxuto e atualizado a cada "fim de sessão".
>
> **Regra de versionamento (obrigatória):** a cada mudança neste documento, suba a **Versão** (MAJOR.MINOR.PATCH — ver `docs/GUIA-INTERACOES.md` §"Regra de versionamento"), atualize a data e registre no histórico abaixo.

### Histórico de versões
| Versão | Data | Mudança |
|--------|------|---------|
| 1.4.4 | 2026-06-20 | Criado `docs/PLANO-NOVA-PROPOSTA-PAINEL.md`: plano de descoberta para redesenhar a interação do painel antes de um novo mockup; a ordem `configurar→selecionar→executar` passa a ser hipótese reavaliável nesta frente. |
| 1.4.3 | 2026-06-20 | DS aprovado: demos antigas da área App reconciliadas com ícones funcionais **nomeados e monocromáticos**; `scrollTo` normalizado (`auto`), ação `.linkbtn` no combo e `.clear` renomeada para `.brand-clearspace`. |
| 1.4.2 | 2026-06-20 | DS componentes: `mockups/design-system.html` ampliado com listas/cartões, feedback/estados de tela, editor/utilitários e ícones/acessibilidade; régua corrigida com 40px; top bar/menu refinados. Regra reforçada: **HTML do DS = contrato absoluto; `.md` só espelha**. |
| 1.4.1 | 2026-06-20 | DS componentes: B4 Navegação adicionado (gaveta retrátil, top bar, abas sublinhado, menu de contexto). Decisão fechada: radio/checkbox marcados = laranja no DS (app = dívida de sincronia). |
| 1.4.0 | 2026-06-19 | Auditoria multi-lente do `mockups/design-system.html` (~50 achados). Mestre decidiu: revisar a PALETA INTEIRA (harmonia de cores + acessibilidade, alinhada à logo) e escopo TOTAL (catalogar componentes reais do app). Etapa 1/4 implementada: nova paleta claro/escuro + correção de bugs/tokens. Ver §1.2. |
| 1.3.0 | 2026-06-17 | Sessão de revisão do painel + construção do mockup novo `mockups/painel_redesign_lote.html`. GUIA→v1.8.0: renome "Edições em Lote", gaveta (toggle no rodapé, sem hover, não fecha ao navegar, 160ms+reduced-motion), barra 33/66/100, empilhar "+" em 3 abas, exemplo de prefixo, desmarcar sem rolar+feedback. |
| 1.2.0 | 2026-06-17 | Consolidada §1.1 com as decisões de interação da sessão (menu, multi-pares, remover-endereço, conflito revisado, slide+prévia, salvar por aba). |
| 1.1.0 | 2026-06-17 | Adotada regra de versionamento; sessão de revisão de painel/interações + reestruturação do menu (ver `GUIA-INTERACOES.md` 1.2.0). |
| 1.0.0 | 2026-06-15 | Consolidação inicial da fonte de verdade. |

## 1. Objetivo e estado atual
FlowNC: app desktop Windows (PySide6) para **substituição/edição em lote** de programas CNC (G-code), com gravação segura. O app já é **funcional** (4 telas, fluxo Conferir→Publicar real, gravação atômica). As fases de finalização **Renomear programa**, **padronizar cartões/ações** e **logo/identidade** já estão **concluídas e arquivadas**. O ciclo atual é a **auditoria revisada** (13 itens do Mestre + 5 melhorias) — plano único e canônico em **`PLAN.md` (raiz)**; o laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` é só referência detalhada. Regra do ciclo: **mockup primeiro + aprovação antes de qualquer código** (FASE 1 = atualizar o mockup; depois 8 changes OpenSpec C1–C8).

**Frente de descoberta paralela (2026-06-20):** antes de criar uma **nova proposta de interação do painel**, existe agora um plano dedicado em **`docs/PLANO-NOVA-PROPOSTA-PAINEL.md`**. Essa frente é **anterior ao mockup** e serve para reavaliar a arquitetura de interação com base em tarefa real, risco operacional e wireflow; nesta frente, a ordem `configurar→selecionar→executar` deve ser tratada como **hipótese redesenhável**, não como âncora fixa.

## 1.1 Decisões de interação 2026-06-17 (fonte de detalhe: `docs/GUIA-INTERACOES.md` v1.8.0)
Sessão fechou as interações antes de refazer o mockup. Pontos duradouros:
- **Menu reestruturado** em grupos (EDIÇÃO/FERRAMENTAS/REFERÊNCIA) + Dashboard. Renomes: Lote→**Edições em Lote**, Editor→**Editor 2D**, Verificar→**Verificador em Lote**. Códigos e Histórico saem do menu → acessos dentro de Edições em Lote.
- **Gaveta (v1.8.0):** toggle no **rodapé** (não topo), **sem hover**, **não fecha ao navegar** (sidebar persistente, padrão desktop), animação **160ms** + `prefers-reduced-motion`. **Barra de progresso 33/66/100** (sem marco "selecionar pasta" — pasta vem pré-configurada). **Empilhar "+"** também em Inserir bloco e Remover código (Renomear não). **Renomear** com exemplo ao vivo do prefixo. **Adicionar ao lote** desmarca os programas **sem rolar a lista** + feedback (toast + flash).
- **Mockup novo:** `mockups/painel_redesign_lote.html` (Edições em Lote alta fidelidade + Editor 2D c/ faixa de arquivos + Verificador + stubs). Construído puxando logo/cores/ícones do CONTRATO `painel_final_aprovado.html` — sem emoji colorido (só glifos monocromáticos ✎ ⧉ ✕ ↶ ↷ + ⚠). Aguardando GATE (G.1). **Duas bibliotecas independentes**: Códigos de edição (reuso/autocomplete) × Biblioteca de Código ISO (referência). Atividade: `docs/impl/I9`.
- **Compositor**: 4 abas (Trocar código · Inserir bloco · Renomear · **Remover código**). Trocar código aceita **multi-pares** (vários De→Para p/ os mesmos programas) → 1 cartão agrupado. **Remover código** remove palavra de endereço (S→S2000, letra+valor) com aviso por programa. **Salvar/Abrir migrou para CADA aba** (Salvar troca/bloco/renomeio/remoção); saiu do cabeçalho. Botão "Adicionar alterações ao lote" deve ficar perto dos inputs.
- **Stepper numerado descartado** → barra de progresso sutil.
- **Conflito revisado**: escopo por PROGRAMA. Mesma origem→destinos diferentes em programas diferentes **não é conflito** (era falso-positivo). Conflito real só quando mesma origem→destinos diferentes no mesmo arquivo; bloqueio só em nome repetido/colisão.
- **Editor 2D**: abrir pelo Lote usa **slide lateral** ("mesmo ambiente"), botão vira "Voltar", estado do Lote preservado. Lista de Programas: botão da linha "Editor 2D" + **prévia em hover** das 15 primeiras linhas.
- **Versionamento obrigatório** nos docs vivos (MAJOR.MINOR.PATCH + histórico).
- **I10 favicon** (só o elemento gráfico da logo, fonte oficial) = acabamento, ⏸️ para o final.

## 1.2 Design System — auditoria + refino da paleta (2026-06-19)
Contrato de design do produto = `mockups/design-system.html` (catálogo com 4 áreas: App claro/escuro, Vendas, Marca). Auditoria multi-lente (6 lentes, ~50 achados) encontrou: bugs (copiar-HEX fingindo sucesso em `file://`, `.swatch` 2×, mapeamento das abas frágil), tokens declarados-e-órfãos (`--sp-2`, `--surface-2`, `--code-bg`), contraste reprovando AA (texto `--tx-3` e **branco sobre laranja**), zero foco de teclado, e ausência de toda a camada de feedback (modal/scrim, carregando, salvando, toast só de sucesso).
- **Decisões do Mestre:** (1) **revisar a paleta inteira** com teoria de cores/harmonia, alinhada à logo + acessível; (2) **escopo total** — catalogar e unificar os componentes reais do app.
- **Nova paleta (Etapa 1 já aplicada):** par complementar **azul=estrutura ↔ laranja=ação** mantido. **Ação = laranja da marca** (`#E85D04` claro / `#F26511` escuro) MAS com **texto/ícone escuro `--on-accent #21130A`** (quase-preto quente) — vibrante E legível (≥4.9:1); **branco sobre laranja foi descartado** (reprovava ~3.3:1). Neutros = cinza-ardósia frio (mesmo matiz do azul). **Foco = anel azul** (estado de sistema, separa da ação laranja). Semânticos com 4 matizes distintos: verde, **dourado** (atenção, afastado do laranja), **vermelho puro** (erro), azul (info). Tokens novos: `--on-accent/--on-sec/--on-err`, `--info(+bg/bd)`, `--scrim`, `--shadow-2` (elevação modal por tema), `--code-bg` ligado, `--surface-2` real, movimento `--t-fast/--t/--t-slow`, `--brand-bg-dark #0A0E1A`.
- **Plano do refino do DS = 4 etapas, com pausa em cada:** 1) paleta+bugs (FEITO) · 2) acessibilidade (foco real, hit-area, aria, sistema de ícones no lugar dos glifos) · 3) camada de feedback (pop-up/carregando/salvando/toast-variantes/banner/vazio/skeleton) · 4) componentes do app (modal, dropdown pesquisável aberto, abas unificadas, cartão de alteração, editor, drop zone, tabela, scrollbar, tooltip, chip removível).
- **Docs do DS (2026-06-20):** `docs/DESIGN-SYSTEM.md` = referência escrita do contrato (tokens/fundações/botões/componentes/marca) + **§3.1 Regra de proporção** (nunca dimensionar no olho/%; usar medida já padronizada — campo 190px largura / 40px altura, não esticam; painel é largura cheia). `docs/MAPA-ELEMENTOS.md` = **espelho fiel do HTML** (Parte 1 = no HTML; Parte 2 = falta adicionar). Regra: **o HTML `design-system.html` é a fonte da verdade e não muda sem ordem do Mestre**; o mapa é reconciliado a partir dele.
- **Execução da adição de componentes (2026-06-20):** o Mestre conduz **por blocos, com gate**. Antes de adicionar, o escopo da Parte 2 do mapa foi **podado contra o app real** (`flownc/ui`+`core`+`PLAN.md`): **28 componentes que o FlowNC usa** entram; **17 sem uso** foram para "Avaliado e descartado" no mapa. O contrato `mockups/design-system.html` foi ampliado com **B1 Botões**, **B2 Campos**, **B3 Seleção**, **B4 Navegação** e, nesta sessão, com os blocos visuais **Listas/cartões**, **Feedback/estados de tela**, **Editor/utilitários visuais** e **Ícones/acessibilidade visual**. A régua de fundações foi corrigida para incluir **40px**; a `.topbar` e o item destrutivo do `.ctx` receberam refino visual após revisão manual. **Decisão fechada:** radio/checkbox marcados = **laranja** no DS (regra laranja=seleção); app usa verde/slate → dívida de sincronia. **Regra reforçada:** no DS, **o HTML é o contrato absoluto** e `MAPA-ELEMENTOS.md`/`DESIGN-SYSTEM.md` são derivados. **Cuidado registrado:** classe nova em HTML monolítico pode colidir (ex.: `.clear`) → grep o nome antes; usar nomes específicos.
- **Fechamento do contrato (2026-06-20):** a limpeza final da área App removeu os glifos legados das demos antigas e alinhou o catálogo inteiro ao sistema aprovado de **ícones funcionais nomeados e monocromáticos** (ex.: `ED`, `EX`, `LT`, `CD`, `HS`, `CF`, `SV`, `FC`, `SR`, `CL`). Também ficaram fechados: `scrollTo(..., behavior:'auto')`, ação semântica `.linkbtn` no combo vazio e renome de `.clear` para `.brand-clearspace`. O Mestre aprovou o DS final.
- **Dívida de sincronia:** a paleta do app (`flownc/ui/theme.py` + `style.qss`) ainda usa a cor antiga (`#EC5A12` etc.); só portar DEPOIS que o DS fechar (regra MOCKUP PRIMEIRO). Backup do catálogo pré-refino: `Desktop\FlowNC_design-system_ORIGINAL_2026-06-19.html`.
- Várias **dívidas de sincronia** mockup/app anotadas no guia (3→4 abas, marcação de conflito global→por arquivo, etc.).

## 2. Arquitetura mínima (onde fica o quê)
- `flownc/core/` — lógica estável: `inplace_save.py` (gravação atômica + SHA-256, sem backup), `matcher.py` (borda CNC: `M8` ≠ `M80`), `library_store.py`, `settings_store.py`, `file_handler.py`.
- `flownc/ui/` — interface: `main_window.py` (maestro: topo + rail + `QStackedWidget` de 4 telas), `theme.py` + `style.qss` (paleta), `icons.py` (ícones desenhados via QPainter), `editor_panel.py` (motor de edição), `lote_scan.py` (varredura em cadeia).
  - `components/`: `rail.py`, `top_bar.py`, `compositor_v4.py`, `program_list_v4.py`, `code_combo.py`.
  - `screens/`: `lote_screen.py`, `editor_screen.py`, `codigos_screen.py`, `historico_screen.py`.
  - `modals/`: `conferencia_modal.py`, `publicacao_modal.py`.
- **Mockup contrato:** `mockups/painel_final_aprovado.html` (renomeado de `painel-final.v4.html`).
- `openspec/` — fluxo spec-driven (propose→apply→archive). Change ativa: `renomear-programa-lote`.
- Verificação: venv `flownc/.venv` (PySide6 6.11.1) — `pytest`, `mypy`, `ruff`.

## 3. Decisões tomadas (firmes)
- **Renomear programa** (novo 3º tipo de edição, ao lado de Inserir bloco): muda o **nome do arquivo no disco** (extensão preservada; conteúdo intocado); **1 programa por vez**; formato **personalizado** (prefixo + nº inicial); ao adicionar, o número **incrementa sozinho** e o programa **sai da seleção**; pode-se digitar qualquer nome; **nomes repetidos** são bloqueados (conflito) e travam a publicação. Core novo: `flownc/core/rename_file.py` (renomeação segura, duas fases p/ troca circular).
- **Cartões do lote uniformes**: todos os tipos (trocar/inserir/renomear) viram **resumo read-only** + escopo visível + barra de ações padrão. **Fim da edição inline do swap** — editar sempre reabre no compositor com **feedback visual de "editando"** (banner + cartão destacado + botão "Atualizar").
- **Botão de ação único (ícone + texto)**: **Editar / Duplicar / Excluir** (Excluir = perigo/lixeira), o mesmo componente em cartões, lista de Programas e biblioteca.
- **Lista de Programas**: "Abrir" → **"Editar"**; **sem botão "Excluir"** (removido para ganhar espaço); colunas estilo **Windows Explorer (Detalhes)** — Nome (esq, flexível), Modificado (esq, fixo), Tamanho (dir, fixo).
- **Editor**: **manter** a vigia de alteração externa (banner "alterado fora do FlowNC" + recarregar) — e refleti-la no mockup.
- **Logo**: wordmark novo (Flow azul + NC laranja). Símbolo do **rail** deve ser alinhado à marca (motivo "linhas flow"). Mockup deve mostrar a logo real.
- **MOCKUP PRIMEIRO**: toda mudança de UI nasce no mockup `painel_final_aprovado.html` e só depois vai ao app.
- **Verificação de código (I9) = 5ª tela no rail** ("Verificar"): seção independente que varre os programas marcados conferindo se um/vários códigos saíram (relatório código×programa). Reusa o motor que **já existe** no core (`verifier.MUST_NOT_EXIST` + `scan` + `matcher`); só falta UI. Quebra o "4 lugares fixos" → atualizar a spec `rail-navegacao-4-telas` (vira 5 telas).
- **Salvar edição (I2) = bloco→biblioteca + config multi-tipo**: blocos/renomear viram itens reutilizáveis da biblioteca (tela Códigos) **e** a configuração salva passa a serializar troca + bloco + renomear (hoje `config_store` só salva troca/swap).

## 3.1 Redesign da tela Lote (2026-06-16) — painel aprovado; proposta OpenSpec criada; próximo = /opsx:apply
Ciclo novo de UX (operador se perde). Análise completa, decisões, melhorias, riscos e checklist de fidelidade em **`docs/PROPOSTA-REDESIGN-LOTE.md`** (canônico). O painel da tela Lote foi descrito e **aprovado parte a parte** com o Mestre (7 partes, de cima para baixo). Decisões firmes:
- **Topo:** faixa escura **só com a logo** (sem botão "i"). Os botões **Abrir/Salvar configuração** ficam **dentro de cada aba** do compositor (nome por tipo — GUIA §5.2), não no cabeçalho da seção.
- **Menu = GAVETA estilo chat** reestruturada em **grupos** (ver linha "Menu reestruturado" acima e GUIA §3): fechada **some por completo** (nem ícones); só uma **seta** no topo abre/fecha; aberta mostra **Dashboard + EDIÇÃO/FERRAMENTAS/REFERÊNCIA**, item ativo com barra laranja; fechada, o conteúdo ocupa a largura toda. (Supersede a antiga lista de "5 telas Lote·Editor·Códigos·Histórico·Verificar" e o "PUSH/84px"; gaveta retrátil é função nova fora do PLAN.md.)
- **Barra de progresso sutil:** ~4 px no topo do painel Lote, slate preenchendo em laranja com seta na ponta, **sem números nem rótulos**, só na tela Lote, read-only. Substitui o stepper 1-2-3 (GUIA §5.1).
- **Layout:** duas colunas com **divisória móvel (splitter)**; esquerda (Compositor+Receita) **maior e em foco**; direita (Programas) **dinâmica/ajustável**; posição lembrada. Substitui a proporção fixa.
- **Compositor (esq.):** **4 abas** — Substituir código · Inserir bloco · Renomear programa · **Remover código** (aba nova; a "Retirar" tinha sido removida do plano, o Mestre reintroduziu como "Remover código"); campos de código **aceitam valor digitado fora da biblioteca** (autocomplete só sugere); botão **"Adicionar alteração"** (renomeado de "Adicionar ao lote").
- **Receita (esq.):** cartões read-only (Editar/Duplicar/Excluir) + acordeão de programas; alteração **órfã** em amarelo com 2 botões inline (Atribuir marcados / Remover alteração) e que **bloqueia** o executar.
- **Programas (dir.):** seleção por **CAIXINHA** (marcado = escopo; "lote ativo" = só contador). Painel = **espelho ao vivo da pasta configurada** (abre direto, atualiza sozinho via file watcher); **busca no cabeçalho**, **navegação por digitação** (estilo Explorer), **destaque do painel em foco**, **atalhos rápidos**, **"voltar ao topo"**.
- **Rodapé:** contador de escopo + botão **"Executar alteração"** (laranja; renomeado de "Conferir lote") que abre a **janela de revisão** (contagem real) e só então grava; mostra o motivo quando desabilitado.

**Escopo NOVO além de C1–C8** (acrescentar ao PLAN.md depois do GATE): gaveta retrátil, espelho ao vivo + busca/digitação/foco/voltar-ao-topo, divisória móvel. **Mockup primeiro:** nasce no shell do `painel_final_aprovado.html` (5 telas; descartar 100% do visual de `novo_lote_UX.html`, aproveitar só o fluxo); o redesign **absorve** C1–C8, não os substitui.

**Refino UX + proposta (2026-06-16):** doc revisado (terminologia, contradições, lacunas) e change OpenSpec **`mockup-redesign-lote`** criada (FASE 1 formal; `specs/mockup-redesign-lote/spec.md` = 16 requisitos = contrato/critério do GATE; `openspec validate --strict` OK). 4 decisões fechadas com o Mestre: vocabulário único **"alteração"**; painel de Programas **sem "+ Adicionar"** (o espelho cobre); **barreira antes de gravar** = botão destacado + clique deliberado; aba **"Remover código"** = troca-por-vazio mantendo a linha. Lacunas/melhorias UX completas em `docs/PROPOSTA-REDESIGN-LOTE.md` §11. **Próximo passo:** `/opsx:apply` → construir o mockup das 5 telas (Lote alta fidelidade), parte a parte até o GATE.

## 4. Padrões de interface
- Paleta: **azul = marca**, **laranja `#E85D04` = ação** (CTA/acento). Tokens em `flownc/ui/theme.py`.
- Cartão de edição: `[NN] resumo … [escopo "N programas ▾"] [Editar][Duplicar][Excluir]`.
- Lista/colunas: padrão Explorer (larguras definidas, sem amontoar).
- Feedback de edição: banner laranja no compositor + destaque no cartão + botão "Atualizar".

## 5. Comportamentos a manter (não regredir)
- Gravação **atômica + dupla SHA-256, sem backup** no app (decisão consciente; a fonte de verdade é o PC do programador).
- **Números honestos**: contagem real só no **Conferir** (varredura em cadeia, mesma ordem da publicação).
- **Borda CNC** no matcher.
- Vigia de alteração externa no Editor.

## 6. O que NÃO fazer
- Não alterar o **conteúdo** do programa ao renomear (só o nome do arquivo).
- Não reintroduzir edição **inline** do swap no cartão.
- Não criar backup no app.
- Não sobrescrever arquivo existente ao renomear (bloquear/avisar).
- Não tocar `_descarte/` nem changes **arquivadas**; não mencionar versões antigas.
- Não criar UI no app sem estar antes no mockup aprovado.

## 7. Diretrizes mockup ↔ app
O mockup é o **contrato**. Divergência = dívida de sincronia a quitar. Itens aprovados que existem só no app (logo real no topo, ícone de janela/EXE, banner de alteração externa) devem ser **refletidos no mockup** para os dois ficarem espelhados.

## 8. Aprendizados e erros corrigidos
- Colunas com `auto` **amontoam** o conteúdo → usar **larguras fixas** estilo Explorer.
- Logo nova aplicada no **topo** (`logo_flownc.png`) e no **ícone** (`flownc.ico` via `main.py` + `FlowNC.spec`), mas **não** no rail (que usa o `flowmark` desenhado) — pendente alinhar.
- Renomear arquivo no disco é **operação nova** no core (antes só reescrevia conteúdo) — exige função própria com testes. **IMPLEMENTADO 2026-06-15** (`core/rename_file.py`, change `renomear-programa-lote` arquivada). Lição do smoke: renomeação em lote deve ser **tudo-ou-nada** — validar o lote inteiro (nome inválido/repetido/colisão) ANTES de mover qualquer arquivo, senão um lote com conflito deixa `.tmp` órfão. Conferência já bloqueia conflito, mas o core é seguro sozinho.
- **Achados da auditoria 2026-06-15 já verificados no código** (não re-verificar): I9 tem motor pronto (`verifier.MUST_NOT_EXIST`); I4 só exclui (sem editar) e `_AddCodeDialog` é reutilizável; I6 "Aplicar aos marcados" é redundante; I7/I10 acordeão é cru (sem divisória/tamanho/data, edição órfã em limbo); `config_store` só salva swap (I2/P2); **histórico só vive em memória → some ao fechar (P1)**. Detalhe por item no laudo; plano em `PLAN.md`.

## 9. Como iniciar uma sessão
1. Ler este doc + `HANDOFF.md`. 2. Resumir em ≤3 linhas (onde parou + próximo passo). 3. Executar.
Testes (PowerShell, da raiz): `flownc\.venv\Scripts\python.exe -m pytest flownc/tests/` · `... -m mypy flownc/ --ignore-missing-imports` · `... -m ruff check flownc/`.

## 10. Índice de docs (detalhe sob demanda — não ler tudo)
`PLAN.md` (plano vivo) · `docs/PROPOSTA-REDESIGN-LOTE.md` (redesign do Lote: análise/decisões/riscos/fidelidade/plano do painel) · `docs/CONTEXTO-IA.md` (telas/fluxos v4 detalhados) · `docs/PRD.md` · `docs/DECISOES.md` · `docs/RESPONSIVIDADE.md` · `docs/PALETA_PRECISAO_LARANJA.md` · `openspec/changes/renomear-programa-lote/` (spec da função nova). Marketing/negócio: `docs/MONETIZACAO.md`, `docs/PAGINA-DE-VENDAS.md`.
