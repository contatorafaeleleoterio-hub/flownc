# Tasks — Portar painel refinado para o app

> Regra de execução (prompt do Mestre): **uma seção por vez, com gate**. Ao fim de cada seção (grupo numerado), relatar o que foi feito + o que vem a seguir e **aguardar "pode seguir"** antes de avançar. HANDOFF prevalece sobre o mockup; `design-system.html` prevalece em conflito visual. Core intocado.

## 0. Preparação

- [x] 0.1 Mapear usos da paleta v4 antiga em `theme.py` compartilhados por Códigos/Histórico/Editor (responder Open Question do design) e rodar `pytest` no venv `flownc/.venv` para baseline verde — **resultado:** cores fluem via `style.qss` global (placeholders `${TOKEN}`); telas Códigos/Histórico/Editor não referenciam `COLOR_*` direto em Python; refs diretas só em `action_button/rail/program_list_v4/lote_screen/editor_panel/icons`. Baseline: **197 passed**. → trocar valor de token propaga global; manter nomes das constantes e smoke nas 4 telas.
- [x] 0.2 Confirmar caminho real do ativo de logo (`flownc/assets/brand/logo_flownc.png`) para usar na topbar (não recriar) — **confirmado:** `flownc/assets/brand/logo_flownc.png` existe (110 KB).

## 1. Tokens e variáveis CSS → theme.py / style.qss

- [x] 1.1 Portar paleta clara operacional para `theme.py` (bg `#E8ECF4`, surface, `--zone #E6EBF3` → `COLOR_ZONE`, bordas `#C5CFDD`/`#94A2B8`, `--accent #E85D04`, `--on-accent #21130A` → `COLOR_ON_ACCENT`/`COLOR_CTA_TEXT`, semânticos ok/warn/err/info do mockup + `COLOR_INFO*`). Nomes mantidos; `style.qss` herda via `${TOKEN}`.
- [x] 1.2 Portar espaçamentos na escala oficial (4·8·12·16·24·32·40·48·64) — adicionado `SP_64`; demais já on-scale.
- [x] 1.3 Portar alturas (CTA 56 · padrão 44 · fantasma 34 · campo 40 → `H_GHOST`/`H_FIELD`) e raios (`RADIUS_MD`6→8 · `RADIUS_LG`14 · `RADIUS_PILL`→999).
- [x] 1.4 Portar escala tipográfica consolidada (eyebrow `T_LABEL_SIZE`10→11 · secundário 12 · corpo 13 · título 14–16 · mono 16 já corretos) e famílias IBM Plex (já presentes).
- [x] 1.5 Garantir só elevação neutra (`SHADOW`/`SHADOW_2` adicionados; `FOCUS_RING`→anel azul `--ring`) — confirmado: nenhuma sombra/glow laranja no `style.qss`.
- [x] 1.6 Smoke nas 4 telas (sem regressão visual) — `render_qss` OK; **197 passed**; 4 telas montadas/navegadas sem exceção; PNGs em `docs/operacional/refino-painel/_smoke_secao1/`. Shell escuro topo/rail mantido de propósito (Seção 2).

## 2. Estrutura de layout (zonas do painel)

- [x] 2.1 Topbar global 54px (logo oficial `assets/brand/logo_flownc.png` · breadcrumb · nome da tela atualizável · chip da pasta-fonte · botão de menu) em `top_bar.py` + QSS claro; `DIM_TOP`→54.
- [x] 2.2 Menu lateral retrátil `sbnav` claro (232px → 60px via `set_collapsed`/`toggle`, ativo=laranja+texto escuro, grupo "EM BREVE" com itens desabilitados) em `rail.py` + QSS; toggle ligado ao botão do topo no `main_window`.
- [x] 2.3 Estrutura de zonas em `lote_screen.py`: Editor de Lote (topo) · Área de Trabalho (centro, com toolbar `LoteWorkToolbar` + contador) · rodapé de resumo 72px (`LoteFooter`) · conteúdo `LoteContent` centralizado máx `DIM_CONTENT_MAX`=1240px. Widgets reaproveitados; API pública preservada.
- [x] 2.4 Esqueleto do painel direito deslizante (`LoteSlide` + `LoteScrim`, ~½ tela `clamp(560,50%,980)`, recolhido/oculto por padrão, reposicionado em `resizeEvent`) — sem conteúdo ainda.
- [x] 2.5 Smoke da tela de Lote — ruff limpo, **197 passed**, render confirma as 3 zonas + rodapé. (Transitório: 2 estados-vazios e "Aplicar aos marcados" somem nas Seções 4/8.)

