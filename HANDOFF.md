# Handoff — FlowNC — 2026-07-09 (Sessão de correções do painel)

Status: Correções de layout do Lote/Editor 2D, Report de Bugs, reacomodação de cabeçalho do Editor 2D, botão "Editor2D" e carregamento assíncrono de pasta com pop-up de progresso concluídos.

Feito nesta sessão:
- Reacomodados os elementos do cabeçalho do Editor 2D (`.ed-top`) dividindo-os em duas sub-linhas flexíveis (`.ed-top-row` e `.ed-row-right`) para caberem sem quebras ou transbordamento em resoluções estreitas (como a gaveta de 35vw).
- Compactados os badges removendo textos redundantes ("Comando:" e "Arquivo:") mantendo apenas as informações e chaves importantes.
- Substituído o botão de texto "📁 Pasta" por um botão de ícone de pasta correspondente (`.tb-ic` com ícone SVG).
- Reduzida a largura padrão do input de Ir para Linha (`#gotoLineInput`) de 95px para 80px e o placeholder simplificado para "Linha...".
- Alterado o botão de ação rápida de linha de programa de ícone de lápis para o texto "Editor2D" (usando a classe `.btn-rowedit.lbl` para dimensionamento automático).
- Sincronizados os estilos de layout de duas linhas e as referências ao botão de linha nos exemplos do catálogo do Design System (`docs/_canonico/03-DESIGN-SYSTEM.html`).
- Implementado modal/overlay de carregamento de pasta (`#loading-overlay`) com visual estético similar ao Splash e barrinha de progresso pulsante.
- Implementado o carregamento de arquivos de pasta assíncrono em background (via Thread secundária conectada a sinal `_folderLoaded` na bridge Python), impedindo o travamento da interface e inicializações inválidas de timers.
- Atualizados testes unitários em `flownc/tests/test_web_bridge.py` para processar eventos e aguardar a thread de background.
- Todos os 276 testes unitários pytest executados e verdes (zero regressões).

Onde parou: Funcionalidades concluídas com sucesso.
Próximo passo: Retomar o planejamento de copy da página de vendas ou o backlog técnico de auditoria do painel.
