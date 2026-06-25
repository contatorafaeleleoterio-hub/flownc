# rail-navegacao-4-telas Specification

> ⚠ **DESATUALIZADO** — Esta spec descreve o rail com 4 telas e rail fixo lateral.
> O redesign (change `mockup-redesign-lote`) substitui o rail fixo por **gaveta retrátil** e adiciona a **5ª tela "Verificar"**.
> Esta spec será atualizada pela change **C5** na FASE 2. Não usar como referência de design — o painel está em (re)definição na FASE 1 (ver `PLAN.md` + `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md`).

## Purpose
TBD - created by archiving change plano-execucao-mockup-v4. Update Purpose after archive.
## Requirements
### Requirement: Rail lateral com 5 botões-lugar

O sistema SHALL exibir um rail lateral escuro (cor de fundo `COLOR_RAIL`) fixo à esquerda da janela principal, com 5 botões verticais: **Lote**, **Editor**, **Códigos**, **Histórico**, **Verificar**. O botão ativo SHALL ter um filete laranja (`COLOR_CTA`) na borda esquerda. O rail SHALL ter largura fixa (~56px). No topo do rail, acima dos botões, o sistema SHALL exibir a **marca FlowNC** — o símbolo de linhas de "flow" (três linhas horizontais decrescentes de espessura aumentada e extremidades arredondadas, alinhadas à direita em formato uniforme de acordo com a nova identidade de marca), **desenhado via QPainter** (não bitmap), na cor azul da identidade (`COLOR_BRAND`).

#### Scenario: Desenho vetorial refinado no topo do rail
- **WHEN** o rail lateral é instanciado
- **THEN** o topo exibe o símbolo de linhas de "flow" redesenhado via QPainter com espessura de traço refinada (flowmark) na cor azul da marca

### Requirement: Bolinha de status no botão Editor

O sistema SHALL exibir uma **bolinha laranja** sobre o ícone do botão "Editor" no rail quando houver **alteração não salva** no editor. A bolinha MUST desaparecer ao salvar ou descartar a edição.

#### Scenario: Bolinha aparece ao editar sem salvar

- **WHEN** o usuário abre um arquivo no editor e digita qualquer texto
- **THEN** o botão "Editor" no rail exibe a bolinha laranja

#### Scenario: Bolinha some ao salvar

- **WHEN** o usuário salva o arquivo no editor
- **THEN** a bolinha laranja no botão "Editor" desaparece

### Requirement: QStackedWidget de telas

O sistema SHALL implementar a área principal como `QStackedWidget` com 5 índices fixos: 0 = Lote, 1 = Editor, 2 = Códigos, 3 = Histórico, 4 = Verificador em Lote. O rail SHALL emitir o sinal `tela_mudou(int)` ao ser clicado; o `MainWindow` SHALL responder chamando `stack.setCurrentIndex(indice)`.

#### Scenario: Troca de tela sem recriar widgets
- **WHEN** o usuário alterna entre telas múltiplas vezes
- **THEN** os widgets das telas mantêm seu estado interno (a lista de programas carregados na tela Lote continua preenchida ao voltar para ela)

