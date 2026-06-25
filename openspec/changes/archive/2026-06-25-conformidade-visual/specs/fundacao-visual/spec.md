# fundacao-visual Specification

## ADDED Requirements

### Requirement: Aplicação estrita de estilos baseados em tokens
O sistema SHALL garantir que todos os componentes de UI em telas personalizadas do FlowNC utilizem exclusivamente as cores e fontes de `theme.py` ou seletores centralizados de `style.qss`, sem hardcode de cores hexadecimais literais nos métodos `setStyleSheet` inline do código Python.

#### Scenario: Varredura de estilos inline valida tokens
- **WHEN** as telas do FlowNC são inspecionadas em busca de estilos inline
- **THEN** nenhuma instrução `setStyleSheet` no código Python utiliza valores hexadecimais diretamente, limitando-se a interpolar as constantes correspondentes de `theme.py`
