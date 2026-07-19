# DS-PAGINA.md — Design System da Página de Vendas FlowNC (Versão C Híbrida)

> **Versão:** 2.0 · 2026-07-04
> **Par espelhado:** este `.md` é a **fonte dos tokens**; a versão navegável/demonstrável (menu lateral, capa de marca, demos vivas) é **`02-DS-PAGINA.html`** — mesmo modelo do par `03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` do app. Divergência entre os dois = dívida a quitar.
> **Estratégia:** Versão C Híbrida — design limpo, contraste industrial (escuro no hero/fechamento, claro nas seções de leitura), foco técnico.
> **Fonte de Verdade:** Baseado nas especificações canônicas em `docs/_canonico/03-DESIGN-SYSTEM.html` e `04-DESIGN-SYSTEM.md`.

---

## 1. Bloco `:root {}` CSS Completo

Copie este bloco diretamente para o topo do seu arquivo `style.css`:

```css
:root {
  /* ── Cores da Marca (Brand) ── */
  --brand-blue: #2E6BE6;
  --brand-blue-hover: #1D58CD;
  --brand-dark: #0A0E1A;
  --brand-surface: #141C26;
  
  /* ── Ação / Conversão (Exclusivo para CTAs) ── */
  --cta-orange: #E85D04;
  --cta-orange-hover: #FF7A2F;
  --cta-orange-active: #D05103;

  /* ── Seções Claras (Light Sections — Leitura Longa) ── */
  --bg-light: #F8FAFC;
  --surface-light: #FFFFFF;
  --border-light: #E2E8F0;
  --tx-1-light: #0F172A;
  --tx-2-light: #334155;
  --tx-3-light: #64748B;

  /* ── Seções Escuras (Dark Sections — Hero, Fechamento, Cards Code) ── */
  --bg-dark: #0A0E1A;
  --surface-dark: #141C26;
  --surface-dark-2: #1E2A38;
  --border-dark: #2A384A;
  --tx-1-dark: #F8FAFC;
  --tx-2-dark: #94A3B8;
  --tx-3-dark: #64748B;

  /* ── Cores Semânticas / Estados ── */
  --ok: #10B981;
  --ok-bg: rgba(16, 185, 129, 0.1);
  --warn: #F59E0B;
  --warn-bg: rgba(245, 158, 11, 0.1);
  --err: #EF4444;
  --err-bg: rgba(239, 68, 68, 0.1);
  --info: #3B82F6;

  /* ── Tipografia (Escala Modular) ── */
  --sans: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --mono: 'IBM Plex Mono', 'Consolas', 'Fira Code', monospace;
  
  --f-h1: clamp(32px, 5vw, 52px);
  --f-h2: clamp(26px, 3.5vw, 38px);
  --f-h3: clamp(20px, 2.5vw, 26px);
  --f-body: 16px;
  --f-body-lg: 18px;
  --f-sm: 14px;
  --f-xs: 12px;

  /* ── Espaçamento (Escala 4px/8px) ── */
  --sp-4: 4px;
  --sp-8: 8px;
  --sp-12: 12px;
  --sp-16: 16px;
  --sp-24: 24px;
  --sp-32: 32px;
  --sp-48: 48px;
  --sp-64: 64px;
  --sp-80: 80px;
  --sp-120: 120px;

  /* ── Bordas e Sombras ── */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-pill: 9999px;
  
  --shadow-sm: 0 1px 3px rgba(0,0,0,0.08);
  --shadow-md: 0 4px 12px rgba(0,0,0,0.1);
  --shadow-lg: 0 12px 32px rgba(10,14,26,0.15);
  --shadow-dark: 0 12px 32px rgba(0,0,0,0.4);

  /* ── Tema Claro VC — Versão Clara do site (🔶 NOVO v2.0, não aplicado) ── */
  --vc-bg: #F4F7FB;
  --vc-hero-a: #E9EFFA;
  --vc-hero-b: #F8FAFC;
  --vc-surface: #FFFFFF;
  --vc-surface-2: #EDF1F8;
  --vc-border: #DCE4F0;
  --vc-border-strong: #B9C6DA;
  --vc-grid-line: rgba(46,107,230,.07);

  /* ── Tratamento de fotografia industrial (🔶 NOVO v2.0) ── */
  --img-overlay: linear-gradient(180deg, rgba(10,14,26,.35) 0%, rgba(10,14,26,.82) 100%);
  --img-overlay-lateral: linear-gradient(90deg, rgba(10,14,26,.88) 0%, rgba(10,14,26,.25) 65%, rgba(10,14,26,.05) 100%);
  --img-filter: saturate(.78) contrast(1.06) brightness(.92);

  /* ── Transições e Layout ── */
  --t: 180ms cubic-bezier(0.16, 1, 0.3, 1);
  --max-w: 1200px;
  --header-h: 72px;
}
```

