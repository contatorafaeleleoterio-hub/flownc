# Handoff

status: em_andamento
frente: plano-ux-explorer-granular
onde_parou: Concluída etapa B2 (Mover avisos para coluna propria)
proxima_etapa: B3 (Reposicionar Editar e Excluir na linha)

## Feito nesta sessao
- Concluída a etapa B2 (Mover avisos para coluna propria) do roteiro granular.
- Movido o elemento `warnBadge` no visual contract [01-PAINEL-CONTRATO-VISUAL.html](file:///C:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html) para ser renderizado antes do nome do arquivo (`.mono`), respeitando a anatomia oficial de `.nm-line` do Design System.
- Removida a propriedade `margin-left: 6px;` do `.warn-badge` no CSS do contrato visual, permitindo o espaçamento nativo do `gap: 9px` do flexbox.
- Executada a suíte de testes com sucesso (258 testes pytest + 17 testes de interface QA aprovados sem nenhuma falha ou regressão).

## Proximo passo
- Executar a etapa B3 (Reposicionar Editar e Excluir na linha) do roteiro granular.
