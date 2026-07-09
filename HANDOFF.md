# Handoff — FlowNC — 2026-07-09 (Sessão de correções do painel)

Status: Correções de layout do Lote/Editor 2D e Report de Bugs integrados e verdes (zero falhas no pytest).

Feito nesta sessão:
- Removido `transform: scale(1.005)` no hover das linhas de programa (`.exprow`) e adicionado `overflow-x: hidden` a `.explorer-wrap` para eliminar o scroll lateral indesejado da Área de Trabalho.
- Removida a máquina "Torno Nardini" da base de dados ativa (`index.json`) e do mockup do seletor da UI, definindo "Centro Romi D800" como ativa padrão.
- Restaurado `web_bridge.py` para a versão verde del commit `32bef7b` (todas as regressões resolvidas, 276 testes pytest verdes).
- Implementado modal de Report de Bugs (`#modal-bugreport`) no HTML canônico e de distribuição, com bridge `reportBug` e envio de fila local.
- Corrigido bug crítico de rede: injetado header `User-Agent: FlowNC-Desktop/{versao}` em `bug_report.py` para evitar que a Cloudflare bloqueie os envios com erro 403 (User-Agent Blocked / Código 1010). Testado com sucesso (HTTP 200).
- Redimensionada a gaveta do Editor 2D (`.editwrap`) para `35vw` (35% da tela) e a lista de programas (`.file-list-wrap`) para `flex: 1` (ocupando o restante 65%).
- Todas as alterações visuais e de dados aplicadas no código-fonte e no runtime do executável `dist/FlowNC/` sem precisar recompilar.

Onde parou: Bugs corrigidos, layout do editor ajustado a 35% e Report de Bugs integrado.
Próximo passo: Retomar o planejamento de copy da página de vendas (etapa 11) ou prosseguir com o backlog técnico de auditoria.
