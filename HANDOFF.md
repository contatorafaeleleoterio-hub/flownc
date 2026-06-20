# Handoff — FlowNC — 2026-06-20

Status: Design System — documentação consolidada (DS + mapa de elementos espelhando o HTML) · próxima sessão = adicionar os faltantes ao HTML

Feito nesta sessão:
- Criado `docs/DESIGN-SYSTEM.md` (v1.1.0) — referência escrita extraída do contrato `mockups/design-system.html`: princípio, todos os tokens dos 2 temas, fundações, tipografia, botões, componentes, "não usar", Vendas e regras de marca/favícon.
- Adicionada **§3.1 Regra de proporção** (obrigatória): nunca dimensionar no olho/%; sempre usar medida já padronizada (campo = largura 190px / altura 40px; campos não esticam; painel = largura cheia, conteúdo é que tem tamanho próprio).
- Ajuste no HTML: campos "de → para" da seção recolhível deixaram de esticar (`1fr`) → largura padrão **190px** alinhada à esquerda (`.field`).
- Criado `docs/MAPA-ELEMENTOS.md` (v2.0.0) — **espelho fiel do HTML** (fonte da verdade): Parte 1 = itens presentes no HTML, na ordem, descritos exatamente (classe+estados reais); Parte 2 = itens que **faltam adicionar** ao HTML (referência).

Onde parou: mapa reconciliado com o HTML; Parte 2 lista todos os faltantes.
Próximo passo: **adicionar os elementos faltantes (Parte 2 do `MAPA-ELEMENTOS.md`) ao `mockups/design-system.html`** — o Mestre vai conduzir quais entram. Ao adicionar, reconciliar o mapa (mover de ⛔ para ✅).
Blockers: nenhum. Dívida antiga mantida: paleta do app (`flownc/ui/theme.py`+`style.qss`) ainda na cor antiga — portar só depois do DS fechar.
Arquivos tocados: `mockups/design-system.html`, `docs/DESIGN-SYSTEM.md` (novo), `docs/MAPA-ELEMENTOS.md` (novo).
Retomar com: "continuar"
