# tela-lote-layout Specification

> ⚠ **DESATUALIZADO** — Esta spec descreve a proporção fixa 50/50 entre os painéis.
> O redesign (change `mockup-redesign-lote`) substitui por **divisória arrastável (splitter)** com coluna esquerda maior por padrão.
> Esta spec será atualizada pela change **C1** na FASE 2. Não usar como referência de design — o painel está em (re)definição na FASE 1 (ver `PLAN.md` + `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md`).

## Purpose
TBD - created by archiving change lote-corrigir-vao-paineis. Update Purpose after archive.
## Requirements
### Requirement: Painéis da tela Lote dividem a largura igual ao mockup

A tela de Lote SHALL adotar a estrutura de zonas do WSD v2.0 refinado, no lugar da divisão 50/50 de painéis do v4: topbar global (54px) · menu lateral retrátil (`sbnav`, ~232px, recolhe a 60px) · **Editor de Lote no topo central** · **Área de Trabalho** (Explorer denso) abaixo · **painel direito deslizante** (~½ tela, recolhido por padrão) · **rodapé de resumo** (72px, largura total). O conteúdo central SHALL ter largura máxima ~1240px centralizada, com vazios nas extremidades em telas largas.

#### Scenario: Zonas em largura normal
- **WHEN** a tela Lote é exibida numa janela de largura típica
- **THEN** aparecem topbar, menu lateral, Editor de Lote no topo, Área de Trabalho abaixo e rodapé de resumo, com o conteúdo central limitado a ~1240px

#### Scenario: Painel direito recolhido por padrão
- **WHEN** a tela Lote é aberta sem ação no painel direito
- **THEN** o painel direito permanece recolhido; ao abrir (lápis ou Importar), desliza da direita ocupando ~½ da largura com scrim leve

#### Scenario: Menu lateral retrátil
- **WHEN** o usuário recolhe o menu lateral
- **THEN** ele reduz para ~60px (só ícones) e o estado recolhido é lembrado

### Requirement: Lista de Programas (ProgramListV4) no estilo Windows Explorer

A Área de Trabalho SHALL ser um Explorer denso de **linha única** por programa: checkbox · nome em mono · **chips de edição logo após o nome** · modificado · tamanho · editar (lápis). SHALL NOT haver caminho por linha (a pasta-fonte aparece uma vez no topo) nem ação de excluir na linha. A toolbar da Área de Trabalho SHALL NOT exibir botão global "Aplicar aos marcados". O **contador de seleção** SHALL viver no cabeçalho da tabela. As colunas Modificado/Tamanho SHALL se esconder em telas estreitas. O componente de linha de programa SHALL ser unificado e reutilizado em diferentes visualizações (Área de Trabalho, acordeão de edição e verificação) com estados/propriedades adaptáveis.

#### Scenario: Linha única densa sem botão aplicar global
- **WHEN** a Área de Trabalho é renderizada com programas importados
- **THEN** cada programa ocupa uma linha com checkbox, nome mono, chips após o nome, modificado, tamanho e ação Editar, e a toolbar da Área de Trabalho não exibe o botão global "Aplicar aos marcados"

#### Scenario: Colunas escondem em tela estreita
- **WHEN** a janela fica estreita
- **THEN** as colunas Modificado e Tamanho se ocultam, preservando nome e chips

### Requirement: Ações inline em edições órfãs (sem programas)

Quando uma edição em lote configurada não possuir programas associados (estado órfão), o cartão correspondente no app físico SHALL exibir um aviso indicando a ausência de programas acompanhado de dois botões inline de ação rápida:
1. **Atribuir marcados**: Associa imediatamente todos os programas atualmente marcados na Área de Trabalho a esta edição.
2. **Remover edição**: Exclui definitivamente a edição em lote.

#### Scenario: Atribuir marcados com sucesso
- **WHEN** o operador clica no botão "Atribuir marcados" em um cartão de edição órfã enquanto possui 3 arquivos selecionados na Área de Trabalho
- **THEN** a edição recebe a associação dos 3 arquivos correspondentes e sai do estado órfão

#### Scenario: Remover edição órfã
- **WHEN** o operador clica no botão "Remover edição" em um cartão de edição órfã
- **THEN** a edição correspondente é excluída do lote e o cartão desaparece da interface

