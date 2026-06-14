# Plano de Implementação: Página de Vendas de Alta Conversão para o FlowNC

Este documento detalha o plano de execução técnica para o desenvolvimento da página de vendas (landing page) do **FlowNC**. O foco principal é atingir taxas de conversão de leads superiores a 10%, utilizando uma linguagem técnica cirúrgica do setor de usinagem e uma interface web altamente premium (estética "Precisão Laranja").

---

## Referência de Design Consolidada

> **NOTA:** O design e interface da página de vendas seguirá estritamente o visual, paleta de cores e tipografia definidos no **mockup v4 aprovado** (`mockups/painel-final.v4.html`) e na **`docs/PALETA_PRECISAO_LARANJA.md`**.

> **IMPORTANTE — Regra de cor (decidida em `docs/MONETIZACAO.md`):** O **azul** da logo é a cor da *marca* (logo, site, materiais de venda); o **laranja `#E85D04`** segue como cor de *ação* (CTAs, botões de impacto). O laranja **nunca** é decorativo — reservado exclusivamente para a ação executável de maior impacto por seção.

---

## Decisões Alinhadas

1.  **Estrutura de Arquivos:** Criaremos a pasta `site/` na raiz do repositório `Sistema_verificador_codigos_cnc` (contendo `index.html`, `style.css`, `js/main.js` e a subpasta `assets/`).
    > A landing page vive dentro do repositório do app por simplicidade (deploy futuro independente é possível sem refatorar). Esta decisão deverá ser registrada no `docs/DECISOES.md`.
2.  **Imagens e Visual:**
    *   Desenvolveremos as telas do FlowNC de forma interativa e simulada com HTML/CSS direto no site, imitando com precisão o visual do **mockup v4**.
    *   Utilizaremos ícones SVG limpos e geraremos assets ilustrativos para cabeçalho via IA para garantir a estética premium de alta conversão.
    *   Todas as imagens terão atributo `alt` descritivo (acessibilidade + SEO).
3.  **Comportamento dos Botões de Ação (CTAs):**
    *   Como a página rodará localmente, o botão `Baixar Grátis` / `Teste de 14 dias` abrirá um formulário modal de cadastro de lead de alta fidelidade (simulando a captação) e liberará o download simulado do arquivo fictício do app.
    *   `Assinar Pro` / `Shop` simulará o redirecionamento ao checkout.
4.  **Preços fixados** (fonte de verdade: `docs/PAGINA-DE-VENDAS.md`):

    | Plano | Mensal | Anual (≈20% off) |
    |---|---|---|
    | **Free** | R$ 0 | — |
    | **Pro (Individual)** | R$ 59/mês | R$ 47/mês (R$ 564/ano) |
    | **Shop (Oficinas)** | R$ 149/mês | R$ 119/mês (R$ 1.428/ano) |
    | **Perpétua** | R$ 1.190 (pagamento único) | — |

---

## Mudanças Propostas

Separamos a implementação em quatro eixos: a fundação visual, a estrutura de seções, os componentes interativos e o SEO técnico.

### 1. Fundação Visual (CSS e Tema)

#### [NEW] `site/style.css`

*   **Paleta de cores fiel ao mockup v4:**
    *   Fundo geral do site: **claro** (`#F7F9FC` — `--color-bg`) com superfícies brancas (`#FFFFFF`).
    *   Seções de alto contraste (Header, Hero, Footer): **slate escuro** (`#2B3A4A` — `--color-header`) com texto branco.
    *   Painéis e cards: `#EDF0F5` (esquerda) e `#E5EAF2` (direita), espelhando a estrutura do app.
    *   Bordas e divisores: `#CCD4E0` (`--color-border`), nunca > 1px.
    *   **Laranja `#E85D04`** exclusivamente nos CTAs principais e badges "em edição". Hover: `#C94E00`, active: `#A83E00`.
    *   Cores de status: sucesso `#2D6B2D` / fundo `#EAF5EA`, alerta `#A16207` / fundo `#FFF8E1`, erro `#D93025` / fundo `#FEECEB`.
