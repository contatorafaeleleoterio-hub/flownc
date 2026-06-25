# Plano — Página de Vendas FlowNC: atualizar, demo navegável, pagamento e deploy na Cloudflare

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
  - `index.html:114` (skeleton do hero): trocar "✓ Backup: D:\CNC_Backup" por algo neutro (ex.: "Receita: Romi_Centur_30D" / "Conferir antes de gravar").
  - `index.html:194`: "Backup e conferência dupla" → "Conferência exata antes de gravar".
  - `index.html:245-247` (card "Histórico de Reversão"): trocar por **"Confira antes de gravar"** (Conferência com números reais) ou **"Renomear em lote"** (ver Fase nova abaixo).
  - `index.html:383` (Free): "Backup de segurança básico" → "Conferência antes de gravar".
  - `index.html:409` (Pro): "Histórico completo para restaurar" → "Histórico de publicações (registro/auditoria)".
  - `index.html:506` (FAQ "pode corromper?"): reescrever sem backup — gravação atômica + SHA-256, original intacto se faltar energia; e ajustar/!adicionar a FAQ "tem como desfazer?" (prevenção: conferência antes de gravar; sem cópia de backup própria).
- **Adicionar a feature nova "Renomear programas em lote"** (auto-incremento `O0001→O0002`, renomeia o arquivo no disco, tudo-ou-nada, sem sobrescrever) — como um dos cards de benefício e como item do plano Pro. Já está descrita em `docs/PAGINA-DE-VENDAS.md`.
- **Reconciliar preços** (hoje divergem entre `index.html`/`main.js` e a copy). Padronizar pela copy v2: Pro **R$59/mês** ou **R$590/ano** (~2 meses grátis); Shop **R$149/mês** ou **R$1.490/ano**; Perpétua **R$1.190**. Ajustar os `data-monthly/data-yearly` em `index.html:400,424` e as strings de faturamento em `main.js:200-201`.
- Manter a estrutura de seções e o simulador de 3 painéis ilustrativo (ele complementa o demo navegável — um explica a regra, o outro deixa tocar o app).

## Fase 2 — Trial → Demo + "Começar agora" (CTAs e limpeza)
- **Hero (`index.html:62-70`):** CTA primário **"Começar agora"** (→ checkout, ver Fase 4) e CTA secundário **"Experimentar simulador"** (→ `/demo/`). Trocar os selos de confiança trial-específicos (`index.html:72-91`: "Download Grátis 14 dias", "Sem Cartão") por: "Teste no navegador, sem instalar", "100% offline no chão de fábrica", "Compatível com qualquer CAM".
- **Planos (`index.html:368-440`):** botões dos planos pagos (Pro/Shop) viram entradas de checkout "Começar agora"; **Perpétua** idem; **Free** → "Baixar Free" (download direto, app se autolimita) ou "Experimentar" (demo). Recomendação: Free = "Baixar Free" (freemium gera boca-a-boca).
- **Remover** o modal de download/trial (`index.html:573-598`) e o form de newsletter do footer (`index.html:553-569`); no footer, deixar navegação + e-mail de contato simples.
- **`main.js`:** remover o handler do modal (`264-326`) e do form de newsletter (`226-262`); manter simulador, FAQ e toggle de preço. Limpar `validateEmail` se ficar sem uso.

## Fase 3 — Demo navegável (o mockup rodando como "app")
Reaproveitar **`mockups/FlowNC_painel_final_aprovado.html`** — já é auto-contido, com botões funcionando, **programas de exemplo carregados** e "Conferir" que varre de verdade mas **não grava nada** (confirmado no comentário do arquivo, linha 53).

- **Criar `site/demo/index.html`** a partir desse mockup (cópia adaptada — o mockup original em `mockups/` continua sendo o contrato e não muda).
- **Copiar as fontes** para `site/demo/assets/fonts/` (os 6 `.ttf` IBM Plex de `mockups/assets/fonts/`) e manter os caminhos relativos → demo funciona offline, fiel ao app.
- **Esconder as anotações de design** (🛈 laranja / ✦ azul) por padrão e **remover o botão "🛈 Anotações"** e o comentário de cabeçalho dev — o lead não pode ver notas internas de versão.
- **Adicionar uma barra fina de "Modo demonstração"** no topo: "Demonstração — nada é salvo · **[Começar agora]**" (link para o checkout) e um link "← Voltar ao site".
- **Abrir já na tela Lote com o lote de exemplo montado**, para o lead sentir o fluxo na hora.
- **Responsivo:** o painel é de app desktop; em telas pequenas, exibir um aviso "melhor no computador" e permitir rolagem horizontal (checar contra `docs/RESPONSIVIDADE.md`).
- Link de entrada: hero "Experimentar simulador" e um card/botão na seção Demonstração (`#simulador`) apontando para `/demo/`.