---

## 2. Especificação de Componentes (CSS Classes)

### Botões de Conversão
- **`.btn-primary` (CTA Laranja):** Altura 56px, padding 0 32px, fonte 18px Bold (`--sans`), cor `--tx-1-dark`, background `--cta-orange`, border-radius `--radius-md`, cursor pointer, sombra `--shadow-md`. Hover muda para `--cta-orange-hover` com translateY(-2px).
- **`.btn-ghost`:** Altura 48px, border 1px solid `--border-dark` (ou light dependendo da seção), background transparente, cor `--tx-1-dark` (ou light). Hover adiciona background sutil (`rgba(255,255,255,0.05)`).

### Cartões (Cards)
- **`.card`:** Background `--surface-light` (ou `--surface-dark`), border 1px solid `--border-light` (`--border-dark`), border-radius `--radius-lg`, padding `--sp-24`, sombra `--shadow-sm`.
- **Hover no Card:** Transição `--t`, translateY(-3px), borda acende levemente para `--brand-blue`.

### Tabela Comparativa (`.table-compare`)
- No desktop (largura > 768px): Tabela em grade estruturada com header fixo. Linha do FlowNC destacada com background sutil azul (`rgba(46,107,230,0.05)`).
- No mobile (largura ≤ 768px): Tabela se transforma em cards verticais independentes ou scroll horizontal com coluna do atributo fixa.

### Accordion de FAQ (`.accordion`)
- Borda inferior 1px solid `--border-light`.
- Cabeçalho clicável com altura mínima 56px, ícone de chevron que gira 180deg com transição `--t` quando `.is-open`.
- Conteúdo com `max-height` animado (ou `display: grid; grid-template-rows: 0fr -> 1fr`).

---

## 3. Regras de Estrutura e Layout

1. **Alternância de Seções:**
   - Hero (`#inicio`): `--bg-dark`
   - Problema (`#problema`): `--bg-light`
   - Solução (`#solucao`): `--bg-light` ou `--surface-light`
   - Economia / ROI (`#economia`): `--surface-dark` (destaque numérico)
   - Comparativo (`#comparativo`): `--bg-light`
   - Prova / Depoimentos (`#depoimentos`): `--bg-light`
   - Oferta Beta (`#baixar`): `--bg-dark` com card em `--surface-dark-2`
   - FAQ (`#faq`): `--bg-light`
   - Fechamento & Footer: `--bg-dark`

2. **Espaçamento e Containers:**
   - Todas as seções devem ter padding vertical entre `80px` e `120px` no desktop (`48px` a `64px` no mobile).
   - O container central (`.container`) tem `max-width: var(--max-w)` e `margin: 0 auto` com padding lateral de `20px`.

---

## 4. Diretrizes de Performance e Acessibilidade

- **Imagens:** Formato WebP ou AVIF, com atributos explícitos `width` e `height` para evitar CLS (Cumulative Layout Shift).
- **Tipografia:** Carregamento local das fontes IBM Plex Sans e IBM Plex Mono via `@font-face` com `font-display: swap`.
- **Acessibilidade:** Todos os botões e links de CTA com `aria-label` descritivo. Relação de contraste mínima 4.5:1 em todos os textos de leitura.
- **Redução de Movimento:**
  ```css
  @media (prefers-reduced-motion: reduce) {
    * { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
  }
  ```