*   **Tipografia fiel ao mockup v4:**
    *   **IBM Plex Sans** (Regular 400, SemiBold 600, Bold 700) — corpo de texto, títulos, rótulos. Carregada via Google Fonts.
    *   **IBM Plex Mono** (Medium 500, SemiBold 600) — trechos de código G, contadores numéricos e tabela de planos.
    *   Fallback: `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`.
*   **Micro-animações:** Transições suaves (`0.2s ease`) em todos os CTAs, accordion do FAQ e cartões de planos. Hover scale sutil (1.02) nos cards de preço.
*   **Responsividade:** Media queries para Desktop (≥1200px), Tablet (768–1199px) e Mobile (≤767px). Layout flexbox/grid com breakpoints.

---

### 2. Estrutura e Copy da Página

#### [NEW] `site/index.html`

*   **Header (slate `#2B3A4A`):** Logo wordmark do FlowNC (azul da marca) + navegação âncora para Planos, FAQ e Benefícios. Sticky no scroll.
*   **Hero Section (slate `#2B3A4A`, contraste com fundo claro abaixo):**
    *   Superheadline: `SOFTWARE DE PRODUTIVIDADE PARA CHÃO DE FÁBRICA`
    *   Headline: `Máquina parada por erro de G-code?`
    *   Subheadline: copy de `docs/PAGINA-DE-VENDAS.md §1`.
    *   CTA laranja: `[ Baixar Versão de Teste Seguro ]`
    *   Selos de confiança: ✓ 100% offline · ✓ Sem cartão · ✓ Funciona do pendrive.
*   **Dor vs Solução (fundo claro `#F7F9FC`):** Grade 2 colunas contrastando:
    *   ❌ Bloco de Notas: "colisão por erro de digitação", "horas de setup manual", "memória do programador".
    *   ✅ FlowNC: "Borda CNC impede substituição parcial", "lote em segundos", "Biblioteca de Códigos + Receitas".
    *   Fonte do copy: `docs/PAGINA-DE-VENDAS.md §2`.
*   **Benefícios Técnicos (fundo `#EDF0F5`):** 4–5 cards com ícones SVG: Borda CNC, SHA-256, Backup Versionado, 100% Offline, Compatível com qualquer CAM. Copy de `docs/PAGINA-DE-VENDAS.md §3`.
*   **Demonstração Interativa (fundo claro `#F7F9FC`):** Simulador de edição em lote (ver seção 3 abaixo).
*   **Tabela de Planos (fundo `#E5EAF2`):** 4 colunas (Free, Pro, Shop, Perpétua) com alternador Mensal/Anual. Preços conforme tabela da seção "Decisões Alinhadas". Selo "Garantia Incondicional de 30 Dias". Card Pro com borda laranja sutil indicando "recomendado".
*   **Depoimento (fundo claro):** Case "Ferramentaria Joinville" de `docs/PAGINA-DE-VENDAS.md §5`.
*   **FAQ (fundo `#EDF0F5`):** Accordion dinâmico com 4 perguntas de `docs/PAGINA-DE-VENDAS.md §7`: offline, controles suportados, corrupção de arquivos, substituição de CAM.
*   **Footer (slate `#2B3A4A`):** Formulário de captação de leads (Nome + E-mail) com validação JS. CTA: `[ Inscrever-se ]`. Copy: "Quer dicas práticas de programação G-code e macros CNC?"

---

### 3. Dinâmica e Interação

#### [NEW] `site/js/main.js`

*   **Simulador interativo de código G — escopo definido:**
    *   Layout em 3 painéis lado a lado (desktop) ou empilhados (mobile):
        1.  **Antes:** Código CNC original com cabeçalho faltando (ex: sem `G21 G90` após `G54`).
        2.  **Ação:** Indicador visual da regra de lote aplicada (ex: "Inserir cabeçalho padrão após G54").
        3.  **Depois:** Código final com as linhas inseridas em destaque verde.
    *   Conteúdo **hardcoded** (não editável pelo usuário). Animação step-by-step: o painel "Antes" aparece → a ação pisca → o painel "Depois" revela as linhas com highlight CSS (`background: #EAF5EA`).
    *   Transição suave entre os 3 estados via CSS transitions (`opacity`, `transform`).
