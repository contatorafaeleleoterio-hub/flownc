# Plano — Certificar e realinhar a proposta final do painel (WSD v2.0)

> ⚠️ HISTÓRICO — refere-se a um modelo anterior. Contrato atual: `mockups/FlowNC_painel_final_aprovado.html` (refinado aprovado 24/06/2026). Não usar como base.

> Plano de execução criado em 23/06/2026 para a próxima sessão. Retomar com "continuar".
> Pré-aprovado pelo Mestre: (1) WSD v2.0 é o painel final; (2) reescrever a change `mockup-redesign-lote` no lugar; (3) painel direito de dupla função (ver abaixo).

## Context

O "plano da proposta final do painel" estava **inconsistente**. Três artefatos que deveriam contar a mesma história contavam duas:

- **Modelo antigo (16/06)** vive na change OpenSpec `mockup-redesign-lote` (proposal + design + tasks + spec) e no HTML `mockups/painel_nova_proposta.html` (stepper de 3 passos, "Compositor e receita", "Adicionar alteração ao lote", espelho ao vivo da pasta, divisória móvel, dashboard com conceitos A/B/C).
- **Modelo aprovado WSD v2.0 (23/06)** vive em `docs/_canonico/PAINEL-LOTE-WSD-v2.md` + `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md`. Foco = **o programa, não a alteração**: edições viram **chips na linha**, fila **importada manual**, editor de lote **no topo**, **painel direito** que desliza com o G-code. O canônico diz "desenho do zero — não há painel anterior a herdar". O `HANDOFF.md` confirma: o mockup do WSD v2.0 **ainda não foi construído**.

Resultado da certificação: o plano formal (change + HTML) descreve um desenho abandonado. Este plano corrige isso alinhando tudo ao WSD v2.0 + a evolução do painel direito, e reconstrói o mockup.

## Decisão nova a incorporar: painel direito de dupla função

O painel direito que desliza passa a ter **dois modos** (mutuamente exclusivos, mesmo painel):

- **Modo Importar (navegador da pasta-fonte):** botão **"Adicionar pasta"** na área de trabalho → abre o **localizador nativo do Windows** → operador escolhe a pasta → o painel direito desliza mostrando **todos os programas daquela pasta** (a pasta fica **gravada/lembrada**). O operador marca os que quer e os **adiciona à área de trabalho**; um botão **fecha o painel**, liberando a navegação. Adicionar mais programas depois é rápido: reabre a pasta lembrada. *Não é espelho ao vivo* — é uma superfície de importação sob demanda, a partir de uma pasta-fonte lembrada.
- **Modo Editor rápido (G-code):** ícone **lápis "Editar"** numa linha → o mesmo painel desliza mostrando o **G-code no estado atual** para ajuste pontual. Fecha sem perder contexto.

Isso refina as decisões §3.4 (origem dos programas) e §3.6 (painel direito) do canônico WSD v2.0, sem mudar o princípio central (foco no programa; edições = chips pending até Executar).

Defaults assumidos (a confirmar zona-por-zona na construção): importação por **multisseleção** com botão "Adicionar à área de trabalho"; **uma** pasta-fonte lembrada por vez (reabrível; importar de outra substitui a lembrada); abrir o lápis e abrir o importador são ações distintas que ocupam o mesmo painel um de cada vez.

## Escopo / Não-escopo

- **Escopo:** alinhar a documentação canônica, reescrever a change OpenSpec no lugar e reconstruir o mockup HTML — tudo no WSD v2.0 + painel de dupla função. FASE 1 (mockup-contrato), sem código Python.
- **Não-escopo:** nenhuma mudança em `flownc/` (app), specs de comportamento C1–C8, `test_ui_smoke.py` ou `theme.py` — isso é FASE 2, após o GATE. Espelho ao vivo da pasta fica **descartado** (substituído pelo importador sob demanda).

## Passos

### 1. Atualizar a documentação canônica (fonte de verdade do desenho)
Espelho mockup↔doc obriga atualizar o doc junto com o mockup.
- `docs/_canonico/PAINEL-LOTE-WSD-v2.md`: reescrever §3 decisão **4** (origem = importar via seletor de **pasta**, pasta lembrada, mostrada no painel direito) e decisão **6** (painel direito = **dois modos**: importador + editor rápido); ajustar §2 (layout de zonas — o painel direito ganha o papel de importador) e §4 (guia de interações — passo "Importar" agora descreve pasta→painel→adicionar→fechar). Bump de versão/data no rodapé.
- `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md` (derivado): refletir os mesmos pontos no resumo operacional.

