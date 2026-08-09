# I10 — Favicon/ícone do app a partir do elemento da logo

> **Status:** ⏸️ Deixar para o final (acabamento). Decisão do Mestre em 2026-06-17.

## O quê
Definir o **favicon / ícone do app** (janela, barra de tarefas, `.exe`, `.ico`) usando **apenas o elemento gráfico** que compõe a logo FlowNC — as **linhas/seta estilizadas** (bloco à direita do wordmark), isolado do texto "FlowNC".

## Regras
- **Usar a fonte oficial da logo** (arquivo de alta resolução / vetor fornecido), **não** prints de tela nem imagens de baixa qualidade coladas no chat.
- Extrair só o **símbolo** (as linhas/seta), sem o wordmark, para funcionar bem em tamanho pequeno.
- Gerar `.ico` multi-resolução (16, 32, 48, 256 px) e o que mais o empacotamento exigir.
- Aplicar em: ícone da janela (`setWindowIcon`), `flownc/assets/logo/flownc.ico` e referência no `FlowNC.spec` (PyInstaller).
- Manter a paleta da marca (azul); não recolorir.

## Critério de conclusão
- `flownc/assets/logo/flownc.ico` regenerado a partir do símbolo oficial.
- App e `.exe` exibindo o novo ícone (janela + barra de tarefas + arquivo).

## Por que no final
É acabamento visual; não bloqueia o núcleo funcional nem o redesign. Só depois que o resto estiver pronto.
