# Plano — Página de Vendas FlowNC: atualizar, demo navegável, pagamento e deploy na Cloudflare

> Supersede `docs/PLANO-LANDING-PAGE.md` (plano antigo: centrado em trial, sem demo navegável, sem Cloudflare). Decidido com o Mestre em 2026-06-15.

## Contexto
O objetivo é **finalizar a landing do FlowNC para lançamento**. A pasta `site/` já tem uma landing completa (HTML/CSS/JS vanilla), mas foi construída a partir da **copy v1** — repete as promessas falsas de "backup versionado / restaurar originais" (que já corrigimos em `docs/PAGINA-DE-VENDAS.md` v2) e é centrada num **teste grátis de 14 dias**.

O Mestre decidiu mudar a estratégia de conversão: em vez do trial, a página leva o lead a **experimentar um simulador navegável** (o mockup aprovado rodando como se fosse o app, com programas já carregados e botões funcionando, sem gravar nada) e a comprar por um botão **"Começar agora"** que vai integrar pagamento e liberar o download logo após o pagamento. Tudo isso publicado de graça na **Cloudflare Pages** (`flownc.pages.dev`).

Resultado esperado: uma landing factualmente correta, com demo real do produto, caminho de compra claro e site no ar sem custo.

## Decisões desta sessão (respostas do Mestre)
1. **Trial → Demo + compra.** Sai o teste grátis 14 dias. Entram dois CTAs: **"Experimentar simulador"** (abre o demo, sem cadastro) e **"Começar agora"** (compra → pagamento → download imediato). Rótulo do botão de compra a confirmar; recomendação: **"Começar agora"**.
2. **Cloudflare:** avaliar o disponível → **recomendado Git conectado** (auto-deploy), com upload manual como alternativa.
3. **Domínio:** **grátis `flownc.pages.dev`** (sem domínio próprio agora).
4. **Formulários:** **remover** newsletter/contato (sem captura de lead agora).

## Visão geral do que muda em `site/`
- Corrigir a copy para a v2 (segurança por prevenção; remover backup/restaurar; adicionar "Renomear em lote").
- Trocar os CTAs de trial pelos de demo + compra; remover modal de download e formulários.
- Criar a página **demo navegável** a partir do mockup aprovado.
- Criar a página **/obrigado** (destino pós-pagamento com o download).
- Especificar e produzir as **imagens**.
- Publicar na **Cloudflare Pages**.

---

## Fase 1 — Corrigir a copy do site (sincronizar com a v2)
Fonte de verdade da copy: `docs/PAGINA-DE-VENDAS.md` (v2). Fonte de verdade do produto: `docs/CONTEXTO-FLOWNC.md` (gravação atômica + dupla SHA-256, **sem backup**; Histórico é só registro).

Em `site/index.html` e `site/style.css`:
- **Remover toda menção a backup/restauração** e reescrever como prevenção. Pontos exatos:
  - `index.html:9` (meta description) e `index.html:59` (subtítulo do hero): tirar "backup versionado".
  - `index.html:114` (skeleton do hero): trocar "✓ Backup: D:\CNC_Backup" por algo neutro (ex.: "Conferir antes de gravar").
  - `index.html:194`: "Backup e conferência dupla" → "Conferência exata antes de gravar".
  - `index.html:245-247` (card "Histórico de Reversão"): trocar por **"Confira antes de gravar"** (Conferência com números reais) ou **"Renomear em lote"**.
  - `index.html:383` (Free): "Backup de segurança básico" → "Conferência antes de gravar".
  - `index.html:409` (Pro): "Histórico completo para restaurar" → "Histórico de publicações (registro/auditoria)".
  - `index.html:506` (FAQ "pode corromper?"): reescrever sem backup — gravação atômica + SHA-256, original intacto se faltar energia; e ajustar/adicionar a FAQ "tem como desfazer?" (prevenção: conferência antes de gravar; sem cópia de backup própria).
- **Adicionar a feature nova "Renomear programas em lote"** (auto-incremento `O0001→O0002`, renomeia o arquivo no disco, tudo-ou-nada, sem sobrescrever) — como card de benefício e item do plano Pro. Já descrita em `docs/PAGINA-DE-VENDAS.md`.
- **Reconciliar preços** (hoje divergem entre `index.html`/`main.js` e a copy). Padronizar pela copy v2: Pro **R$59/mês** ou **R$590/ano** (~2 meses grátis); Shop **R$149/mês** ou **R$1.490/ano**; Perpétua **R$1.190**. Ajustar `data-monthly/data-yearly` em `index.html:400,424` e as strings de faturamento em `main.js:200-201`.
- Manter a estrutura de seções e o simulador de 3 painéis ilustrativo (ele complementa o demo navegável — um explica a regra, o outro deixa tocar o app).

