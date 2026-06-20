# Handoff — FlowNC — 2026-06-20

Status: Design System / Etapa 4 (componentes) em execução — adicionando os faltantes ao `design-system.html` **por blocos com gate**. **3 de 10 blocos** feitos.

Feito nesta sessão:
- Validei `docs/MAPA-ELEMENTOS.md` contra o HTML (Parte 1 fiel; 2 correções de precisão: botões "só CTA/Fantasma têm ícone"; Vendas `.vrule.allow/.deny`).
- **Podei a Parte 2 contra o app real** (`flownc/ui`+`core`+`PLAN.md`): de ~45 itens → **28 que o FlowNC usa**; **17 descartados** (date/slider/breadcrumb/paginação/stepper/spinner/skeleton/popover/scrollbar/splitter/textarea/combo-dup/checkbox-indeterminado/chip-filtro/avatar-iniciais/estado-erro-tela/código-inline) numa seção "Avaliado e descartado" no mapa.
- **3 blocos adicionados** (CSS + `<section>` + mapa reconciliado ✅): **B1 Botões** (`.danger-text/.iconly/.cta.two/.tgl/.split/.fab`); **B2 Campos** (`.search/.findbar` n/N/`.spin/.combo` pesquisável); **B3 Seleção** (`.radio/.cbox/.rmchip`).
- Corrigi bug que o Mestre pegou: **colisão de classe `.clear`** (botão limpar herdava a moldura tracejada da área-de-proteção do logo) → renomeado `.clr`.

Onde parou: B3 concluído; aguardando "pode seguir".
Próximo passo: **Bloco 4 · Navegação** (gaveta retrátil, top bar, abas com sublinhado, menu de contexto). Depois: 5 Listas/cartões · 6 Feedback · 7 Editor · 8 Utilitários · 9 Ícones · 10 Acessibilidade.
Blockers: **decisão de cor pendente** — radio/checkbox marcados: o DS unificou em **laranja** (regra "laranja=seleção"); o app usa **verde** (checkbox) / **slate** (radio). Mestre decide manter laranja ou voltar o verde no checkbox.
Arquivos tocados: `mockups/design-system.html`, `docs/MAPA-ELEMENTOS.md`.
Retomar com: "continuar"
