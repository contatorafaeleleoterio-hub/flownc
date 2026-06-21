# tela-lote-layout Specification

> ⚠ **DESATUALIZADO** — Esta spec descreve a proporção fixa 50/50 entre os painéis.
> O redesign (change `mockup-redesign-lote`) substitui por **divisória arrastável (splitter)** com coluna esquerda maior por padrão.
> Esta spec será atualizada pela change **C1** na FASE 2. Não usar como referência de design — o painel está em (re)definição na FASE 1 (ver `PLAN.md` + `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md`).

## Purpose
TBD - created by archiving change lote-corrigir-vao-paineis. Update Purpose after archive.
## Requirements
### Requirement: Painéis da tela Lote dividem a largura igual ao mockup

Na tela Lote do app, os painéis Programas (esquerda) e Lote de edições (direita) MUST dividir a
largura disponível em proporção ~50/50, preenchendo a linha, com apenas o espaçamento de 16px
entre eles — sem faixa vazia central — espelhando `mockups/painel-final.v4.html`.

#### Scenario: Janela em largura normal
- **WHEN** a tela Lote é exibida numa janela de largura típica
- **THEN** cada painel ocupa aproximadamente metade da largura, sem vão de fundo aparecendo no meio

#### Scenario: Cabeçalho do painel Programas não força mais que a metade
- **WHEN** o painel Programas tem sua fileira de botões de ação no cabeçalho
- **THEN** essa fileira não impõe uma largura mínima maior que a metade da tela
- **AND** o painel direito mantém sua metade ao redimensionar a janela

### Requirement: Lista de Programas (ProgramListV4) no estilo Windows Explorer
A lista de programas no painel da esquerda (ProgramListV4) SHALL ser organizada em colunas no estilo do Windows Explorer (Nome, Tamanho, Data de Modificação). As ações associadas a cada arquivo na lista SHALL ser "Editar" (que substitui o antigo "Abrir") e SHALL NOT haver ação de "Excluir" (lixeira) diretamente na lista de arquivos.

#### Scenario: Visualização da lista estilo Explorer
- **WHEN** a lista de programas é renderizada
- **THEN** ela exibe colunas detalhadas de Nome, Tamanho e Data de Modificação para cada arquivo

#### Scenario: Ação de arquivo na lista de programas
- **WHEN** o usuário passa o mouse ou interage com um arquivo na lista
- **THEN** ele vê a ação "Editar" e nenhuma ação "Excluir" está presente

