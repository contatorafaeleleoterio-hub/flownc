# Handoff — FlowNC — 03/07/2026 (sessão 2)

Status: **3 requisições de UX do Editor concluídas e homologadas (DS v2.16.0).**

Feito nesta sessão:
- Req.1 (Editor 2D): numeração de linhas realinhada (removido padding vertical duplicado em `.cm-gutters`); duplo clique agora seleciona o código CNC inteiro (ex.: `X-10.5`) via handler `dblclick` no CodeMirror.
- Req.2 (Snippets): favoritos com estrela SVG (padrão funcional do DS, `currentColor`); favoritados fixos no topo em bloco "★ Favoritos" (famílias e busca); persistência localStorage por código+conteúdo. DS 03 (CSS+amostra) e 04 (v2.15.0).
- Req.3 (CodeCombo/Lote): seta reabre SEMPRE a lista completa mesmo com campo preenchido (filtro só ao digitar); favoritos também na gaveta (`.cc-favbtn`/`.cc-grp-fav`, localStorage `flownc.favCodes`); grupo vazio não renderiza. DS 04 v2.16.0.
- Homologação: ruff limpo, 250 testes verdes, smoke real no Chrome (lista completa com G54 preenchido; G55 favoritado aparece 1º; sem erros de console). Erros de mypy existentes são pré-existentes (tools/tests).

Onde parou: as 3 requisições aprovadas pelo Mestre; tudo no contrato 01 + DS 03/04 (nenhum Python tocado).

Próximo passo: gerar novo .exe quando o Mestre pedir (HTML embutido precisa do build para valer no executável). Frente de lançamento continua: plano de execução da página de vendas (ver handoff anterior no git).

Blockers: Gmail do Mestre pendente (frente de lançamento).

Arquivos tocados: docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html, 03-DESIGN-SYSTEM.html, 04-DESIGN-SYSTEM.md.

Retomar com: "continuar"