---

## 5. Antipadrões Proibidos (Anti-patterns)

- ❌ **Sem contadores falsos de tempo (Fake Countdown Timer).**
- ❌ **Sem selos dourados de "Garantia 100%" ou estética de infoproduto genérico.**
- ❌ **Sem fotos de banco de imagem com operários sorrindo de capacete limpo.**
- ❌ **Sem gradientes complexos no texto ou fundos com parallax pesado.**
- ❌ **Sem mais de duas famílias tipográficas.**
- ~~❌ Sem imagem gerada por IA em qualquer ponto do site.~~ **REVOGADO (decisão do Mestre, 2026-07-17):** imagem gerada por IA é **permitida** — com o tratamento canônico do §7.2 (filtro + overlay quando houver texto por cima). Exceção que permanece proibida: IA simulando **tela do app ou prova** (screenshot é sempre captura real — regra de honestidade).
- ❌ **Sem emoji em elemento estrutural (selos, botões, títulos) — só SVG vetorial.**
- ❌ **Laranja fora de CTA / chip de alteração / número-líder de ROI.**

---

## 6. Tema Claro VC — Versão Clara do modelo de site (🔶 NOVO v2.0, especificado, não aplicado)

Versão clara completa do site para teste A/B, e-mail marketing e peças derivadas. Tokens `--vc-*` no `:root` acima. Demonstração visual lado a lado em `02-DS-PAGINA.html` §05.

**Mapa de seções (VC):**

| Seção | Fundo VC | Observação |
|---|---|---|
| `#inicio` (Hero) | gradiente `--vc-hero-a → --vc-hero-b` + grade técnica 28px em `--vc-grid-line` | Screenshot do app permanece **dark** — vira o maior contraste da dobra. Palavra de destaque do H1 em `--brand-blue` (nunca laranja em texto sobre claro). |
| `#problema` | `--vc-surface` (branco) | — |
| `#solucao` | `--vc-surface-2` | — |
| `#economia` | `--surface-dark` | **ÂNCORA ESCURA mantida** — dinheiro pede drama. |
| `#comparativo` | `--vc-surface` | — |
| `#depoimentos` | `--vc-bg` | — |
| `#baixar` | `--bg-dark` | **ÂNCORA ESCURA mantida** — foco absoluto na conversão. |
| `#faq` | `--vc-surface` | — |
| Fechamento/Footer | `--bg-dark` | — |

**Regras fixas:** CTA laranja idêntico nos dois temas; navbar VC = `rgba(248,250,252,.85)` + blur 12px + borda `--vc-border`; âncoras escuras (`#economia`, `#baixar`) são intocáveis em qualquer versão.

---

## 7. Diretrizes de Estilo de Imagem (🔶 NOVO v2.0 — fichas individuais em `03-SPEC-IMAGENS.md`)

Três famílias com papéis que nunca se misturam:

1. **Screenshot do sistema = PROVA.** App sempre no **tema claro** (único tema existente — dark mode é roadmap; correção 2026-07-05), moldura canônica única (borda 1px `--border-dark`, raio `--radius-md`, sombra `--shadow-dark`), dados industriais reais (`O2583.nc`, `TAMPA-MOLDE-01.nc`), cursor visível sobre a ação, WebP q82 @2x/@1x. Hero 16:9 (1600×900); pilares 3:2 (1200×800) com crop no elemento que o texto cita. Proibido duplicar o mesmo crop em duas seções.
2. **Fotografia industrial = ATMOSFERA.** Máquinas CNC, metal usinando, cavacos, painel de comando — foto real **ou gerada por IA (liberado pelo Mestre em 2026-07-17)**, nunca stock sorridente. Tratamento canônico: `filter: var(--img-filter)` + overlay obrigatório (`--img-overlay` vertical ou `--img-overlay-lateral`) quando houver texto por cima (contraste ≥ 4.5:1). Ponto focal em ferramenta/peça (rosto só na PROVA-04). Full-bleed 21:9; máximo **2 fotos atmosféricas por página**. Usar somente como fundo de seção escura ou banda de transição — nunca competindo com screenshot na mesma seção.
3. **SVG = SINALIZAÇÃO.** Linha 2px, grid 24px, cantos arredondados, `currentColor`, `aria-hidden="true" focusable="false"`. Cores por papel: dor/estrutura azul, ROI/dinheiro laranja, confiança verde/azul.