### 2. Reescrever a change OpenSpec `mockup-redesign-lote` no lugar (mesmo id)
Substituir 100% do conteúdo de modelo-antigo pelo WSD v2.0. Arquivos:
- `openspec/changes/mockup-redesign-lote/proposal.md` — Why/What/Capabilities/Impact do mockup WSD v2.0 (foco no programa, chips, fila importada por pasta lembrada, painel de dupla função, editor de lote no topo, verificação como tela própria, menu do DS). Remover toda menção a stepper, receita, espelho ao vivo, divisória móvel, gaveta agrupada.
- `openspec/changes/mockup-redesign-lote/design.md` — Decisions/Risks/Migration do mockup WSD v2.0 (telas = seções com toggle; chips/estado em JS; painel direito de dois modos simulado; importador via diálogo simulado; menu = componente `sbnav__*` do DS).
- `openspec/changes/mockup-redesign-lote/specs/mockup-redesign-lote/spec.md` — substituir os Requirements de modelo-antigo pelos do WSD v2.0. Conjunto novo (cada um com cenários WHEN/THEN): **Princípio foco-no-programa**; **Editor de Lote no topo (4 abas segmented)**; **Área de trabalho = fila + checkbox + chips na linha**; **Chip clicável com detalhe inline + ✕**; **Painel direito de dupla função (importar pasta-fonte / editor G-code)**; **Importar = seletor de pasta + pasta lembrada**; **Edições pending até Executar**; **Executar = confirma→grava→relatório**; **Barra de resumo (N programas · N alterações · N avisos)**; **Conflito = chip âmbar + detalhe**; **Verificação = tela própria**; **Menu lateral do DS**; **Animações sutis ~150–200ms**; **Acessibilidade (cor não é sinal único, foco, tab order)**; **Vocabulário consistente**.
- `openspec/changes/mockup-redesign-lote/tasks.md` — reescrever as tarefas para construir o mockup WSD v2.0 zona-por-zona (menu DS · editor de lote topo · área de trabalho/chips · painel direito de dois modos · barra de resumo · diálogo Executar · tela Verificação · stubs), encerrando no GATE.

### 3. Reconstruir o mockup `mockups/painel_nova_proposta.html`
Reescrever do zero seguindo o WSD v2.0 + painel de dupla função. Reutilizar do design system canônico (não recriar): tokens/cores/tipografia de `docs/_canonico/design-system.html` + `DESIGN-SYSTEM.md` + `MAPA-ELEMENTOS.md`; menu lateral `sbnav__*`; fontes IBM Plex já referenciadas em `../flownc/assets/fonts/`; logo de `flownc/assets/brand/`. Zonas: menu (DS) · editor de lote no topo (segmented 4 abas) · área de trabalho (fila importada, checkbox, chips clicáveis com detalhe inline, lápis) · painel direito deslizante de dois modos · barra de resumo (rodapé) · diálogo Executar · tela Verificação · stubs "em breve". Construir e revisar **parte a parte (gate)**.

### 4. Sincronizar estado e validar
- Atualizar `HANDOFF.md` e o ponteiro §12 de `docs/_canonico/CONTEXTO-FLOWNC.md` (mockup WSD v2.0 em construção; painel de dupla função registrado).
- Rodar `openspec validate mockup-redesign-lote --strict` e corrigir o que apontar.
- **GATE:** pausar para aprovação do mockup pelo Mestre, zona por zona, antes de qualquer código de app (FASE 2).

## Arquivos críticos
- Docs canônicos: `docs/_canonico/PAINEL-LOTE-WSD-v2.md`, `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md`, `docs/_canonico/CONTEXTO-FLOWNC.md`.
- Change: `openspec/changes/mockup-redesign-lote/{proposal,design,tasks}.md` + `specs/mockup-redesign-lote/spec.md`.
- Mockup: `mockups/painel_nova_proposta.html`.
- Reuso (não editar): `docs/_canonico/design-system.html`, `DESIGN-SYSTEM.md`, `MAPA-ELEMENTOS.md`; `flownc/assets/fonts/`, `flownc/assets/brand/`.
- Estado: `HANDOFF.md`.

## Verificação
- `openspec validate mockup-redesign-lote --strict` passa sem erros.
- Conferência cruzada: cada uma das 12 decisões do canônico WSD v2.0 (+ a evolução do painel de dupla função) tem requisito correspondente na spec e elemento clicável no HTML; nenhum vestígio de stepper/receita/espelho-ao-vivo/divisória sobra em change ou HTML.
- Abrir `mockups/painel_nova_proposta.html` no navegador e validar interações-chave: importar pasta → painel mostra programas → adicionar à área de trabalho → fechar; montar edição no topo → chip aparece na linha marcada → clicar chip (detalhe inline + ✕); lápis → painel editor; Executar → confirma→relatório; navegar até a tela Verificação. Densidade ok de 1280 a 1920 px.
- GATE final: aprovação do Mestre parte a parte.
