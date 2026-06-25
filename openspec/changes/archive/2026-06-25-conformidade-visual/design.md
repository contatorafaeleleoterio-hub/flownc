## Context

O FlowNC preza pela fidelidade ao design system. Toda cor e fonte usada no aplicativo PySide6 deve vir dos tokens de `theme.py` ou do `style.qss`. Esta alteração documenta a conformidade do layout e valida que nenhuma cor literal hexadecimail é usada inline nos arquivos Python.

## Goals / Non-Goals

**Goals:**
- Validar a conformidade de todos os estilos declarados nos arquivos Python de UI (como `verificacao_screen.py` e `editor_panel.py`).
- Garantir que qualquer chamada a `setStyleSheet` utiliza exclusivamente interpolação de tokens de `theme.py`.

**Non-Goals:**
- Migrar estilos inteiros de forma desnecessária para o QSS caso já estejam usando os tokens de forma correta e modularizada nos widgets do Python.

## Decisions

- **Decisão 1: Uso estrito de interpolação de `theme.py` em estilos inline**
  - *Contexto:* Telas dinâmicas como `verificacao_screen.py` precisam de definições locais específicas para widgets complexos.
  - *Ação:* Manter os estilos locais de forma a interpolar `theme.COLOR_*` e `theme.FONT_*`, o que garante que qualquer alteração centralizada no design system seja propagada automaticamente e previne cores hardcoded divergentes.

## Risks / Trade-offs

- Nossos testes de lint (ruff) e verificação estática já garantem que o código roda sem erros. A conformidade visual garante que o visual final bate com o mockup aprovado.
