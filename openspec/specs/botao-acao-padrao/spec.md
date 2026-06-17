# botao-acao-padrao Specification

## Purpose
TBD - created by archiving change padronizar-cartoes-e-acoes. Update Purpose after archive.
## Requirements
### Requirement: Botão de ação padronizado
O sistema SHALL disponibilizar um componente único para botões de ação (Editar, Duplicar e Excluir) com ícone vetorial e texto, com estilização consistente via QSS.

#### Scenario: Botão é desenhado com ícone e texto correspondentes
- **WHEN** o botão de ação do tipo "edit" é instanciado
- **THEN** ele exibe o ícone de lápis correspondente e o texto "Editar"

#### Scenario: Botão de excluir usa cor de alerta/perigo
- **WHEN** o botão de ação do tipo "del" é instanciado
- **THEN** ele exibe o ícone de lixeira correspondente, o texto "Excluir" e usa a cor de perigo/alerta (danger) do sistema