---

## 8. LP v4 — Receita visual e mapa de seções (🔶 · GATE 2 APROVADO pelo Mestre em 2026-07-17)

> Fonte: `docs/site/LP_v4/LP_v4_aprovado.md` (receita visual aprovada) + `LP_v4_copy-secoes.md`
> (visual por seção). Copy correspondente: PARTE E do `01-COPY-PAGINA.md`.
> Princípios vinculantes: **mobile-first, texto protagonista**; **nenhum print do painel no miolo**
> (a única "tela do app" da página é o vídeo demo; o único print é o SmartScreen na instalação);
> **2 fotos industriais no máximo, só como fundo de seção** (tratamento §7.2); miolo em
> tipografia + ícones SVG (§7.3) + micro-animação de um elemento só.

| # | Seção | Fundo | Elementos visuais |
|---|---|---|---|
| 1 | Topo | `--bg-dark` + foto `fundo-hero-industrial` com `--img-overlay` | Vídeo teaser ~10s em loop acima da dobra; microlinha sob o CTA; ordem mobile: H1 → vídeo → botão → linha de apoio (subtítulo vira legenda do vídeo) |
| 2 | Demonstração | claro (`--bg-light`) | Vídeo único 30–45s com 30 programas; ≥1 plano aberto do painel no início e no fim, zoom guiado só no miolo; legendas grandes dentro do vídeo; sem som; botão play/replay |
| 3 | O problema | claro | 3 blocos tipográficos + ícones SVG linha 2px (prancheta, setas de troca, ferramenta); fecho em destaque; sem foto, sem print |
| 4 | Como funciona | claro | 3 cartões numerados (`.card`) só tipografia + ícone; micro-animação `G54 → G55` no passo 2; empilhados no mobile, lado a lado no desktop |
| 5 | O que ele faz | claro | Lista de 5 itens com ícone pequeno; sem print (curiosidade calculada) |
| 6 | Como instalar | claro | Bloco de aviso destacado (`--warn-bg` + borda `--warn`) com **print real do SmartScreen** (ficha SMART-02 no `03-SPEC-IMAGENS.md`), legível no celular |
| 7 | Aviso do beta | claro sóbrio (`--vc-surface-2`) | Data em destaque (badge/negrito); sem foto |
| 8 | FAQ | claro | `.accordion` (§2) |
| 9 | Chamada final | `--bg-dark` + foto spindle/usinagem com `--img-overlay` | Formulário centralizado, campo grande para celular |
| 10 | Rodapé | `--bg-dark` (contínuo da seção 9) | Logo em cinza, texto `--f-sm` |

Componentes novos a espelhar em `02-DS-PAGINA.html` quando aprovado: microlinha do CTA,
micro-animação G54→G55, container de vídeo com legendas, badge de data do beta. Os demais
(btn-primary, card, accordion, form) já estão cobertos nos §2–§4.

### 8.1 Performance — especificações vinculantes da LP v4 (aplicar no Estágio 3/HTML)

> Meta: página leve no 4G do chão de fábrica. **Orçamento:** carga inicial (HTML + CSS + JS +
> fontes + mídia acima da dobra) ≤ **1,5 MB** · **LCP < 2,5s** em 4G · **CLS < 0,1** ·
> Lighthouse mobile ≥ **90**.

