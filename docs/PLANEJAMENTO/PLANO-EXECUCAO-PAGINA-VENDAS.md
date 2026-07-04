# Plano de Execução — Página de Vendas FlowNC (v2 refinado)

> Refinado: 2026-07-03 · Status: **pronto para execução por sessões**.
> Fontes: `PESQUISA-PAGINA-VENDAS.md` (estratégia) + `PLANO-BETA-TESTADORES.md` (beta) + `PLANO-PAINEL-ADMIN.md` (painel).
> E-mail: **contato.flownc@gmail.com** · Expiração beta: **01/09/2026** · Deploy: Cloudflare Pages `*.pages.dev`.

## Decisões fechadas (2026-07-03 — não rediscutir)

1. **Versão da página no beta = C HÍBRIDA:** narrativa principal = ângulo ★ "máquina rodando sem parar" (Versão C da §8 da pesquisa), com o visual moderno da Versão B (Editor 2D em destaque, SOL-03 como imagem-vitrine). Uma versão só; teste A/B fica pós-tráfego.
2. **Artes 🎨 = SVG/CSS no código** (DOR-01, ícones, ROI-01/02/03, selos, fundo hero). Nada de imagem gerada por IA.
3. **GIFs e vídeo (🎬 HERO-02, SOL-01, PROVA-01) = v2.** A v1 sai só com capturas reais 📷 + SVG.
4. **Fase beta:** CTA único "Baixar o FlowNC Beta (grátis)", sem cards de preço, formulário e-mail antes do download.
5. A pasta `site/` atual (copy v1) está **superada** — a página nova substitui o conteúdo; o antigo vai para `_arquivo/` na próxima limpeza.

## Como executar este plano

**Uma sessão por bloco.** Cada sessão abaixo é autossuficiente: diz o que ler (só isso — economia de tokens), o que produzir e o critério de pronto. Ao fim de cada sessão: reportar e esperar "pode seguir". Os entregáveis intermediários vivem em `docs/PLANEJAMENTO/PAGINA/`.

**Mapa de dependências:**

```
Trilho APP:    A1 (expiração+sobre) ──► A2 (build ZIP) ─────────────┐
Trilho PÁGINA: P1 (copy) ──┬──► P2 (spec imagens) ──► P4 (capturas) ─┤
               P3 (DS página) ─────────────────────► P5 (HTML) ◄────┘(ZIP só no P7)
                                          P5 ──► P6 (backend) ──► P7 (deploy) ──► P8 (demo)
```

P1 e P3 são independentes entre si e do trilho APP — podem rodar em qualquer ordem. P2 exige P1 pronto (só depois do texto final dá para descrever cada imagem). P4 exige P2. P5 exige P1+P3+P4. Ordem recomendada: **A1 → A2 → P1 → P3 → P2 → P4 → P5 → P6 → P7 → P8**.

---

## Trilho APP

### Sessão A1 — Trava de expiração + "Sobre" + primeira execução
- **Retomar com:** "continuar — sessão A1 do plano da página de vendas".
- **Ler:** `PLANO-BETA-TESTADORES.md` itens 3–4 + código da inicialização do app.
- **Fazer:** (1) expiração fixa `2026-09-01` (aviso nos 7 dias finais; tela de expirado com link da página; proteção contra relógio voltado); (2) "Sobre" com build, data de expiração e contato.flownc@gmail.com; (3) mensagem de primeira execução (avaliação gratuita, dados locais, trabalhe com backup).
- **Pronto quando:** testes verdes + teste manual com data do PC adiantada (abre normal / avisa / bloqueia) + commit.

### Sessão A2 — Build do beta (.exe + ZIP)
- **Retomar com:** "atualizar o exe — build do beta" (abre `PROTOCOLO-DE-BUILD-EXE.md`).
- **Fazer:** porteiro (`tools/verificar_projeto.py`) → build → `FlowNC-Beta-4.0.1.zip` a partir de `flownc/dist/FlowNC/`.
- **Pronto quando:** ZIP testado em PC limpo (splash, SmartScreen, clique duplo, expiração com data adiantada). Depende de A1.

