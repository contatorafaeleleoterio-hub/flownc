# Plano — Refac fiel do design (FlowNC → mockup-refinado WSD v2.0)

> Plano da **próxima sessão (refinamento)**. Contrato: `docs/operacional/refino-painel/mockup-refinado.html` (visual, pixel a pixel) + `HANDOFF-PAINEL-REFINADO.md` (regras, prevalece) + `docs/_canonico/design-system.html` (DS, prevalece em conflito visual). Decisões do Mestre: refazer **shell + Lote do zero** e **aposentar os widgets v4**, criando componentes novos fiéis.

## Context

A 1ª tentativa (change `portar-painel-refinado-app`) **restilizou/reposicionou os widgets v4** em vez de reconstruir as telas conforme o mockup → divergente: editor com 3 abas `QTabWidget` (mockup pede **4 abas segmentadas**), área de trabalho com o cabeçalho/botões da `ProgramListV4` antiga (mockup pede `work-card` limpo: toolbar + `exphead` + linhas `exprow`), **cartões de edição antigos** ainda presentes (mockup não tem cartões — detalhe é a **gaveta inline `exprow-expand`**), faltam "Modelos salvos", painel lateral usa `EditorPanel` cru (mockup pede `side-panel` `sp-hd` + `findbar` + 2 modos), rodapé com rótulos errados, tela **Verificação** inexistente.

**Objetivo:** reconstruir **todo o design do zero** (shell + Lote + painel lateral + rodapé + modais + Verificação) como reprodução fiel do `mockup-refinado.html` em Qt, obedecendo ao DS. Reusar **só o núcleo** (`core/*`, intocado) e o realce de sintaxe de `editor_panel.py`.

## Princípio de execução

Transcrever **CSS do mockup → QSS** componente a componente, usando os tokens já em `theme.py` (`${TOKEN}`). Limites do Qt: grid CSS → `QGridLayout`; `box-shadow` → `QGraphicsDropShadowEffect`/borda; `transition` → `QPropertyAnimation` ou omitir; `inset 3px accent` (linha selecionada) → faixa lateral; `:focus-visible` → `:focus`. Estrutura, cores, medidas, raios e tipografia **devem bater**. Cada fase: implementar → **renderizar offscreen e comparar lado a lado** com a região do mockup → `ruff`+`pytest` verdes → gate.

## Mapa componente → Qt (mockup-refinado.html)

Referências: HTML body 637–1059; CSS 15–630; JS 1061–fim.

1. **TopBar** (`top_bar.py`, reescrever) — `topbar` (642–664 / CSS 53–76), h 54: logo oficial · divisória · `topbar__crumb`+`topbar__screen` · spacer · `topbar__folder` · `tb-ic` (toggle menu).
2. **SideNav** (`rail.py`, reescrever) — `sbnav` (665–754 / CSS 81–129): 232↔60px, `sbnav__grp`, `sbnav__item` (ativo accent/on-accent), subitens, `sbnav__foot`, toggle; futuras `soon`.
3. **LoteEditor** (novo `ui/components/lote_editor.py`) — `lote-editor` (758–855 / CSS 158–263): `zone-hd` (rótulo + **`seg`/4 `segb`** Substituir·Inserir·Renomear·Remover + spacer + `editor-hint` await + `model-wrap`: "Modelos salvos…" + "Salvar modelo"); corpo `QStackedWidget` 4 painéis (sub De→Para `cc`; ins bloco `cc`+posição; ren prefixo+nº+prévia; rem código `cc`+regra S→S2000); `btn-add` 44px (desabilitado sem seleção + tooltip) + `action-hint`; estado `await-import` (opacidade .5 + desabilitar + pill âmbar). Reusar **CodeCombo** restilizado para `cc/cc-field/cc-inp/cc-caret/cc-list` (CSS 220–244).
4. **WorkExplorer** (novo `ui/components/work_explorer.py`, substitui `ProgramListV4` no Lote) — `work-card` (858–906 / CSS 268–377): `work-toolbar` (contador + `btn-addprog`); `blocker-banner`; `exphead` (`chk-all` + "Programa e edições planejadas" + `sel-count` + Modificado/Tamanho); linhas `exprow` (grid **32/1fr/132/80/40**: chk · nm-line[mono + chips-cell] · dt · sz · btn-edit); **chips** (cor por op, 2 visíveis + `+N`, **conflito `warn`+⚠ sempre visível**); **`exprow-expand`** (borda lateral da op, `exp-head` + Fechar, `rmchip`+`rx` desfazer, aviso se conflito); `empty-state`.
5. **Rodapé** (`lote_screen.py`) — `resumo-bar` (954–971): `resumo-stats` ("N programas com edição · N alterações planejadas · N avisos") + `btn-verif` + sep + **`btn-exec` "Executar"** (play, terminal 56px).
6. **SidePanel** (novo `ui/components/side_panel.py`, substitui `EditorPanel` no slide) — `side-panel` (979–1019): `sp-hd` + `QStackedWidget` [mode-edit: `findbar`+`gcode-area`(realce de `editor_panel`)+`sp-foot` Salvar/Salvo/Fechar · mode-import: `imp-toolbar`+`imp-list`+`sp-foot` Adicionar/Fechar]; slide `QPropertyAnimation` + `scrim`.
7. **Verificação** (novo `ui/screens/verificacao_screen.py`) — `sc-verify` (911–928): `vhd` + tabela `vt` código×programa (badges ✓/✗/—); reusar `core/verifier`+`scan`+`matcher`; 5º lugar no menu + stack; herda a fila via "Abrir no Verificador".
8. **Modais** (novos em `ui/modals/` ou adaptar `conferencia`/`publicacao`) — `modal-box` (1022–1056): confirmar (`modal-stats` N·N·N) → progresso (`prog` "N de N", gravação atômica+SHA-256 do `core/inplace_save`) → relatório (`report-list`; chips "✓ Aplicado"). Conflito âmbar **não** bloqueia; só colisão de Renomear bloqueia.

