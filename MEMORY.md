# Memoria do Projeto

## Indice

- **Plano único e canônico: `PLAN.md` (raiz)** — segue só ele. Laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` = só referência detalhada.
- Estado atual e próximos passos: `HANDOFF.md` + `docs/_canonico/CONTEXTO-FLOWNC.md`
- **Novo plano de descoberta do painel:** `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md` — organiza a criação da próxima proposta de interação antes de qualquer mockup novo.
- **Mestre da Fase 1:** `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md` — documento consolidado para executar/revisar a descoberta sem abrir os 6 insumos separados; manter a sincronia com `CONTEXTO-FLOWNC.md` and `PLAN.md`.
- **Design System aprovado:** `docs/_canonico/design-system.html` — contrato absoluto; catálogo da área App já reconciliado ao padrão de ícones funcionais nomeados/monocromáticos; a aba Marca usa o ativo oficial da logo (`flownc/assets/brand/`), não mais recriação CSS. **(Atualização 2026-06-23: Adicionado o componente `.exprow-expand`, chips `.chip-action`, tabela de 6 colunas, realce de sintaxe G-code; refinada a responsividade do grid da tabela e adicionado suporte a foco nativo `:focus-visible` em botões, abas, selects e inputs, além de marcação WAI-ARIA no modal).**
- **Logomarca = ativo oficial (2026-06-21):** `flownc/assets/brand/` (`logo_flownc.png` 1200×186 · `.svg` · `.b64.txt` · `marca_velocidade.png` 3 barras · `flownc.ico` · `tokens.json` · `README.md`), derivado **pixel-a-pixel** da arte `docs/logo/logo FlowNC.jpeg` por `flownc/tools/gera_brand.py`. **Proibido recriar/redesenhar — copiar o ativo** (regra em CONTEXTO §14). App segue usando o antigo `assets/logo/` (não unificado). **A arte-fonte `docs/logo/logo FlowNC.jpeg` é insumo crítico — não deletar** (já foi deletada por engano e restaurada do git). No design system a aba virou **"Manual identidade visual"**; exibir a logo sempre com `max-height` (proporção real larga 6,45:1), **nunca `height` fixo** (achata).
- Decisoes travadas: `docs/_canonico/DECISOES.md`
- **Documentação organizada por ciclo de vida (2026-06-20):** contratos protegidos em `docs/_canonico/` (não mudar sem autorização — `LEIA-ME.md`); vivos em `docs/operacional/` (HISTORICO-VERSOES) e na raiz (`PLAN.md`, `HANDOFF.md`, `CONTRIBUTING.md`); índice em `docs/README.md`. **Contrato visual = só o design system.**
- OpenSpec: change `nova-proposta-painel` criada e pronta para apply. **(Atualização 2026-06-23: Direção do painel lote WSD v2.0 aprovada e docs canônicos alinhados; pronto para propor e construir o mockup final painel_final_aprovado.html).**
- **(2026-06-24) Mockup refinado aprovado + port APROXIMADO reprovado → refac fiel:** contrato visual final = `docs/operacional/refino-painel/mockup-refinado.html` + `HANDOFF-PAINEL-REFINADO.md`. Change `portar-painel-refinado-app` (propose) implementada Seções 0–8 (197 testes verdes), mas como **restyle dos widgets v4** → ficou divergente do mockup; Mestre reprovou. **Próxima sessão = refinamento: reconstruir shell + Lote do zero, aposentar widgets v4, componentes novos fiéis** — plano em `docs/operacional/refino-painel/PLANO-REFAC-DESIGN-FIEL.md`. Lição em `LESSONS.md` (2026-06-24).

## Nota

O produto agora se chama FlowNC. A pasta de codigo e `flownc/`, com venv
recriado a partir de `requirements.lock`.