---

## Trilho PÁGINA

### Sessão P1 — COPY (todo o texto final da página)
- **Retomar com:** "continuar — sessão P1 (copy da página de vendas)".
- **Ler:** `PESQUISA-PAGINA-VENDAS.md` §§3, 4, 6, 7 + Anexos B e D. **Nada além disso.**
- **Fazer:** escrever o texto FINAL e completo de cada bloco na estrutura C híbrida:
  1. **Hero** — headline do ângulo ★ (base: headlines 6–10 da §6), subheadline C, CTA "Baixar o FlowNC Beta (grátis)", microtexto ("Grátis até 01/09 · Windows · Funciona offline · Sem cartão").
  2. **Dor** — storytelling + 4 cards (máquina esperando programa em 1º; retrabalho, Babel, medo como agravantes).
  3. **Solução** — 4 pilares com título+parágrafo cada + faixa "no roadmap" (honestidade).
  4. **ROI** — a conta (5h × R$20/h vs minutos) + âncora hora-máquina + âncora utilização/turno.
  5. **Comparativo** — textos da tabela (linhas, colunas, rótulos) FlowNC × grátis × "tradicionais em inglês".
  6. **Prova** — texto do bloco beta ("seja um dos primeiros"), selo Feito no Brasil.
  7. **Oferta beta** — "grátis durante o beta, em troca queremos seu feedback" + formulário (labels, placeholder, botão, mensagens de erro/sucesso) + instrução SmartScreen passo a passo.
  8. **FAQ** — 8 perguntas/respostas completas (lista na §4 Bloco 8 + "o que acontece em 01/09?").
  9. **Fechamento** — frase final + CTA + rodapé (contato, cidade, links termos).
  Mais: **âncoras do menu**, títulos-resumo de 1 linha por seção (leitor que escaneia), **Termos de Uso e Privacidade simples** (tudo local, nada sobe pra nuvem, e-mail usado só para o beta).
- **Regras:** só prometer o que o v4 FAZ; vocabulário BR do Anexo B; zero hype/inglês desnecessário; benefício sempre seguido de prova.
- **Entregável:** `docs/PLANEJAMENTO/PAGINA/COPY-PAGINA.md` (texto pronto para colar no HTML, bloco a bloco).
- **Pronto quando:** todos os 9 blocos + FAQ + termos escritos, sem placeholder de texto.

### Sessão P3 — DESIGN SYSTEM da página (visual, efeitos, interações, regras)
- **Retomar com:** "continuar — sessão P3 (design system da página de vendas)".
- **Ler:** `PESQUISA-PAGINA-VENDAS.md` §5 + tokens de cor/tipografia do `docs/_canonico/03-DESIGN-SYSTEM.html` (só a seção de tokens — não o arquivo inteiro).
- **Fazer:** DS próprio da landing (derivado da marca, não cópia do DS do app): paleta (azul marca / laranja exclusivo de ação / fundos claro×azul-escuro por seção), tipografia (IBM Plex, corpo ≥16px, escala de títulos), grid e larguras, espaçamento entre seções, componentes (botão primário/fantasma, card, tabela→cards mobile, acordeão FAQ, formulário, sticky CTA, selo), **efeitos e interações** (hover, reveal-on-scroll discreto, `prefers-reduced-motion`, transições ≤200ms), regras responsivas (breakpoints, 1 coluna mobile, CTA de dedo), performance (WebP, SVG inline, lazy-load, LCP <2,5s, sem framework) e **anti-clichê** (sem countdown, sem selo dourado, sem stock photo).
- **Entregável:** `docs/PLANEJAMENTO/PAGINA/DS-PAGINA.md` com bloco `:root {}` de tokens CSS pronto para o P5.
- **Pronto quando:** qualquer agente consegue construir o HTML no P5 sem inventar decisão visual.

