# Plano de Implementação: Landing Page do FlowNC (v4-fiel)

Este documento estabelece o plano de execução técnica para o desenvolvimento da página de vendas (landing page) do **[FlowNC](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/README.md)** na pasta `site/`. O objetivo principal é atingir taxas de conversão superiores a 10% através de uma cópia focada nas dores financeiras do gestor de usinagem e uma interface de alta fidelidade visual com o **[mockup v4 aprovado](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/mockups/painel-final.v4.html)**.

---

## 🎨 Diretrizes Visuais (Contrato Mockup v4)

Seguiremos as definições de estilo do protótipo v4 e do guia **[docs/PALETA_PRECISAO_LARANJA.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PALETA_PRECISAO_LARANJA.md)**:

*   **Paleta de Cores:**
    *   **Fundo Geral:** Claro (`#F7F9FC` — `--color-bg`) com superfícies de conteúdo brancas (`#FFFFFF`).
    *   **Seções de Alto Contraste (Header, Hero, Footer):** Slate Escuro (`#2B3A4A` — `--color-header`) com texto claro.
    *   **Painéis e Cards:** `#EDF0F5` (esquerda) e `#E5EAF2` (direita), reproduzindo a estética de duas colunas do aplicativo.
    *   **Bordas:** Finas, de 1px em `#CCD4E0` (`--color-border`).
    *   **Regra de Cor do Laranja (`#E85D04`):** Reservado **exclusivamente** para botões de CTA primários e badges "em edição". O laranja é estritamente uma cor de ação; nunca deve ser usado de forma puramente decorativa.
*   **Tipografia:**
    *   **IBM Plex Sans** (carregada via Google Fonts): Corpo de texto, títulos e rótulos da interface.
    *   **IBM Plex Mono** (carregada via Google Fonts): Trechos de código G, contadores numéricos e tabelas de planos.
*   **Responsividade:** Design adaptável via flexbox e CSS grid para Desktop (≥1200px), Tablet (768px–1199px) e Mobile (≤767px).

---

## 📂 Estrutura de Arquivos e Decisões

Conforme registrado no item `#13` do **[docs/DECISOES.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/DECISOES.md)**, a landing page será hospedada na raiz do projeto por motivos de simplicidade operacional:

*   `site/index.html` — Estrutura e copy da página de vendas.
*   `site/style.css` — Estilos visuais vanilla responsivos e tokens de design.
*   `site/js/main.js` — Lógica e interações JS locais.
*   `site/assets/` — Imagens, logotipos e criativos gráficos.

---

## 🛠️ Detalhamento da Implementação

### 1. Estrutura da Página (HTML5 Semântico e SEO)
No arquivo `site/index.html`, estruturaremos as seções de forma lógica para otimizar o fluxo de conversão:

*   **Header Sticky:** Logo wordmark oficial (azul da marca), menu de navegação âncora (`Planos`, `FAQ`, `Benefícios`) e link suave.
*   **Hero Section (Fundo Slate Escuro):**
    *   Headline direta: *"Máquina parada por erro de G-code?"*
    *   Subheadline: Focada na economia de tempo e segurança com o FlowNC.
    *   CTA Laranja: `[ Baixar Versão de Teste Seguro ]` que abrirá o modal de captação.
    *   Selos de confiança e características imediatas (100% offline, funciona do pendrive).
*   **Dor vs Solução (Fundo Claro):** Tabela/grade comparativa contrastando o Bloco de Notas manual com o FlowNC seguro (tecnologia Borda CNC).
*   **Benefícios Técnicos (Fundo `#EDF0F5`):** Cards com ícones SVG detalhando o motor de segurança, backup automático e integridade SHA-256.
*   **Demonstração Interativa (Fundo Claro):** Área contendo o simulador de código G.
*   **Tabela de Planos (Fundo `#E5EAF2`):** Cards dos planos (Free, Pro, Shop, Perpétua) com alternador mensal/anual (desconto visual de ~20% com preço riscado). Card Pro destacado com borda laranja sutil indicando recomendação.
*   **Depoimento (Fundo Claro):** Case "Ferramentaria Joinville".
*   **FAQ Accordion (Fundo `#EDF0F5`):** Lista sanfonada contendo as principais perguntas e respostas do chão de fábrica.
*   **Footer (Fundo Slate Escuro):** Form de captura de leads com validação Regex de e-mail e feedback de sucesso.

### 2. Componentes Interativos (`site/js/main.js`)
*   **Simulador de Código G (3 Painéis):**
    *   Painel 1 (Antes): Código CNC original com cabeçalho incompleto.
    *   Painel 2 (Ação): Regra visual destacando a ação aplicada.
    *   Painel 3 (Depois): Código com o cabeçalho adicionado e destacado com fundo verde (`#EAF5EA`).
    *   Animação automática em etapas executando em loop ou ativada por hover.
*   **FAQ Accordion:** Garante que apenas um item permaneça aberto de cada vez, utilizando transição suave de altura máxima.
*   **Toggle de Preço:** Atualiza dinamicamente as strings de preço nos cards ao alternar a chave mensal/anual.

### 3. SEO e Meta Tags
*   Inclusão de Title Tag com foco em palavras-chave do nicho (`FlowNC`, `G-code`, `Edição em Lote`, `CNC`).
*   Meta descriptions e tags de Open Graph (`og:image`, `og:title`, etc.) prontas no `<head>`.
*   Geração do asset `site/assets/og-image.png` (1200x630px) representando o mockup v4 em contexto operacional.

---

## 🔬 Plano de Verificação

### Visual e Responsividade
- Comparação lado a lado com o **[mockup v4 aprovado](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/mockups/painel-final.v4.html)** para atestar a paleta exata (fundo claro geral, slate restrito a header/hero/footer, laranja exclusivo para CTAs).
- Teste em telas de Desktop (1920x1080), Tablet (resolução de iPad) e Mobile (resolução de iPhone 12/13), assegurando o empilhamento correto do simulador e scroll horizontal na tabela de preços se necessário.

### Interatividade e SEO
- Testar o alternador de preços anual/mensal, abertura e fechamento suave das sanfonas do FAQ e validação de e-mail no footer.
- Verificar se todas as imagens possuem atributo `alt` e a hierarquia `<h1>` -> `<h2>` -> `<h3>` está estruturada sem saltos lógicos.
