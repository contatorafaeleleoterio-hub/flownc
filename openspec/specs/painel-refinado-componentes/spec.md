# painel-refinado-componentes Specification

## Purpose
TBD - created by archiving change portar-painel-refinado-app. Update Purpose after archive.
## Requirements
### Requirement: Botão Executar como CTA terminal

O botão **Executar** (`btn-exec`) SHALL ser o único elemento laranja sólido grande da tela e a única ação que grava. Ele SHALL abrir o diálogo de confirmação (nunca gravar direto). SHALL ter altura 56px, fonte 700/15px, ícone 18px, fundo `--accent`, texto `--on-accent` e um contorno interno de ação terminal (`inset 0 0 0 2px rgba(33,19,10,.22)`) além da elevação neutra.

#### Scenario: Estado normal e hover
- **WHEN** há plano executável
- **THEN** Executar aparece sólido laranja com contorno interno; no hover usa `--accent-hv`

#### Scenario: Estado desabilitado
- **WHEN** não há nada a executar
- **THEN** Executar fica `--sec-tint` / texto `--tx-3` / sem sombra / cursor not-allowed

### Requirement: Botão Adicionar edição desabilitado sem seleção

O botão **"Adicionar edição aos arquivos"** (`btn-add`, 44px) SHALL anexar a edição montada como chip nas linhas marcadas e SHALL estar habilitado somente com ≥1 programa marcado (regra inegociável). Desabilitado, SHALL exibir tooltip de dica.

#### Scenario: Nada selecionado
- **WHEN** nenhum programa está marcado
- **THEN** "Adicionar edição" fica desabilitado com tooltip "Selecione ao menos um programa"

#### Scenario: Ao menos um selecionado
- **WHEN** ≥1 checkbox de programa é marcado e os campos da aba ativa estão preenchidos
- **THEN** "Adicionar edição" habilita e, ao clicar, anexa o chip nas linhas marcadas sem tocar o arquivo

### Requirement: Botões secundários Adicionar programas e Verificador

O botão **"Adicionar programas"** (`btn-addprog`, fantasma 34px, na toolbar do cartão `work-toolbar`) SHALL abrir o painel direito em modo Importar e SHALL substituir o antigo FAB flutuante. O botão **"Abrir no Verificador"** (`btn-verif`, secundário 44px) SHALL navegar para a tela de Verificação e nunca gravar; SHALL ser separado de Executar por um divisor visual no rodapé.

#### Scenario: Toolbar do cartão com contador
- **WHEN** há programas na área de trabalho
- **THEN** a toolbar mostra "N programas na área de trabalho" e o botão fantasma "Adicionar programas"

#### Scenario: Verificador não grava
- **WHEN** o usuário clica "Abrir no Verificador"
- **THEN** o app navega para a tela de Verificação sem alterar nenhum arquivo

### Requirement: Chips de ação com colapso e conflito sempre visível

Cada edição planejada SHALL aparecer como chip colorido por operação (`sub`=accent, `ins`=ok, `ren`=info, `rem`=err) logo após o nome do programa. Até 2 chips SHALL ser visíveis; a partir de 3, o primeiro fica visível e os demais colapsam em `+N`. Todo chip de conflito (`warn`, âmbar + glifo ⚠) SHALL ser sempre promovido a visível, nunca escondido pelo colapso. Clicar num chip SHALL abrir a gaveta de detalhe inline.

#### Scenario: Colapso por legibilidade
- **WHEN** um programa tem 3 ou mais edições planejadas
- **THEN** mostra o primeiro chip e um controle `+N` que expande os demais inline

#### Scenario: Conflito nunca escondido
- **WHEN** uma das edições de um programa está em conflito (âmbar)
- **THEN** esse chip aparece visível com glifo ⚠ mesmo que outras edições estejam colapsadas

### Requirement: Modal de progresso de gravação

Entre Confirmar e Relatório SHALL existir um modal de progresso (`modal-progress`) com barra animada (`--accent` sobre track `--sec-tint`) e contador "Gravando N de N programas", bloqueando interação até concluir.

#### Scenario: Gravação com progresso
- **WHEN** o usuário confirma o Executar
- **THEN** aparece o modal de progresso animando "Gravando N de N" antes de abrir o relatório

