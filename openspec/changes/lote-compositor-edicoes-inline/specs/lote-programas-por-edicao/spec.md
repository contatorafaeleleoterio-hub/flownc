## ADDED Requirements

### Requirement: Painel de edição prioriza a largura sobre o de programas

A tela Lote SHALL distribuir a largura entre os dois painéis priorizando o painel direito
(**Lote de edições**), onde ocorrem configurações, conferência e ações. O painel direito SHALL ser
**mais largo** que o painel esquerdo (**Programas**), que SHALL permanecer mais compacto por ter
função estática (seleção de arquivos). A proporção de `stretch` SHALL favorecer o painel direito.

#### Scenario: Painel de edição mais largo que o de programas

- **WHEN** a tela Lote é exibida
- **THEN** o painel direito (Lote de edições) ocupa mais largura que o painel esquerdo (Programas)

#### Scenario: Painel de programas permanece compacto e utilizável

- **WHEN** a tela Lote é exibida com a lista de programas carregada
- **THEN** o painel esquerdo continua exibindo nome, data e tamanho dos programas de forma legível, mesmo mais estreito

## MODIFIED Requirements

### Requirement: Contagem de programas e dropdown no cartão

O sistema SHALL exibir, na ponta direita de cada cartão de edição, a **contagem de programas** da
edição (ex.: "3 programas") como um controle clicável com indicador de expansão (caret ▾/▴). Clicar
SHALL **expandir uma área dentro do próprio cartão** (acordeão), ocupando **toda a largura da linha**
e listando os programas daquela edição (nome em fonte monoespaçada, um por linha). Expandir SHALL
**aumentar a altura do cartão**, empurrando os cartões seguintes para baixo; recolher SHALL voltar o
cartão ao tamanho original, ocultando a lista. O sistema NOT SHALL usar uma caixa flutuante (popup)
para essa lista. O cartão SHALL manter também as ações **⧉ duplicar** e **✕ excluir** a edição.

#### Scenario: Cartão mostra a contagem

- **WHEN** uma edição com 3 programas é exibida no lote
- **THEN** o cartão mostra "3 programas" com caret na ponta direita, ao lado de ⧉ e ✕

#### Scenario: Expandir abre a lista dentro do cartão

- **WHEN** o operador clica na contagem de programas de um cartão
- **THEN** a linha do cartão cresce em altura e exibe, em largura total, a lista dos programas daquela edição (um por linha), empurrando os cartões seguintes para baixo

#### Scenario: Recolher volta ao tamanho original

- **WHEN** o operador clica novamente na contagem de um cartão expandido
- **THEN** a lista some e o cartão volta à altura original

#### Scenario: Sem popup flutuante

- **WHEN** o operador expande a lista de programas de uma edição
- **THEN** a lista aparece embutida no cartão (acordeão), não numa caixa flutuante separada

#### Scenario: Excluir o cartão remove a edição inteira

- **WHEN** o operador clica em ✕ no cartão
- **THEN** a edição é removida do lote e os cartões restantes são renumerados

### Requirement: Remover programa de uma edição com desfazer

Cada item da lista expandida de programas SHALL ter um botão **✕** para removê-lo da edição. Ao
clicar em ✕, o item SHALL ficar **riscado** e o botão SHALL virar **"desfazer"**, permitindo
restaurar o programa. A remoção SHALL ser efetivada no conjunto da edição ao **recolher** a área
expandida; itens riscados não desfeitos SHALL sair do conjunto. A contagem do cartão SHALL refletir
o novo total.

#### Scenario: Remover risca e oferece desfazer

- **WHEN** o operador clica no ✕ de um programa na lista expandida
- **THEN** o programa fica riscado e o botão vira "desfazer"

#### Scenario: Desfazer restaura o programa

- **WHEN** o operador clica em "desfazer" de um programa riscado
- **THEN** o programa volta ao normal e permanece no conjunto da edição

#### Scenario: Recolher efetiva as remoções

- **WHEN** o operador risca 1 programa e recolhe a área expandida sem desfazer
- **THEN** esse programa sai do conjunto da edição e a contagem do cartão diminui
