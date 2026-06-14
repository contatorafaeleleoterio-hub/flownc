## Context

A `LoteScreen` adiciona os dois painéis a um `QHBoxLayout` com `stretch=12` (Programas) e
`stretch=13` (Lote de edições) e ambos com `QSizePolicy.Expanding`. Mesmo assim, no app o
painel esquerdo aparece bem mais largo que o direito (com o vão/desbalanceamento da captura).

Causa provável: o `stretch` do Qt só distribui o espaço **extra**; a largura mínima de cada
painel vem do `minimumSizeHint` do seu conteúdo. O cabeçalho do painel Programas tem uma
fileira larga de botões ("↻ Atualizar", "Marcar todos", "Desmarcar selecionados",
"+ Adicionar programa(s)…") que impõe uma **largura mínima maior que a metade da tela**. O Qt
honra esse mínimo e dá ao painel esquerdo mais que 50%, encolhendo o direito — divergindo do
mockup, onde o flexbox divide ~50/50 e o conteúdo do cabeçalho pode encolher/quebrar.

## Goals / Non-Goals

**Goals:**
- Os dois painéis da tela Lote dividem a largura ~50/50, preenchendo a linha, só com o gutter
  de 16px — igual ao mockup (contrato).
- A correção sobrevive ao redimensionar a janela (responsivo, sem largura fixa mágica).

**Non-Goals:**
- Não alterar o mockup (já está correto).
- Não redesenhar o cabeçalho do painel Programas além do necessário para ele poder encolher.
- Não mexer em `core/`.

## Decisions

- **Reduzir a largura mínima do painel esquerdo** para que ela não ultrapasse a metade: fazer a
  fileira de ações do cabeçalho do `ProgramListV4` poder encolher (ex.: permitir que os botões
  quebrem/encolham, reduzir rótulos, ou pôr as ações num container que não force o mínimo). Assim
  o `stretch` volta a mandar na divisão.
- **Igualar a divisão** dos dois painéis para ~50/50 (stretch 1/1, mantendo `Expanding` nos dois),
  espelhando o mockup. (No mockup atual é 12/13 ≈ 48/52; alinhar ambos ao mesmo alvo na revisão.)
- Validar visualmente abrindo o app e comparando com o mockup lado a lado.

## Risks / Trade-offs

- **Risco:** encolher demais o cabeçalho esquerdo pode espremer os botões em telas pequenas.
  Mitigação: testar no mínimo suportado (~1180px) e deixar os botões quebrarem em vez de cortar.
- **Trade-off:** se a divisão virar 50/50 exata, difere levemente do 12/13 atual do mockup —
  decisão do Mestre na revisão (alinhar mockup e app no mesmo número).
