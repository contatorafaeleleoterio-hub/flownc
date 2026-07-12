# Modo e Escopo (Fase 0)

- **Modo**: Refatoração (Mockup experimental de ponto zero em cópia separada)
- **Escopo**: Área de Trabalho Agrupada por Ponto Zero (Work Offset), incluindo a sub-lateral de seleção de Ponto Zero, os divisores de grupo na lista de arquivos, o drag-and-drop para mover/reordenar arquivos e importar novos itens, a gaveta inline de configurações do programa (Ponto Zero, T/H, RPM, Refrigeração M7/M8/M9, Rotação do Programa) e os modais de execução/relatório.
- **Objetivo de negócio**: Eliminar a necessidade de o operador editar manualmente no G-code os pontos zero de cada arquivo, permitindo agrupá-los visualmente por ponto zero e gerenciar suas propriedades comuns com foco no design, interações dinâmicas e animações fluidas no front-end.
- **Restrições conhecidas**:
  - Não modificar o painel em produção (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`).
  - Desenvolver o mockup em `docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html`.
  - Usar a stack do front-end atual: HTML5, CSS vanilla embutido (ou puxando os mesmos arquivos) e JavaScript nativo de simulação, preservando o Design System v4.0.0 do FlowNC.

## Checklist de saída
- [x] Modo definido explicitamente como Refatoração em cópia separada.
- [x] Escopo tem fronteira clara (limitado ao mockup interativo da área de trabalho agrupada e gaveta inline).
- [x] Objetivo de negócio escrito em 1 frase.
