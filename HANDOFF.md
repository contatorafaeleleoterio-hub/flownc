# Handoff - FlowNC - 05/07/2026

Status: **Tela de boas-vindas redesenhada no contrato visual**

Feito nesta sessão:
- Redesign do modal de primeira execução (boas-vindas) no contrato `01-PAINEL-CONTRATO-VISUAL.html`: logo real no topo, linha de versão profissional ("Versão Demo · Avaliação válida até..."), texto reorganizado com ícones (privacidade + backup), contato discreto no rodapé, botão simplificado "Começar".

Onde parou: modal atualizado no contrato HTML, não portado ao app (o app carrega o HTML via QWebEngine, então já reflete a mudança).
Próximo passo: validar visualmente no app (.exe) e decidir se ajusta algo. Radar: .exe desatualizado (mudanças no contrato HTML desde o último build).
Blockers: nenhum.
Arquivos tocados: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
Retomar com: "continuar"