## 3. Componentes base (botões, chips, inputs)

- [x] 3.1 `btn-exec` (CTA terminal): `#CtaConf` agora 56px, fundo `--accent`, contorno interno `2px ${COLOR_ON_ACCENT_SOFT}`, fonte 700/15; estados hover/disabled/off.
- [x] 3.2 `btn-add` (`#CompAddBtn`) restilizado para 44px laranja + texto `--on-accent`; disabled=`--sec-tint`/`--tx-3`. Regra "desabilitado sem seleção" + tooltip já vinha do compositor.
- [x] 3.3 `btn-addprog` (`#BtnAddProg`, fantasma 34px) adicionado à `LoteWorkToolbar` ao lado do contador "N programas na área de trabalho" (chama `program_list.adicionar_dialogo()`).
- [x] 3.4 `btn-verif` (`#BtnVerif`, secundário 44px) + `#FooterDivider` (1px) entre Verificador e CTA no rodapé.
- [x] 3.5 Estilos de chip por operação (`#Chip[op=sub/ins/ren/rem/warn]`, `#ChipMore`, `#ChipNone`) definidos no QSS (contrato visual); widgets + colapso `+N` entram na Seção 4 (chips vivem nas linhas).
- [x] 3.6 Campos 40px: `#LibDropBtn` agora `min-height: ${H_FIELD}` (40) + raio `${RADIUS_SM}`.
- [x] 3.7 Smoke — ruff limpo, render_qss OK, **197 passed**, render confirma toolbar/rodapé/campos novos.

## 4. Tabela de arquivos com coluna de alterações

- [x] 4.1 `program_list_v4.py`: chips de edição na linha (`_FileRow.set_chips`, `_make_chip`, colapso `+N`, conflito âmbar+⚠ sempre visível); `lote_screen._build_chips_map()` deriva op/rótulo/conflito de cada `Edicao` e empurra via `set_chips_por_programa`. Render confirma sub/ren/ins coloridos por linha.
- [x] 4.2 Contador de seleção no cabeçalho ("N de M marcados", `#ProgChip`) — já no cabeçalho da tabela.
- [~] 4.3 Gaveta de detalhe inline (`exprow-expand`) — **PENDENTE**. Por ora os cartões de edição (Editar/Duplicar/Excluir/desfazer) seguem como área de gestão funcional abaixo da lista até a gaveta inline existir. Próximo item real desta change.
- [x] 4.4 Colunas Modificado/Tamanho escondem abaixo de 720px (`ProgramListV4.resizeEvent` + `_FileRow.set_cols_visible`).
- [x] 4.5 Pasta-fonte no topo (chip `#TopFolder`) via `main_window._sync_pasta` a partir do diretório dos programas. Smoke: ruff limpo, **197 passed**, render com chips OK.

## 5. Editor central com abas

- [~] 5.1 4 abas segmented (Substituir · Inserir · Renomear · **Remover**) — **PENDENTE**: hoje 3 abas; "Remover" existe como troca-por-vazio (× Remover no destino). Adicionar a 4ª aba dedicada é mudança de lógica do compositor (próximo item desta seção).
- [x] 5.2 Botão "+ Adicionar ao lote" em linha própria **à esquerda** + dica dinâmica `#AddHint` ("Será aplicada aos N programas marcados" / "Marque programas na área de trabalho").
- [x] 5.3 Estado `await-import` (`compositor.set_await_import`): abas atenuadas + pill âmbar "⚠ Importe programas para começar" quando a fila está vazia; ligado em `lote_screen._update_work_count`.
- [~] 5.4 Renomear prévia já existe no compositor; **Remover por endereço variável (S→S2000) PENDENTE** (feature do matcher/core).
- [x] 5.5 Smoke do editor central — ruff limpo, **197 passed**, render confirma botão à esquerda + dica + await-import.

