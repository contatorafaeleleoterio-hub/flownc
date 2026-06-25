## Why

Esta alteração garante que todos os componentes visuais do FlowNC (como botões e rótulos) sigam estritamente o design system, eliminando cores hexadecimais literais e estilos inline divergentes nos arquivos Python e estendendo a consistência visual em toda a interface do usuário do v4.

## What Changes

- Auditoria e remoção de qualquer estilo inline que utilize valores de cores ou fontes literais divergentes do design system.
- Padronização de botões e rótulos para usar exclusivamente os tokens definidos em `theme.py` ou os seletores globais em `style.qss`.
- Confirmação de que o visual das telas permaneceu intacto e perfeitamente aderente ao design system.

## Capabilities

### New Capabilities
<!-- None -->

### Modified Capabilities
- `fundacao-visual`: Garantir a aplicação estrita de tokens de design em todos os componentes para conformidade total.

## Impact

- `flownc/ui/`: Varredura e padronização visual em todos os arquivos de telas e componentes.
- `flownc/ui/style.qss`: Consolidação de estilos se necessário.
