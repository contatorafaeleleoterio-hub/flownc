# I7 — Reformular barra de busca e substituição do Editor

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** E — Editor e Acabamento
**Referência no PLAN.md:** C7 · `editor-busca-substituir`
**Change OpenSpec:** não criada ainda

---

## O que é

O painel do Editor tem hoje dois problemas: a barra de busca é confusa (botões separados, modo "um a um" pouco claro) e existe um bug onde o campo de aviso pisca ou ocupa espaço vazio desnecessário. Tudo isso vai ser reformulado em uma barra compacta e clara, e o botão "Salvar" vai ser reposicionado para ficar colado acima do texto sendo editado.

## O que vai mudar no app

- Barra de busca compacta: campo de busca + contador "3/12" + setas para navegar + botão Substituir + botão Substituir todos
- Botão "Um a um" removido (vira o modo padrão da barra)
- "Inserir bloco" vai para uma área separada na tela
- Área de aviso com altura fixa (não empurra o layout)
- Botão "Salvar" saindo do cabeçalho e indo para uma barra própria colada acima do editor

## Quando está pronto

Abrir um arquivo no Editor, buscar um código, ver o contador "X/Y" aparecer, navegar com as setas, e o Salvar estar colado acima da caixa de texto.

## Referências

- PLAN.md: seção C.2, linha C7
- Código atual: `flownc/ui/editor_panel.py`