**Vídeo (regras de embed):**
- **Seção 2 (principal):** `<video controls playsinline preload="none" poster="…">` — o vídeo
  **não baixa no carregamento da página**; só quando o lead aperta play. Poster = frame real
  (WebP q80). É a regra de maior impacto na performance.
- **Topo (teaser):** `<video autoplay muted loop playsinline preload="metadata" poster="…">`,
  720p, ≤1,5 MB. Com `prefers-reduced-motion`: sem autoplay — mostra o poster com botão play.
- **Duas fontes por vídeo:** `<source>` WebM primeiro, MP4 depois (o navegador escolhe a menor
  que ele suporta).
- **Encode:** ficha 🎬 VIDEO-01 no `03-SPEC-IMAGENS.md` §5 (H.264 faststart, sem faixa de
  áudio, CRF, comandos prontos).

**Imagens:**
- WebP q82, par @2x/@1x (regra do §4); `width`/`height` explícitos em TODA `<img>` (zero CLS).
- Abaixo da dobra (print SmartScreen, fundo da Seção 9): `loading="lazy" decoding="async"`.
- Fundo do hero = elemento LCP: **nunca lazy** — servir @1x por padrão e @2x só em tela retina
  (`image-set()`/media query) + prioridade alta (`fetchpriority="high"` ou preload).

**Fontes:**
- IBM Plex Sans/Mono **locais**, só WOFF2, `font-display: swap`; máximo 2 famílias / 4 pesos;
  `<link rel="preload" as="font">` apenas no peso usado pelo H1.

**CSS/JS:**
- CSS próprio, único e minificado (tokens deste DS) — **sem framework**. JS vanilla com
  `defer`, alvo ≤ ~10 KB (IntersectionObserver das animações + formulário + sync do vídeo) —
  **sem jQuery/GSAP/biblioteca externa**. Nenhum terceiro além do Cloudflare Web Analytics
  (sem cookies), se usado.

**Hospedagem (Cloudflare Pages):** limite de 25 MB por arquivo — vídeos ≤8 MB passam folgados;
deploy conforme `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md`.

### 8.2 Componentes DENTRO do vídeo (VIDEO-01) — especificação vinculante

> Escopo: elementos desenhados **sobre** a gravação (cartelas, legendas, cursor guiado) na
> animação `docs/site/LP_v4/VIDEO-01/`. A UI do app que aparece atrás é o contrato canônico
> `01-PAINEL-CONTRATO-VISUAL.html` e é **intocável** — nada aqui a redesenha.
> Medidas em px @1080p (a animação é gravada em 1920×1080, logo 1 px CSS = 1 px de vídeo).

**A) Cartelas (abertura e fecho)**
- Fundo `--bg-dark` (`#0A0E1A`) chapado, conteúdo centralizado, entrada/saída em fade 550ms.
- **Logo: sempre a arte oficial** de `docs/logo/` (`logo_flownc.png`, 1200×186, proporção
  6,45:1), embutida como data-URI (`logo_flownc.b64.txt`) para o vídeo não depender de arquivo
  externo. **Proibido recriar a wordmark em HTML/CSS/tipografia** — regra do manual da marca.
- Largura da logo **≥110px** (mínimo da marca); respiro livre em volta **≥ a altura da letra**.
- **Kicker** opcional acima do texto: `EDITOR CNC`, uppercase, azul `#2E6BE6`, IBM Plex Sans
  Bold, `letter-spacing .08em`, ~18px — nunca substitui a logo.
- Texto da cartela: IBM Plex Sans, linha principal Bold ~40px `#F8FAFC`; linha de apoio
  Medium ~26px `--tx-2-dark`. Máximo 2 linhas de apoio. Tempo em tela ≥2s (leitura).

**B) Legenda inferior (lower-third)**
- Faixa arredondada (`border-radius: 9999px`) centralizada, base a 36px do rodapé;
  fundo `rgba(10,14,26,.86)` + `backdrop-filter: blur(10px)` + borda `rgba(255,255,255,.12)`.
