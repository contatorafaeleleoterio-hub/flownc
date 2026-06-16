# CONTEXTO-FLOWNC — Fonte de verdade única (ler isto primeiro)

> **Para a IA/agente:** ao iniciar uma sessão, leia **apenas** este arquivo + `HANDOFF.md` (e o `CLAUDE.md`, que é automático). Não varra o projeto. Só abra outros arquivos quando a tarefa específica exigir. Este documento concentra tudo que foi decidido — mantê-lo enxuto e atualizado a cada "fim de sessão".
>
> Última consolidação: 2026-06-15.

## 1. Objetivo e estado atual
FlowNC: app desktop Windows (PySide6) para **substituição/edição em lote** de programas CNC (G-code), com gravação segura. O app já é **funcional** (4 telas, fluxo Conferir→Publicar real, gravação atômica). As fases de finalização **Renomear programa**, **padronizar cartões/ações** e **logo/identidade** já estão **concluídas e arquivadas**. O ciclo atual é a **auditoria revisada** (13 itens do Mestre + 5 melhorias) — plano único e canônico em **`PLAN.md` (raiz)**; o laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` é só referência detalhada. Regra do ciclo: **mockup primeiro + aprovação antes de qualquer código** (FASE 1 = atualizar o mockup; depois 8 changes OpenSpec C1–C8).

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
`PLAN.md` (plano vivo) · `docs/CONTEXTO-IA.md` (telas/fluxos v4 detalhados) · `docs/PRD.md` · `docs/DECISOES.md` · `docs/RESPONSIVIDADE.md` · `docs/PALETA_PRECISAO_LARANJA.md` · `openspec/changes/renomear-programa-lote/` (spec da função nova). Marketing/negócio: `docs/MONETIZACAO.md`, `docs/PAGINA-DE-VENDAS.md`.
