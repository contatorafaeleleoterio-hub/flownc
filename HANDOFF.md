# Handoff — FlowNC — 2026-06-19

Status: Design System — auditoria feita + Etapa 1/4 (paleta) implementada · aguardando "pode seguir" p/ Etapa 2

Feito nesta sessão:
- Auditoria multi-lente de `mockups/design-system.html` (6 lentes, ~50 achados): bugs, tokens órfãos/inconsistentes, paridade claro/escuro, acessibilidade/contraste, completude vs app, estados faltantes (pop-up/carregando/salvando).
- Decisões do Mestre: (1) revisar a PALETA INTEIRA com harmonia de cores alinhada à logo + acessível; (2) escopo TOTAL (incluir componentes reais do app).
- Etapa 1 IMPLEMENTADA: nova paleta claro/escuro — laranja da marca = ação com TEXTO ESCURO `--on-accent #21130A` (passa AA); neutros frios harmônicos com o azul; foco em azul; semânticos distintos; tokens novos (scrim, shadow-2, on-accent/on-sec/on-err, info, motion --t*, brand-bg-dark). Bugs corrigidos: copiar-HEX com fallback (não finge sucesso), `.swatch` duplicado unificado, mapeamento das abas (data-v=app), contorno no knob do toggle, raios/sombras→token, 2 pretos (#0A0E14/#0A0E1A) unificados.
- Backup do original: `C:\Users\USUARIO\Desktop\FlowNC_design-system_ORIGINAL_2026-06-19.html`.

- **Escopo do DS redefinido pelo Mestre:** DS = só regras de COR + BOTÕES + COMO CADA ITEM SE COMPORTA. Pop-up/carregando/skeleton/toast saem do DS (viram camada de tela no mockup).
- Criado **`docs/DS-PENDENCIAS.md`** — checklist completo do que falta para fechar o DS, em 4 frentes (1: estados de cada item · 2: sistema de ícones · 3: componentes do app a catalogar · 4: acessibilidade básica). Próxima sessão = Mestre percorre item a item e define cada um.

Onde parou: pendências do DS documentadas; aguardando próxima sessão para o Mestre definir item a item.
Próximo passo: abrir `mockups/design-system.html` + `docs/DS-PENDENCIAS.md` lado a lado; percorrer Frente 1→4 definindo cada item; ao fechar tudo → DS=FECHADO → refinar `docs/PROPOSTA-REDESIGN-LOTE.md` → mockup das 5 telas do Lote.
Blockers: paleta do app (`flownc/ui/theme.py`) ainda na cor antiga = dívida de sincronia a quitar DEPOIS que o DS fechar (regra MOCKUP PRIMEIRO).
Arquivos tocados: `mockups/design-system.html`.
Retomar com: "continuar" (ou "pode seguir" p/ Etapa 2)