## Fase 2 — Trial → Demo + "Começar agora" (CTAs e limpeza)
- **Hero (`index.html:62-70`):** CTA primário **"Começar agora"** (→ checkout, ver Fase 4) e CTA secundário **"Experimentar simulador"** (→ `/demo/`). Trocar os selos trial-específicos (`index.html:72-91`: "Download Grátis 14 dias", "Sem Cartão") por: "Teste no navegador, sem instalar", "100% offline no chão de fábrica", "Compatível com qualquer CAM".
- **Planos (`index.html:368-440`):** botões Pro/Shop viram entradas de checkout "Começar agora"; **Perpétua** idem; **Free** → "Baixar Free" (download direto, app se autolimita). Recomendação: Free = "Baixar Free" (freemium gera boca-a-boca).
- **Remover** o modal de download/trial (`index.html:573-598`) e o form de newsletter do footer (`index.html:553-569`); no footer, deixar navegação + e-mail de contato simples.
- **`main.js`:** remover o handler do modal (`264-326`) e do form de newsletter (`226-262`); manter simulador, FAQ e toggle de preço. Limpar `validateEmail` se ficar sem uso.

## Fase 3 — Demo navegável (o mockup rodando como "app")
Reaproveitar **`mockups/FlowNC_painel_final_aprovado.html`** — já é auto-contido, com botões funcionando, **programas de exemplo carregados** e "Conferir" que varre de verdade mas **não grava nada** (confirmado no comentário do arquivo, linha 53).

- **Criar `site/demo/index.html`** a partir desse mockup (cópia adaptada — o mockup original em `mockups/` continua sendo o contrato e não muda).
- **Copiar as fontes** para `site/demo/assets/fonts/` (os 6 `.ttf` IBM Plex de `mockups/assets/fonts/`) e manter os caminhos relativos → demo offline, fiel ao app.
- **Esconder as anotações de design** (🛈 laranja / ✦ azul) por padrão e **remover o botão "🛈 Anotações"** e o comentário de cabeçalho dev.
- **Barra fina de "Modo demonstração"** no topo: "Demonstração — nada é salvo · **[Começar agora]**" + link "← Voltar ao site".
- **Abrir já na tela Lote com o lote de exemplo montado**.
- **Responsivo:** o painel é de app desktop; em telas pequenas, aviso "melhor no computador" + rolagem horizontal (checar `docs/RESPONSIVIDADE.md`).
- Entradas: hero "Experimentar simulador" e card na seção `#simulador` → `/demo/`.

## Fase 4 — Pagamento: "Começar agora" → pagar → baixar
Alinhado à `MONETIZACAO.md` (Stripe + Pix; NF via eNotas). Sem backend:
- Criar **Stripe Payment Links** (um por plano: Pro mensal, Pro anual, Shop, Perpétua), com **Pix + cartão**.
- **Redirect pós-pagamento** de cada link → **`site/obrigado/index.html`** (pode passar `{CHECKOUT_ID}`).
- Criar **`site/obrigado/index.html`**: confirma a compra, mostra o **link de download** e próximos passos (ativação/licença).
- **Hospedagem do instalador:** o EXE/instalador provavelmente passa do limite de ~25 MiB/arquivo da Cloudflare Pages → publicar em **GitHub Releases** (ou Cloudflare R2); a /obrigado aponta pra lá.
- **Botões "Começar agora"** apontam para o Payment Link do plano. Enquanto não existirem, usar placeholder (âncora `#planos`).
- **Pendente futuro** (não bloqueia o site): proteção do download + licença/ativação (Keygen.sh) + NF (eNotas). Alternativa se Pix não for obrigatório no dia 1: Merchant of Record (Lemon Squeezy/Gumroad) entrega arquivo+licença e cuida de imposto — mas perde Pix.

## Fase 5 — Imagens e assets (especificação detalhada)
Diretrizes: **SVG** para logo/ícones/UI; **PNG ou WebP** para screenshots (WebP com fallback PNG, comprimido em TinyPNG/Squoosh); versões **@2x**; **azul = marca, laranja `#E85D04` só em ação**; **todo `<img>` com `alt`**. Guardar em `site/assets/`. Capturar screenshots do **app real** (`flownc/dist/FlowNC/FlowNC.exe`) ou da própria `/demo/` num viewport fixo, com dados de exemplo e **sem anotações**.

