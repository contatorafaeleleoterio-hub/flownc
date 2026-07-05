# Handoff

status: em_andamento
frente: plano-ux-explorer-granular
onde_parou: Concluída etapa C1 (Reescrever selecao e navegacao do explorer)
proxima_etapa: C2 (Reescrever o checkbox toggle da linha)

## Feito nesta sessao
- Concluída a etapa C1 (Reescrever selecao e navegacao do explorer) do roteiro granular.
- Adicionado o slot `selectPrograms(program_ids_json, selected)` à bridge Python `FlowNCBridge` em [web_bridge.py](file:///C:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/ui/web_bridge.py) e criados seus testes unitários em [test_web_bridge.py](file:///C:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/tests/test_web_bridge.py) para suportar seleções e deseleções em lote otimizadas (reduzindo chamadas IPC IPC IPC).
- Adicionado CSS para `.marquee-box` em [01-PAINEL-CONTRATO-VISUAL.html](file:///C:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html).
- Removido o inline `onclick="rowEdit"` do template das linhas em `renderFiles()` para evitar conflito/execução dupla, delegando todas as interações do Explorer para a função centralizada `setupExplorerSelection()`.
- Implementados os comportamentos avançados de cliques do mouse no explorer:
  - Clique simples = seleção única (desmarca outros arquivos e marca o atual).
  - Ctrl+clique = toggle.
  - Shift+clique = seleção de intervalo entre `lastSelectedFi` e a linha clicada.
  - Duplo-clique = abrir arquivo no Editor 2D.
- Implementada a Marquee Selection (caixa de arrasto) para seleção em lote com cálculo dinâmico de interseção retangular e auto-scroll vertical nas bordas superior/inferior do Explorer.
- Implementada a navegação por teclado (ArrowUp e ArrowDown, incluindo Shift+seta para estender a seleção), com foco inteligente que respeita modais, inputs e o editor CodeMirror 6, além de rolagem dinâmica via `scrollIntoView({block: 'nearest'})`.
- Executada a suíte com todos os 259 testes unitários e de QA de UI passando com 100% de sucesso.

## Proximo passo
- Executar a etapa C2 (Reescrever o checkbox toggle da linha) do roteiro granular.