### Sessão P2 — Especificação das imagens (depende de P1)
- **Retomar com:** "continuar — sessão P2 (spec de imagens da página)".
- **Ler:** `COPY-PAGINA.md` + `PESQUISA-PAGINA-VENDAS.md` §9 (inventário) + `DS-PAGINA.md` (se existir; senão, tokens da marca).
- **Fazer:** para CADA imagem da v1, a ficha de produção amarrada ao texto final que ela ilustra:
  - **📷 Capturas (HERO-01, SOL-02, SOL-03, SOL-04, FIM-01):** o que a tela mostra exatamente (dados demo realistas: `TAMPA-MOLDE-01.nc`, `O4521.nc`, chips montados, badge ✓, aviso ⚠), estado do app a preparar, janela 1600×900 escala 2×, crop, nome do arquivo final.
  - **🎨 SVGs (HERO-03 fundo, DOR-01, DOR-02 ícones, ROI-01/02/03, PROVA-03 selo, FIM-02 logo branca):** composição, textos internos (vêm da copy), cores por token do DS, tamanho.
  - **Ordem de produção** e checklist de otimização (PNG→WebP q82, @1x/@2x).
- **Entregável:** `docs/PLANEJAMENTO/PAGINA/SPEC-IMAGENS.md`.
- **Pronto quando:** nenhuma imagem da v1 sem ficha; nenhuma ficha dependendo de texto indefinido.

### Sessão P4 — Produção das capturas (depende de P2)
- **Retomar com:** "continuar — sessão P4 (capturas da página)".
- **Ler:** só `SPEC-IMAGENS.md`.
- **Fazer:** preparar dados demo no app, capturar as 📷 conforme ficha (o agente roda o app e captura via ferramentas de screenshot; o Mestre valida cada uma), otimizar (WebP q82, @1x/@2x), salvar em `site/assets/img/`.
- **Pronto quando:** todas as capturas da spec aprovadas pelo Mestre e otimizadas. (Os SVGs 🎨 NÃO são feitos aqui — nascem inline no P5, seguindo a spec.)

### Sessão P5 — Construção do HTML (depende de P1+P3+P4)
- **Retomar com:** "continuar — sessão P5 (construir o HTML da página)".
- **Ler:** `COPY-PAGINA.md` + `DS-PAGINA.md` + `SPEC-IMAGENS.md`. **Não reler a pesquisa.**
- **Fazer:** página única long-scroll em `site/` (HTML + CSS + JS mínimo, sem framework): 9 blocos com a copy colada sem alteração, tokens do DS, capturas do P4, SVGs 🎨 criados inline conforme spec, sticky CTA, âncoras, acordeão FAQ, formulário (mock por enquanto), páginas `termos.html`/`privacidade.html` com o texto do P1.
- **Pronto quando:** lê bem em desktop e mobile (testar 380px), zero texto placeholder, zero imagem faltando, Lighthouse local ok. Sugerir revisão visual do Mestre antes do P6.