| Asset | Arquivo | Formato/Dimensão | Conteúdo | Onde |
|---|---|---|---|---|
| Screenshot do app (hero) | `assets/hero-app.webp` (+png) | WebP/PNG, ~1600px @2x | Tela **Lote** com programas + lote montado + botão laranja "Conferir lote". Enquadrado como janela. | Substitui o skeleton CSS do hero (`index.html:94-141`) |
| Open Graph | `assets/og-image.png` | PNG **1200×630**, <1 MB | Logo + tagline "O editor em lote que o seu CAM não tem" + recorte do app. Legível em miniatura. | Já referenciado (`index.html:17`) — regerar |
| Capa do demo | `assets/demo-poster.webp` | WebP, ~1200px | Screenshot do app + overlay "▶ Experimentar". | Card da seção `#simulador` |
| Logo (claro/escuro) | `assets/logo-flownc.svg` | SVG | Wordmark aprovada (azul) + versão branca p/ footer. Origem em `docs/logo/`. | Header (`:33-39`) e footer (`:530-536`) |
| Favicon/app icons | `favicon.ico`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` (180) | ICO+PNG | Ícone da marca (`.ico` já existe em `flownc/assets/logo/`). | `<head>` |
| Galeria de telas (opcional) | `tela-lote/editor/codigos/historico/conferencia.webp` | WebP @2x | As 4 telas + modal Conferência, dados de exemplo. | Seção benefícios/galeria |
| Ícones de benefício | (inline SVG já existe) | SVG | Manter os atuais (`index.html:215-269`). | Sem novos arquivos |
| Selo de garantia | `assets/selo-garantia.svg` | SVG | Escudo "30 dias" (hoje é emoji). | Bloco garantia (`:449-457`) |

## Fase 6 — Deploy na Cloudflare Pages (grátis)
Disponível no grátis (2026): banda ilimitada, HTTPS automático, CDN global, **subdomínio `*.pages.dev` grátis**, 500 builds/mês, até 20.000 arquivos, previews por commit.

Passos (recomendado **Git conectado**):
1. Garantir `site/` commitado no repo GitHub do FlowNC.
2. Cloudflare → Workers & Pages → **Create → Pages → Connect to Git** → escolher o repo.
3. **Framework preset = None**, **Build command = (vazio)**, **Build output / Root directory = `site/`**.
4. Nome do projeto = `flownc` → **`https://flownc.pages.dev`**.
5. Cada push publica; PRs geram preview.
- **Alternativa (upload manual):** `npx wrangler pages deploy site --project-name flownc` ou arrastar `site/` no painel.
- **Pós-deploy:** conferir HTTPS, abrir `/demo/`, testar no celular, validar prévia do `og-image`.

---

## Arquivos a criar/alterar
- **Alterar:** `site/index.html`, `site/style.css`, `site/js/main.js`.
- **Criar:** `site/demo/index.html` (+ `site/demo/assets/fonts/*.ttf`), `site/obrigado/index.html`, assets em `site/assets/`.
- **Não tocar:** `mockups/FlowNC_painel_final_aprovado.html` (contrato), `flownc/` (app).
- **Reaproveitar:** funções de `site/js/main.js` (simulador, FAQ, toggle de preço); tokens de `site/style.css`; mockup como base do demo.

## Verificação (ponta a ponta)
1. **Local:** `python -m http.server` dentro de `site/` → `http://localhost:8000`.
2. **Copy correta:** `rg -i "backup|restaurar|14 dias"` em `site/` deve voltar vazio (fora contextos reescritos).
3. **CTAs:** "Experimentar simulador" abre `/demo/`; "Começar agora" leva ao checkout/placeholder; preços batendo com a copy; toggle ok.
4. **Demo:** abre na tela Lote com programas; navegação funciona; "Conferir" mostra números; "Publicar" não grava; **sem** anotações; banner "Começar agora" volta ao checkout.
5. **Responsivo:** 1920×1080, iPad, iPhone; demo com aviso/scroll no mobile.
6. **A11y/SEO:** todo `<img>` com `alt`; hierarquia `h1→h2→h3`.
7. **Deploy:** abrir `flownc.pages.dev` no PC e celular; HTTPS; `/demo/` e `/obrigado/` ok; preview do og-image.

## Pendências / decisões futuras (não bloqueiam o site)
- Wiring final do pagamento (Payment Links no Stripe), download protegido + licença/ativação (Keygen.sh) + NF (eNotas).
- Hospedar o instalador em GitHub Releases/R2 (limite de tamanho do Pages).
- Depoimentos reais novos conforme o beta.
- Domínio próprio `flownc.com.br` (se/quando sair do `.pages.dev`).

## Fontes (pesquisa)
- Cloudflare Pages limites/free: https://developers.cloudflare.com/pages/platform/limits/
- Cloudflare Pages direct upload: https://developers.cloudflare.com/pages/get-started/direct-upload/
- Stripe Payment Links pós-pagamento: https://docs.stripe.com/payment-links/post-payment
- Stripe Pix on Link: https://docs.stripe.com/payments/link/pix