- Texto IBM Plex Sans **SemiBold ≥36px** `#F8FAFC` (mantém a regra "≥36px @1080p" do §8) —
  1 linha, máx ~46 caracteres, mínimo 2s em tela, contraste ≥4.5:1.
- **Códigos G/M/T/S** (`G54`, `T1 M06`, `S2200`, `M09`…) em **IBM Plex Mono SemiBold**, cor
  `#FFB784` (laranja claro legível no escuro) — destaca o que muda sem competir com a frase.
- **Pill de passo** à esquerda: `PASSO N DE 3`, uppercase, ~16px Bold, azul `#2E6BE6` sobre
  `rgba(46,107,230,.15)`, raio 12px. Só nas cenas que são um dos 3 passos.
- Cor nunca é o único sinal (regra P3): a legenda diz o que aconteceu, não só pinta.

**C) Cursor guiado**
- Seta branca com contorno escuro (visível em fundo claro e escuro), sombra suave.
- **Halo permanente**: círculo ~46px azul translúcido acompanhando o cursor, pulsando em
  período ~1,6s — deixa claro onde está o foco mesmo em tela pequena.
- **Clique**: burst laranja (`--accent`) em anel expandindo 40→80px + squash do cursor
  (~0.75 em 300ms) + flash curto de preenchimento no alvo. Movimento sempre com aceleração e
  desaceleração (ease-in-out), **nunca teleporte**.
- Alvo recebe halo de foco (`outline` 2.5px azul, offset 3px) ~260ms antes do clique.

**D) Regras gerais**
- Câmera **fixa**: proibido zoom, pan, parallax, tremor — todo movimento acontece dentro da UI.
- Sem faixa de áudio. Duração ≤45s.
- Nenhum texto/elemento inventado sobre a UI: números do rodapé, contadores e modais são os
  reais renderizados pelo contrato.

---

## 9. Changelog

| Versão | Data | Mudança |
|---|---|---|
| v2.4 | 2026-07-18 | §8.2 novo: componentes DENTRO do VIDEO-01 (cartelas com **logo oficial** — proibido recriar wordmark em CSS; lower-third ≥36px com códigos em IBM Plex Mono e pill de passo; cursor guiado com halo pulsante e burst no clique; câmera fixa). Espelhado no `02-DS-PAGINA.html`. |
| v2.3 | 2026-07-17 | §8.1 novo: especificações vinculantes de PERFORMANCE da LP v4 (orçamento de página, embed de vídeo com `preload="none"`/teaser 720p, imagens LCP/lazy, fontes WOFF2, JS ≤10KB sem lib, Cloudflare). Encode do vídeo detalhado na ficha VIDEO-01 do `03-SPEC` §5. |
| v2.2 | 2026-07-17 | Decisão do Mestre: **imagem gerada por IA liberada** no site (antipadrão do §5 revogado; §7.2 ajustado) — permanece proibido IA simulando tela do app/prova. |
| v2.1 🔶 | 2026-07-17 | §8 novo: receita visual e mapa de seções da LP v4 (🔶 PROPOSTA, Estágio 2 do protocolo especializado) — fundos claro/escuro por seção, vídeo demo como única tela do app, 2 fotos industriais de fundo, print só no SmartScreen; changelog renumerado para §9. |
| v2.0 | 2026-07-04 | Refatoração: criado o par navegável `02-DS-PAGINA.html` (menu lateral, capa de marca, demos vivas); tokens do Tema Claro VC (§6); tokens e diretrizes de fotografia industrial e estilo de imagem (§7); antipadrões ampliados (IA, emoji estrutural, laranja fora de papel); componentes do plano de melhorias documentados no HTML (roi-lead, chip-alt, smartscreen-details, badge SVG) com status 🔶 até aprovação. |
| v1.0 | 2026-07-03 | Contrato inicial (tokens, componentes básicos, alternância de seções, antipadrões). |