### Sessão P6 — Backend de captura de e-mail (depende de P5) — REFINADO 2026-07-03
- **Retomar com:** "continuar — sessão P6 (backend de leads)".
- **Estado real hoje (não rediscutir):** a página existe em `site/` (desktop `index.html` + mobile `mobile.html`, com redirecionamento automático). O download **já é o GitHub Releases** (`FlowNC-Beta-4.0.1.zip`, 211MB) — R2/upload de ZIP **saiu do escopo**. Os DOIS formulários são mock: validam o e-mail e mostram o link direto, **sem gravar nada**. Não há envio de e-mail transacional — o link aparece na tela (decisão: manter assim na v1; envio real de e-mail = v2 opcional, se necessário via MailChannels/Resend grátis).
- **Pré-requisito P6.0 — amarrar o deploy:** confirmar/conectar o repo ao **Cloudflare Pages** (build = pasta `site/`, sem framework). Functions + D1 só funcionam com a página servida pelo Pages. Criar `wrangler.toml` versionado (nome do projeto, binding `DB` do D1) para o deploy ser reprodutível e o `wrangler pages dev` funcionar local.
- **Fazer:**
  1. **D1:** banco `flownc-leads` com o schema do `PLANO-PAINEL-ADMIN.md` §3, com 2 ajustes já decididos: campo `versao` fica (valor fixo `C` — página única no beta) e entra o campo **`origem` (`desktop`|`mobile`)** em `leads` e `eventos`, pois há duas páginas. Migration SQL versionada em `site/functions/schema.sql`.
  2. **`POST /api/lead`** (Pages Function): valida e-mail no servidor (regex + tamanho), normaliza (trim+minúsculo), **upsert** (duplicado não conta 2×), grava `origem`, devolve `{ok, download_url}` com a URL do GitHub Releases. Anti-spam mínimo: campo honeypot oculto + rejeitar POST sem `Origin` próprio. Erros devolvem JSON com mensagem amigável (o front mostra no `form-feedback`).
  3. **`POST /api/evento`**: grava `visita` (beacon no load, sem cookie — LGPD ok), `download` (no clique confirmado) e `demo` (quando existir), sempre com `origem`.
  4. **Front:** trocar o mock dos DOIS formulários — `betaForm` em `site/js/script.js` (desktop) e `mobileEmailForm` em `site/mobile.html` — para `fetch('/api/lead')`; só mostrar/disparar o download com `ok=true`. **Fallback obrigatório:** se a API falhar (rede/D1 fora), liberar o link direto mesmo assim — captura de lead nunca pode bloquear o download no beta.
  5. **Não fazer:** autenticação, painel (fica no `PLANO-PAINEL-ADMIN.md` v2), envio de e-mail, rate-limit sofisticado.
- **Pronto quando:** `wrangler pages dev site` local: preencher (desktop E mobile) → linha no D1 → link liberado; e-mail inválido e API derrubada tratados; visita/download aparecendo em `eventos`.

### Sessão P7 — Deploy + teste final (depende de A2+P6)
- **Retomar com:** "continuar — sessão P7 (deploy da página)".
- **Fazer:** deploy no Cloudflare Pages (projeto amarrado no P6.0); ZIP continua no **GitHub Releases** (já publicado — sem R2; ao gerar exe novo, subir o zip novo na release, ver passo 7 do `PROTOCOLO-DE-BUILD-EXE.md`); Cloudflare Web Analytics; teste do fluxo completo visitante → e-mail → download → abre → funciona → expira (data adiantada).
- **Pronto quando:** URL pública no ar com tudo funcionando.

### Sessão P8 — Página /demo + fechamento (depende de P7)
- **Retomar com:** "continuar — sessão P8 (página demo)".
- **Fazer:** `/demo` com cópia do contrato `01-PAINEL-CONTRATO-VISUAL.html` (faixa "Você está na demo — nada é gravado", becos sem saída fechados com toast, assets empacotados); link na página principal.
- **Pronto quando:** demo navegável sem erro; link funciona; (se não rodar bem no mobile, esconder no mobile).

---

## Fora do escopo (próximas fases)
- Cards de preço e lançamento pago (pós-beta) · Painel admin (`PLANO-PAINEL-ADMIN.md`, pós-página) · GIFs/vídeo speed-run (v2) · Teste A/B real (2 versões, pós-tráfego) · Domínio próprio (aponta sem retrabalho quando comprado).

## Pendências do Mestre (não bloqueiam a v1)
- Preços/nomes dos planos e garantia (só no lançamento pago) · contrapartida do beta (depoimento/foto — vira PROVA-02 na v2) · condição de lançamento datada.
