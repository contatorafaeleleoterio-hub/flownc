# Handoff — FlowNC — 2026-06-28 (Editor 2D no contrato)
Status: Editor 2D integrado ao contrato `01` + componentes catalogados no DS

Feito nesta sessão:
- Editor 2D desenhado/refinado/aprovado via mockups (`docs/PLANEJAMENTO/`) e **integrado ao contrato `01`**: abre como **gaveta dentro do Lote** (caneta ✎) com coreografia — compositor sobe/some, lista estreita pra esquerda, editor entra deslizando, **laranja do menu desliza** (`#navInd`) pra "Editor 2D"; reverte ao fechar.
- **Paleta = segurança:** clicar COPIA (não insere); aplicar exige escolher local no editor (token=substituir · linha=inserir) + **CONFIRMAR** (`.btn-act`/Enter). Código G/M = códigos individuais; ★ Meus snippets salva código editável (ex.: Z50.).
- **Ergonomia:** Salvar/Desfazer/Refazer no **topo-esquerda** do editor; **Salvar acende** (`.ed-save.dirty`) quando há edição; lista vira **navegador** no modo editor (sem checkboxes/"Nada selecionado", clique abre, `.edit-dot` = não-salvo, `.exprow.open` = aberto).
- **DS (`03` + `04` v2.2.0):** catalogados `.btn-act`, `.ed-save`, `.snip.copied`, `.sp-add`, `.exprow.open`/`.edit-dot`, `#navInd`. Corrigida colisão `.btn-save` (editor → `.ed-save`).
- Biblioteca Fanuc real (fresamento) em `docs/PLANEJAMENTO/EDITOR-2D-BIBLIOTECA-FANUC.md`.

Onde parou: contrato `01` coerente (DS = espelho), reaberto no navegador.
Próximo passo: ligar ao **app Python** (o `01` é a UI real no QWebEngine — já reflete; falta semear as bases Operacionais c/ a biblioteca Fanuc + salvar/lista reais). Entrada: `docs/PLANEJAMENTO/00-EDITOR-2D-LEIA-PRIMEIRO.md`.
Blockers: nenhum.
Arquivos tocados: `docs/_canonico/{01-PAINEL-CONTRATO-VISUAL.html, 03-DESIGN-SYSTEM.html, 04-DESIGN-SYSTEM.md}`.
Retomar com: "continuar"
