# Handoff — FlowNC — 2026-07-09 (Sessão de correções do painel)

Status: Correções de layout do Lote/Editor 2D, Report de Bugs, reacomodação de cabeçalho do Editor 2D e alteração do botão de lápis para "Editor2D" concluídos.

Feito nesta sessão:
- Reacomodados os elementos do cabeçalho do Editor 2D (`.ed-top`) dividindo-os em duas sub-linhas flexíveis (`.ed-top-row` e `.ed-row-right`) para caberem sem quebras ou transbordamento em resoluções estreitas (como a gaveta de 35vw).
- Compactados os badges removendo textos redundantes ("Comando:" e "Arquivo:") mantendo apenas as informações e chaves importantes.
- Substituído o botão de texto "📁 Pasta" por um botão de ícone de pasta correspondente (`.tb-ic` com ícone SVG).
- Reduzida a largura padrão do input de Ir para Linha (`#gotoLineInput`) de 95px para 80px e o placeholder simplificado para "Linha...".
- Alterado o botão de ação rápida de linha de programa de ícone de lápis para o texto "Editor2D" (usando a classe `.btn-rowedit.lbl` para dimensionamento automático).
- Sincronizados os estilos de layout de duas linhas e as referências ao botão de linha nos exemplos do catálogo do Design System (`docs/_canonico/03-DESIGN-SYSTEM.html`).
- Todos os 276 testes unitários pytest executados e verdes (zero regressões).

Onde parou: Correções de layout do Editor 2D concluídas.
Próximo passo: Retomar o planejamento de copy da página de vendas ou o backlog técnico de auditoria do painel.