## Fase 4 — Pagamento: "Começar agora" → pagar → baixar
Alinhado à `MONETIZACAO.md` (Stripe + Pix; NF via eNotas). Sem backend:
- Criar **Stripe Payment Links** (um por plano: Pro mensal, Pro anual, Shop, Perpétua), com **Pix + cartão** habilitados.
- Configurar o **redirect pós-pagamento** de cada link para **`site/obrigado/index.html`** (pode passar `{CHECKOUT_ID}` na URL).
- Criar **`site/obrigado/index.html`**: confirma a compra, mostra o **link de download** e os próximos passos (ativação/licença). 
- **Hospedagem do instalador:** o EXE/instalador provavelmente passa do limite de ~25 MiB/arquivo da Cloudflare Pages → publicar o download em **GitHub Releases** (ou Cloudflare R2) e a página /obrigado aponta pra lá.
- **Botões "Começar agora"** apontam para o Payment Link do plano escolhido. Enquanto os links não existirem, usar um placeholder (âncora para `#planos`).
- **Pendente de decisão futura** (não bloqueia o site): proteção do download e entrega de licença/ativação (camada planejada com Keygen.sh) e emissão de NF (eNotas). Alternativa mais simples se o Pix não for obrigatório no dia 1: Merchant of Record (Lemon Squeezy/Gumroad) que já entrega arquivo+licença e cuida de imposto — mas perde Pix.

## Fase 5 — Imagens e assets (especificação detalhada)
Diretrizes gerais: **SVG** para logo/ícones/UI; **PNG ou WebP** para screenshots (WebP com fallback PNG, comprimido em TinyPNG/Squoosh); versões **@2x** para telas retina; **azul = marca, laranja `#E85D04` só em ação**; **todo `<img>` com `alt`** (SEO/acessibilidade). Guardar em `site/assets/`. Capturar os screenshots a partir do **app real** (`flownc/dist/FlowNC/FlowNC.exe`) ou da própria página `/demo/` num viewport fixo, com os dados de exemplo e **sem anotações**.

| Asset | Arquivo | Formato/Dimensão | Conteúdo | Onde |
|---|---|---|---|---|
| Screenshot do app (hero) | `assets/hero-app.webp` (+png) | WebP/PNG, ~1600px larg. @2x | Tela **Lote** com programas carregados + lote montado + botão laranja "Conferir lote". Enquadrado como janela. | Substitui o skeleton CSS do hero (`index.html:94-141`) |
| Open Graph | `assets/og-image.png` | PNG **1200×630**, <1 MB | Logo FlowNC + tagline "O editor em lote que o seu CAM não tem" + recorte do app. Texto legível em miniatura. | Já referenciado em `index.html:17` (regerar) |
| Capa do demo | `assets/demo-poster.webp` | WebP, ~1200px | Mesmo screenshot do app com overlay "▶ Experimentar". | Card da seção `#simulador` |
| Logo (claro/escuro) | `assets/logo-flownc.svg` | SVG vetorial | Wordmark aprovada (azul). Versão branca p/ footer escuro. Origem em `docs/logo/`. | Header (`:33-39`) e footer (`:530-536`) — trocar o SVG placeholder atual |
| Favicon/app icons | `assets/favicon.ico`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` (180) | ICO + PNG | Ícone da marca (o `.ico` já existe em `flownc/assets/logo/`). | `<head>` |
| Galeria de telas (opcional) | `assets/tela-lote.webp`, `tela-editor.webp`, `tela-codigos.webp`, `tela-historico.webp`, `tela-conferencia.webp` | WebP @2x, mesma moldura | As 4 telas + modal Conferência, dados de exemplo. | Seção de benefícios/galeria |
| Ícones de benefício | (inline SVG já existe) | SVG | Manter os atuais (`index.html:215-269`); recolorir no padrão. | Sem novos arquivos |
| Selo de garantia | `assets/selo-garantia.svg` | SVG | Escudo "30 dias" (hoje é emoji 🛡️). | Bloco garantia (`:449-457`) |

## Fase 6 — Deploy na Cloudflare Pages (grátis)
O que está disponível no plano grátis (2026): banda ilimitada, HTTPS automático, CDN global, **subdomínio `*.pages.dev` grátis**, 500 builds/mês, até 20.000 arquivos, previews por commit. Custom domain é grátis também (não usaremos agora).

Passos (recomendado: **Git conectado**):
1. Garantir o `site/` commitado no repo GitHub do FlowNC.
2. Cloudflare Dashboard → Workers & Pages → **Create → Pages → Connect to Git** → escolher o repo.
3. Configurar: **Framework preset = None**, **Build command = (vazio)**, **Build output / Root directory = `site/`** (site estático, sem build).
4. Nome do projeto = `flownc` → publica em **`https://flownc.pages.dev`**.
5. Cada `git push` na branch publica sozinho; PRs geram preview.
- **Alternativa (upload manual):** `npx wrangler pages deploy site --project-name flownc`, ou arrastar a pasta `site/` no painel. Bom para o primeiro teste, mas manual a cada mudança.
- **Pós-deploy:** conferir HTTPS, abrir `/demo/`, testar em celular, validar a prévia do `og-image` num depurador social.