## Modelo de dados (foco no programa)

`lote_screen` mantém a fila como lista de arquivos, **cada um com sua lista de chips** (espelha `files[].chips[]` do mockup, JS 1086/1350–1372). No **Executar**, traduzir os chips em operações do núcleo (matcher/replacer/inplace_save) na ordem do lote. `config_store`/`library_store` para "Modelos salvos" e biblioteca.

## Arquivos

- **Novos:** `ui/components/lote_editor.py`, `work_explorer.py`, `side_panel.py`, `ui/screens/verificacao_screen.py`, modais novos.
- **Reescrever:** `top_bar.py`, `rail.py`(→SideNav), `code_combo.py`(→`cc`), `screens/lote_screen.py`, `ui/style.qss` (transcrever CSS do mockup), `main_window.py` (5 telas + slide).
- **Manter:** `theme.py` (tokens — conferir cobertura), `editor_panel.py` (realce), `program_list_v4.py` (**só** para a faixa do Editor 2D).
- **Aposentar do Lote:** `CompositorV4`, `_EdicaoCard`, uso da `ProgramListV4` no Lote.
- **Testes:** reescrever `tests/test_ui_smoke.py` (47 refs v4); `core/` intocado.

## Fases (gate por fase vs mockup)

0. Prep — conferir tokens vs `:root` do mockup; baseline verde.
1. Shell (TopBar + SideNav).
2. LoteEditor (4 abas seg + Modelos + await).
3. WorkExplorer (toolbar + exphead + exprow + chips + colapso).
4. Gaveta `exprow-expand` + desfazer por chip.
5. Rodapé + btn-exec.
6. SidePanel (editar + importar).
7. Verificação + 5º lugar.
8. Modais + Executar (núcleo).
9. Auditoria DS + render lado a lado + ruff/pytest/smoke verdes.

## Verificação

- A cada fase: render offscreen (`MainWindow().grab().save`) + comparar com a região do mockup (abrir o HTML no navegador).
- App real: `flownc/.venv/Scripts/python.exe main.py` — percorrer importar → edição → chip → gaveta → slide → Executar → relatório → Verificação.
- `pytest` (197 + smoke reescrito) + `ruff` verdes (venv `flownc/.venv`, PySide6 6.11.1). Núcleo sem regressão.

## Aproveitamento do que já foi feito (sessão anterior)

- **Aproveita:** tokens em `theme.py` (paleta clara operacional já portada) + estilos de chip no QSS.
- **Substitui:** composição do `lote_screen` e os widgets v4 no Lote (foram um restyle aproximado, não fiel).