## 6. Editor individual à direita

- [x] 6.1 Painel deslizante (`LoteSlide` + `QStackedWidget`): modo Editar G-code (0) × Importar (1), animação `QPropertyAnimation` 180ms OutCubic + scrim clicável (`eventFilter`) para fechar.
- [x] 6.2 Modo Editar G-code reusa `EditorPanel` (motor compartilhado: abrir/buscar/substituir/Salvar in-place + `closeRequested`). Aberto pelo lápis da linha (Editor completo continua no menu). *Realce por família = o que o motor já provê (refino fino adiável).*
- [~] 6.3 Modo Importar: página stub com "Escolher programas…" (usa o seletor nativo + fecha). Lista da pasta-lembrada real = **pendente**.
- [x] 6.4 Fechar sem perder edições montadas (o plano vive em `lote_screen`, intocado pelo painel) — render confirma slide+scrim+editor.

## 7. Estados de feedback (vazio, loading, sucesso, erro)

- [x] 7.1 Estado vazio (program list "Nenhum programa carregado" + CTA "+ Adicionar programas"; "Lote vazio" no editor) — já presente, agora nas zonas novas.
- [x] 7.2 Conflito âmbar não bloqueante (chip `warn` + ⚠ sempre visível) + **contador de avisos no rodapé** (`_refresh_cta` soma conflitos de origem/nome). Detalhe-ao-clicar = parte da gaveta 4.3 (pendente).
- [x] 7.3 Contagens reais do rodapé "N edições · N programas · N avisos" derivadas do plano visível. *Toasts: o motor do editor já mostra o toast "Desfazer" pós-save.*
- [x] 7.4 Smoke dos estados — vazio/await/com-seleção/chip/conflito-âmbar renderizados OK.

## 8. Zona de perigo (botão Executar e confirmações)

- [x] 8.1 CTA do rodapé renomeado **"EXECUTAR →"** (terminal, única ação que grava). Abre `ConferenciaModal` (confirmação/preview) → `PublicacaoModal`.
- [x] 8.2 Modal de progresso já existe (`PublicacaoModal`: `QProgressBar` "Gravando na pasta original → conferência SHA-256", gravação atômica). *Texto "Gravando N de N" exato = refino do label, adiável.*
- [x] 8.3 Relatório por programa + emissão `ver_historico`/`novo_lote` — fluxo de publicação existente, agora acionado pelo Executar.
- [~] 8.4 Gravação atômica + dupla SHA-256 (core, intocado). **`blocker-banner` visual de colisão de Renomear = pendente** (validação tudo-ou-nada de nome já é regra do core).
- [x] 8.5 Smoke — ruff limpo, **197 passed**, fluxo Executar acionável; conflitos âmbar não bloqueiam.

## 9. Fechamento

- [x] 9.1 `pytest` verde (zero regressão de core) + smoke final das 4 telas no venv `flownc/.venv` — **197 passed** (16.4s); 4 telas (Lote/Editor/Códigos/Histórico) montam e navegam sem exceção (offscreen).
- [x] 9.2 Registrar follow-up de espelho mockup↔DS (HANDOFF §5) e atualizar `HANDOFF.md` / `PLAN.md` — HANDOFF reescrito (estado 39/41 + follow-up DS); PLAN.md FASE 2 com nota de estado da change.
- [x] 9.3 `/opsx:archive` da change após aprovação do Mestre — arquivada como `2026-06-25-portar-painel-refinado-app` (Mestre aprovou).
