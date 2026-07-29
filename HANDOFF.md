# Handoff — FlowNC — 2026-07-29 (revisão + fechamento do plano e-mail/download)

Status: sessão de plano — **nenhuma linha de código alterada**. Branch `preview-melhorias`. Site no ar intocado.

Feito nesta sessão:
- Revisão crítica do `PLANO-conserto-pagina-vendas-email-download.md` (raiz) contra o código real: `docs/site/functions/api/lead.js`, `assets/lp-v4/js/lp-v4.js`, `lp-v4.css`, `index.html`, `wrangler.toml`. **12 defeitos concretos**, todos corrigidos no próprio plano.
- Os que mais pesavam: (1) `enviar()` em `lead.js:64-72` não checa `res.ok` → o 403 do Resend é engolido, sem log; (2) `matchMedia(max-width:700px)` como critério de "desktop" faria um iPad baixar 214 MB de `.exe`; (3) `<a>.click()` depois do `await` perde o gesto do usuário (Safari bloqueia).
- Fonte única da URL do release resolvida com `docs/site/_redirects` (`/baixar.zip`) — some a cópia dupla.
- Copy presa ao comportamento via classe `is-instant-download` no `<html>` (4 linhas de CSS), não por largura de tela.
- Domínio definido pelo Mestre: **flownc.com.br** (só como remetente; o site continua em `flownc-site.pages.dev`). Copy dos 3 textos (`index.html:50`, `:241`, `:324`) já decidida no plano.
- Verificado (não era defeito): o release `v4.0.1-beta` existe com o asset `FlowNC-Beta-4.0.1.zip`, 224.169.874 bytes.

Onde parou: plano **pronto para execução**, com ordem de 7 passos e responsáveis. Nada implementado ainda.
Próximo passo: executar os passos 1–4 (A0 log do Resend, B0/B1/B2 código, C copy, verificação local) — nenhum depende do DNS.
Blockers: passo 6 (`LEAD_FROM`) espera o Mestre verificar `flownc.com.br` no Resend (passo 5, em paralelo).
Arquivos tocados: `PLANO-conserto-pagina-vendas-email-download.md`, `HANDOFF.md`, `LESSONS.md`, `docs/planos/FILA.md`, `docs/entregas_realizadas/2026-07-29-revisao-plano-email-download.html`.
Retomar com: "continuar"
