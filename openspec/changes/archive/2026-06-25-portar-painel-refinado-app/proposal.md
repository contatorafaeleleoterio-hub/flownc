## Why

O mockup do Painel de Edições em Lote (WSD v2.0) foi refinado e **aprovado** pelo Mestre — `docs/operacional/refino-painel/mockup-refinado.html` + spec `HANDOFF-PAINEL-REFINADO.md`. Pela regra MOCKUP PRIMEIRO, o desenho está fechado e agora precisa ser **portado para o app real** (`flownc/ui/`), que ainda usa o layout v4 antigo e a paleta antiga em `theme.py`. Esta change quita a dívida de sincronia design → app para a tela de Lote.

## What Changes

- **Tokens de design**: portar a paleta clara operacional, espaçamentos na escala oficial (4·8·12·16·24·32·40·48·64), tipografia (eyebrow 11 / secundário 12 / corpo 13 / título 14–16 / mono 16) e alturas (CTA 56 · padrão 44 · fantasma 34 · campo 40) do mockup refinado para `theme.py` + `style.qss`. **BREAKING (visual)**: substitui a paleta v4 antiga.
- **Estrutura de zonas** do painel de Lote: topbar (54px) + menu lateral retrátil (`sbnav`) + Editor de Lote no topo + Área de Trabalho (Explorer denso) + painel direito deslizante (~½ tela) + rodapé de resumo (72px).
- **Componentes base**: botões (`btn-exec` CTA terminal 56px com contorno interno de ação, `btn-add` 44px, `btn-addprog` fantasma 34px, `btn-verif`), chips de ação coloridos por operação com colapso `+N`, campos 40px, sem sombras laranja (só sombras neutras do DS).
- **Tabela de arquivos** (Explorer): linha única densa com checkbox · nome mono · **chips logo após o nome** · modificado · tamanho · editar; contador de seleção no cabeçalho; gaveta de detalhe inline (`exprow-expand`).
- **Editor central** com 4 abas segmented (Substituir/Inserir/Renomear/Remover) + estado `await-import` (corpo atenuado + dica âmbar) quando a fila está vazia.
- **Editor individual à direita** (painel deslizante): dupla função — Editar G-code (realce de sintaxe por família) e Importar pasta; salvar grava imediato.
- **Estados de feedback**: vazio, await-import, conflito âmbar, erro bloqueante (`blocker-banner`), modal de progresso de gravação ("Gravando N de N"), relatório final por programa, toasts.
- **Zona de perigo**: botão Executar (única ação que grava) → confirmação proporcional (N programas · N alterações · N avisos) → progresso → relatório; conflitos âmbar não bloqueiam, só colisão de Renomear bloqueia.

## Capabilities

### New Capabilities
- `painel-refinado-tokens`: tokens de design (cor, espaçamento, tipografia, raio, elevação, alturas) do mockup refinado aplicados a `theme.py`/`style.qss`, na escala oficial do DS.
- `painel-refinado-componentes`: comportamento, estados e tokens dos componentes base do painel refinado — botões (`btn-exec`, `btn-add`, `btn-addprog`, `btn-verif`), chips de ação com colapso, campos, modal de progresso.
- `painel-refinado-feedback`: estados de tela e feedback do painel refinado — vazio, await-import, conflito âmbar, erro bloqueante, progresso de gravação, relatório final.

### Modified Capabilities
- `tela-lote-layout`: a estrutura da tela de Lote passa do layout v4 (2 colunas + compositor) para as zonas do WSD v2.0 refinado (Editor de Lote no topo, Área de Trabalho Explorer densa, painel direito ½ tela, rodapé de resumo).
- `compositor-v4-abas`: o compositor de 4 abas passa a viver no topo (Editor de Lote) com botão "Adicionar edição aos arquivos" em linha própria à esquerda e estado `await-import`.
- `lote-programas-por-edicao`: o modelo "edições por programa" passa a ser representado por chips na linha de cada programa com colapso `+N`, gaveta de detalhe inline e desfazer por chip.

## Impact

- **Código**: `flownc/ui/theme.py`, `flownc/ui/style.qss`, `flownc/ui/screens/lote_screen.py`, `flownc/ui/components/compositor_v4.py`, `flownc/ui/components/program_list_v4.py`, `flownc/ui/components/action_button.py`, `flownc/ui/components/code_combo.py`, `flownc/ui/components/top_bar.py`, `flownc/ui/components/rail.py`, `flownc/ui/editor_panel.py`, `flownc/ui/modals/` (novo modal de progresso). Possível ajuste em `main_window.py` (painel direito deslizante).
- **Core**: intocado — motor de borda CNC, gravação atômica + SHA-256, remover=trocar-por-vazio, edições em cadeia permanecem (HANDOFF §4).
- **Testes**: pytest deve seguir verde (zero regressão de core); ajustes de UI cobertos por smoke manual no venv `flownc/.venv` (PySide6 6.11.1).
- **Docs**: pendências de espelho mockup↔DS (HANDOFF §5) ficam fora desta change (são sincronização de contrato), referenciadas como follow-up.
- **Logomarca**: aponta para o ativo oficial `flownc/assets/brand/logo_flownc.png` — não recriar.