*   **Accordion do FAQ:** Abrir/fechar com animação de `max-height` e rotação do ícone chevron. Apenas 1 item aberto por vez.
*   **Alternador Mensal/Anual:** Toggle estilizado que alterna os valores de preço nos 3 cards (Pro, Shop, Perpétua inalterada). Desconto de ~20% aplicado visualmente com o preço mensal riscado.
*   **Validação do formulário:** Feedback visual imediato (borda verde/vermelha), validação de e-mail por regex, botão desabilitado até campos válidos.
*   **Scroll suave:** Navegação âncora do header com `scroll-behavior: smooth`.
*   **Header sticky:** Mudança de opacidade/sombra do header ao rolar a página.

---

### 4. SEO e Meta Tags

#### Incluído no `<head>` do `site/index.html`

*   **Title Tag:** `FlowNC — Editor Seguro de Substituições em Lote para Programas CNC (G-code)`
*   **Meta Description:** `Edite dezenas de programas CNC de uma vez com segurança. Substituição em lote com backup versionado, SHA-256 e tecnologia Borda CNC. 100% offline, roda do pendrive. Teste grátis.`
*   **Open Graph (WhatsApp/Facebook/LinkedIn):**
    ```html
    <meta property="og:title" content="FlowNC — Edição em Lote Segura para G-code">
    <meta property="og:description" content="Pare de editar programas NC um por um. Substituição em lote com backup automático e risco zero de colisão.">
    <meta property="og:image" content="assets/og-image.png">
    <meta property="og:type" content="website">
    ```
*   **Twitter Card:**
    ```html
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="FlowNC — Edição em Lote Segura para G-code">
    <meta name="twitter:image" content="assets/og-image.png">
    ```
*   **Canonical:** `<link rel="canonical" href="https://flownc.com.br/">`
*   **Heading Hierarchy:** Um único `<h1>` no Hero ("Máquina parada por erro de G-code?"), `<h2>` por seção, `<h3>` para sub-itens.
*   **HTML5 semântico:** `<header>`, `<main>`, `<section>`, `<article>`, `<footer>`, `<nav>`.
*   **Asset a gerar:** `assets/og-image.png` (1200×630px) — mockup do FlowNC em ambiente de chão de fábrica com a paleta Precisão Laranja.

---

## Plano de Verificação

### Verificação Visual
- Abrir o arquivo `site/index.html` em navegadores Chrome e Edge locais.
- **Conferência de paleta:** comparar lado a lado com o mockup v4 — confirmar que o fundo geral é claro (`#F7F9FC`), que o slate escuro está apenas no header/hero/footer, e que o laranja aparece **exclusivamente** nos CTAs.
- **Conferência de tipografia:** confirmar que IBM Plex Sans é a fonte de corpo e que IBM Plex Mono aparece nos trechos de código e contadores.
- Validar se todas as expressões técnicas de usinagem estão corretas e sem placeholders de texto.

### Verificação de Responsividade
- Testar em resoluções Desktop (1920×1080), Tablet (iPad Air, 820×1180) e Mobile (iPhone 12/13, 390×844).
- Confirmar que o simulador de 3 painéis empilha corretamente no mobile.
- Confirmar que a tabela de planos é legível e scrollável horizontalmente no mobile.

### Verificação Interativa
- Simular interações: abrir/fechar FAQ, alternar planos mensal/anual, preencher formulário com dados inválidos e válidos.
- Confirmar que o simulador executa a animação completa (Antes → Ação → Depois).
- Confirmar que os CTAs abrem o modal de cadastro e que o alternador de preços atualiza os 3 cards.

### Verificação de SEO
- Inspecionar `<head>` e confirmar presença de `<title>`, `<meta description>`, tags OG e Twitter Card.
- Confirmar hierarquia `<h1>` → `<h2>` → `<h3>` sem saltos.
- Confirmar que todas as imagens têm `alt` descritivo.
