# Handoff — FlowNC — 03/07/2026 (sessão 4)

Status: **Correções do Editor 2D/Lote homologadas + boot do exe blindado + build novo entregue.**

Feito nesta sessão:
- Verificação geral: Req.1–3 (dblclick seleção inteira, favoritos de snippets, CodeCombo lista completa + favoritos) e itens da sessão 3 confirmados funcionando no navegador.
- Causa raiz do desalinhamento do gutter: o medidor interno do CodeMirror não dispara no bundle — `medirEditor2D()` (2 ciclos de `view.measure()`) no contrato 01; desvio 0px verificado. DS 04 v2.16.1.
- Bug do exe "abriu e fechou + já está aberto": boot gravava ao lado do exe antes do tratador de erros (ZIP não extraído/pasta protegida = morte silenciosa). main.py agora testa gravação cedo (aviso "extraia o ZIP") e tem try/except de última linha com mensagem nativa.
- Commit c2a544f; build novo em `flownc/dist/FlowNC/` (porteiro OK, HTML embutido = contrato por hash).

Onde parou: build entregue ao Mestre para teste (inclusive cenário ZIP sem extrair).

Próximo passo: se o exe validar, atualizar o ZIP do site/release (o baixável atual ainda tem o bug). Depois: frente de lançamento (plano de execução da página de vendas).

Blockers: Gmail do Mestre pendente (frente de lançamento). Obs.: `site/index.html` modificado e `site/FlowNC-Beta-4.0.1.zip` deletado no working tree — não commitados nesta sessão (não são meus; decidir destino).

Arquivos tocados: docs/_canonico/01, 04-DESIGN-SYSTEM.md, flownc/main.py, HANDOFF.md.

Retomar com: "continuar"