---

## Arquivos a criar/alterar
- **Alterar:** `site/index.html` (copy v2, CTAs, remover modal/forms, screenshots), `site/style.css` (ajustes de CTA/seções/banner do demo), `site/js/main.js` (remover modal+newsletter, ajustar preços).
- **Criar:** `site/demo/index.html` (+ `site/demo/assets/fonts/*.ttf`), `site/obrigado/index.html`, assets de imagem em `site/assets/`.
- **Não tocar:** `mockups/FlowNC_painel_final_aprovado.html` (contrato), `flownc/` (app).
- **Reaproveitar:** funções já prontas em `site/js/main.js` (simulador, FAQ accordion, toggle de preço); tokens de design em `site/style.css`; mockup interativo como base do demo.

## Verificação (como testar de ponta a ponta)
1. **Local:** servir a pasta — `python -m http.server` dentro de `site/` — e abrir `http://localhost:8000`.
2. **Copy correta:** `rg -i "backup|restaurar|14 dias"` em `site/` deve voltar **vazio** (fora contextos reescritos).
3. **CTAs:** "Experimentar simulador" abre `/demo/`; "Começar agora" leva ao checkout/placeholder; planos com preços batendo com a copy; toggle mensal/anual correto.
4. **Demo:** abre na tela Lote com programas carregados; navegação Lote/Editor/Códigos/Histórico funciona; "Conferir" mostra números; "Publicar" não grava nada; **sem** anotações 🛈/✦; banner "Começar agora" volta ao checkout.
5. **Responsivo:** 1920×1080, iPad e iPhone — empilhamento ok; demo com aviso/scroll no mobile.
6. **A11y/SEO:** todo `<img>` com `alt`; hierarquia `h1→h2→h3` sem saltos.
7. **Deploy:** abrir `flownc.pages.dev` no PC e no celular; cadeado HTTPS; `/demo/` e `/obrigado/` acessíveis; preview do og-image.

## Pendências / decisões futuras (não bloqueiam o site)
- Wiring final do pagamento (criar os Payment Links no Stripe) e do download protegido + licença/ativação (Keygen.sh) + NF (eNotas).
- Hospedar o instalador em GitHub Releases/R2 (limite de tamanho do Pages).
- Depoimentos reais novos conforme o beta.
- Domínio próprio `flownc.com.br` (se/quando quiser sair do `.pages.dev`).

## Fontes (pesquisa)
- Cloudflare Pages limites/free: https://developers.cloudflare.com/pages/platform/limits/
- Cloudflare Pages direct upload: https://developers.cloudflare.com/pages/get-started/direct-upload/
- Stripe Payment Links pós-pagamento: https://docs.stripe.com/payment-links/post-payment
- Stripe Pix on Link: https://docs.stripe.com/payments/link/pix
