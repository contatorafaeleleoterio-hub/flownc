# Handoff — FlowNC — 2026-07-06 (Sessão 13)

Status: **CONCLUÍDO** ✅ Página de Vendas v2 atômica publicada. Build de lançamento gerado e validado.

Feito nesta sessão:
- Desenvolvido `site/v2/mobile.html` e `site/v2/js/mobile.js` com a copy e imagens correspondentes da v2.
- Adicionado redirecionamento dinâmico e bidirecional de viewport móvel no `<head>` de `index.html` e `mobile.html`.
- Removidas as tags `noindex, nofollow` da sandbox e executada a **Troca Atômica (S8)** promovendo o site v2 para a raiz de produção (`site/index.html`, `site/mobile.html`, `site/style.css` etc.).
- Atualizada a imagem do Pilar 1 para a versão com crop de zoom (`zoom-pilar-1`) na index.html e mobile.html v2.
- Gerado novo build do executável portátil (`FlowNC.exe` na pasta `flownc/dist/`) via `build_exe.ps1` sincronizado ao contrato do painel atualizado.
- Validação executada: pytest (276/276 testes verdes), ruff (limpo), mypy (sem novos erros) e porteiro `verificar_projeto.py` retornando projeto OK.

Onde parou: Página de vendas v2 publicada e executável compilado.
Próximo passo: Seguir para o **PLANO-04** (Melhorias do Painel) ou priorizar novos itens de UX Explorer pendentes (ex.: G1 - migrar índice de máquinas para MAQ-01..05).
Retomar com: "continuar"
