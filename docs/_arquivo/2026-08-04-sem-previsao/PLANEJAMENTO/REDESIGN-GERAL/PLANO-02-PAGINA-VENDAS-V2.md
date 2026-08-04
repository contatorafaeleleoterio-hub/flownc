# Plano 02 — Página de Vendas v2 (Arquitetura, Copy B2B & Conversão)

> **Alvo Principal:** `site/v2/index.html` (Desktop) e `site/v2/mobile.html` (Mobile)
> **Contratos Canônicos:** `docs/marketing/01-COPY-PAGINA.md` e `docs/marketing/03-SPEC-IMAGENS.md`
> **Status:** Pronto para Execução em Ambiente Isolado (Sandbox `site/v2/`)
> **Revisão v1.1 (2026-07-04):** alinhado à decisão do P1 — **tipografia é IBM Plex Sans/Mono** (a menção a "Inter via Google Fonts" foi removida; o próprio `02-DS-PAGINA.html` já usa IBM Plex). Tokens conferidos por grep no `02-DS-PAGINA.html`: `--vc-primary` **não existe** — os reais são `--brand-blue #2E6BE6`, `--cta-orange #E85D04`, `--surface-dark #141C26` e a família `--vc-bg/--vc-surface/--vc-border`. Fichas de imagem (HERO-01/01b, SOL-01, DOR-03, ROI-02, PROVA-03, PROVA-04) conferidas no `03-SPEC-IMAGENS.md` ✓. Estrutura real do site conferida (`site/index.html`, `mobile.html`, `style.css`, `js/script.js`, `functions/api/lead.js` D1) ✓. Gates "pode seguir" adicionados a todas as sessões.

---

## 1. Objetivo e Estratégia de Isolamento

A página de vendas atual (em `site/index.html` e `site/mobile.html`) está publicada e capturando leads ativamente no Cloudflare Pages. Para realizar uma evolução profunda de design, copy B2B e taxa de conversão sem risco de quebra no tráfego em produção, este plano adota a estratégia de **Construção Isolada em Sandbox (`site/v2/`)**.

A nova versão absorve integralmente as 8 sessões de melhoria (M1 a M8) do plano anterior de otimização de vendas, reorganizando-as em uma cadência construtiva lógica. O site no ar permanece intocável durante todo o desenvolvimento. A substituição em produção ocorrerá por meio de uma **Troca Atômica** somente após a aprovação no Gate S8.

### Regras de Ouro (Invioláveis):
1. **Copy no Contrato Primeiro:** É terminantemente proibido inserir ou modificar textos diretamente nos arquivos HTML sem antes propor (com marcação **🔶**) e obter aprovação no documento canônico `docs/marketing/01-COPY-PAGINA.md`.
2. **Honestidade Absoluta:** Proibido inventar depoimentos, métricas irreais ou simulações falsas de clientes. A prova social baseia-se no **Convite de Fundador**, nos benefícios de adesão ao Beta e em números calculáveis da realidade industrial.
3. **Consumo de Imagens do P3:** Cada seção da página de vendas v2 contará com slots visuais dedicados, consumindo os ativos profissionais especificados e otimizados na frente P3 (`PLANO-03-IMAGENS.md`), eliminando a dependência de prints brutos do painel em todas as seções.

---

## 2. Quadro de Absorção de Melhorias (M1–M8 ➔ S1–S8)

O plano anterior (`docs/PLANEJAMENTO/PLANO-MELHORIAS-PAGINA-VENDAS.md` — existe, conferido; após a S8 ganha `Remover até:` e vai para `docs/_arquivo/`) mapeou melhorias críticas que foram absorvidas e distribuídas na nova arquitetura do site v2:

| Melhoria Original (Plano Antigo) | Diagnóstico & Valor B2B | Sessão de Absorção no v2 |
| :--- | :--- | :--- |
| **M1: Acessibilidade Semântica (a11y)** | Skip-links, `aria-hidden` em SVGs decorativos e `aria-controls` nos accordions do FAQ. | **S1 (Esqueleto) e S5 (FAQ/Conversão)** |
| **M2: SVGs Semânticos (DOR-03 / PROVA-03)** | Substituição do emoji texto `🇧🇷` por SVG vetorial de escudo/pin e troca de bolha genérica no card "Torre de Babel". | **S1 (Tokens/Badges) e S4 (Dores)** |
| **M3: SmartScreen Colapsado (`<details>`)** | Ocultar a simulação visual de erro/tela azul do Windows dentro de um accordion fechado por padrão para reduzir ansiedade no clique. | **S5 (Conversão e Formulário)** |
| **M4: Microcopy de Transparência nos CTAs** | Padronizar sob todos os botões: *"Grátis até 01/09/2026 · Só pede seu e-mail · Windows · Offline · Sem cartão"* (versão única — igual à da S2). | **S2 (Copy) e S3/S5 (CTAs)** |
| **M5: Hierarquia de ROI (Hora-Máquina Parada)** | Colocar o sangramento financeiro por fuso parado (R$150–250/h) no topo do bloco de economia, falando a língua do Dono/Gestor. | **S2 (Copy 🔶) e S4 (Seção ROI)** |
| **M6: Imagem Exclusiva no Pilar 1 (SOL-01)** | Eliminar imagem duplicada do Hero, aplicando recorte em zoom focado na montagem de regras e chips no compositor central. | **S4 (Seções de Leitura)** |
| **M7: Calculadora Interativa de ROI** | Card JS onde o gestor simula sua economia mensal (horas ganhas × valor da hora-máquina). | **S5 (Conversão e ROI Interativo)** |
| **M8: Foto de Autoridade do Fundador** | Substituição da introdução textual por foto real no chão de fábrica e citação em 1ª pessoa (PROVA-04). | **S4 (Seções de Leitura / Prova)** |

---

## 3. Detalhamento das Sessões de Execução (Atômicas)

### Sessão S1 — Esqueleto v2, Design System e Tokens
- **Objetivo:** Criar o diretório `site/v2/` e inicializar os arquivos `index.html`, `mobile.html` e `style.css`, importando os tokens e classes canônicas do novo Manual da Marca (PLANO-01) e aplicando as fundações de acessibilidade (a11y).
- **Arquivos-chave:** `site/v2/index.html` (novo), `site/v2/style.css` (novo), `docs/_canonico/03-DESIGN-SYSTEM.html`.
- **Ações:**
  1. Estruturar o HTML5 semântico (`<header>`, `<main>`, `<section>`, `<footer>`) com skip-link oculto no topo (`<a href="#conteudo" class="skip-link">Pular para o conteúdo</a>`).
  2. Importar variáveis globais no `:root` de `style.css` (`--brand-blue`, `--cta-orange`, `--surface-dark`, família `--vc-*` — nomes reais do `02-DS-PAGINA.html`), espelhando o Manual da Marca (após a fusão do P1, a fonte passa a ser o `03-DESIGN-SYSTEM.html`).
  2b. **Tipografia IBM Plex Sans/Mono self-hosted** (decisão v1.1): substituir o `@import` do Google Fonts por `@font-face` local (copiar os `.ttf` de `flownc/assets/fonts/`) com `font-display: swap` — cumpre a regra de zero dependências externas e elimina o bloqueio de render do CDN.
  3. Implementar as classes de botões canônicos (`.btn.cta`, `.btn.ghost`) e badges vetoriais (`.badge-national` com SVG PROVA-03, eliminando emojis em texto).
  4. **Configurar lazy-loading nativo em todo o esqueleto:** Todas as tags `<img>` e `<iframe>` abaixo do fold devem incluir `loading="lazy"`. Apenas a imagem Hero (above-the-fold) carrega eagerly. Definir atributos `width` e `height` explícitos em cada `<img>` para evitar Layout Shift (CLS ≤ 0.1).
  5. **Estabelecer orçamento de peso da página:** Desktop ≤ 800 KB total, Mobile ≤ 500 KB. Nenhuma dependência JS externa (jQuery, GSAP, etc.) — toda interatividade em Vanilla JS.
- **Critério de Conclusão Mensurável:** Página em branco ou esqueleto base renderiza com tokens aplicados, skip-link focável por teclado (Tab), sem erros no console, validação HTML5 limpa e `loading="lazy"` aplicado em todos os slots de imagem abaixo do fold.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S2 — Copy Canônica B2B (Propostas 🔶 no Contrato)
- **Objetivo:** Atualizar e aprovar no contrato de marketing (`01-COPY-PAGINA.md`) todas as evoluções redacionais focadas no decisor industrial (Dono/Gestor), microcopy de transparência e reestruturação da argumentação de ROI antes de escrever o código das seções.
- **Arquivos-chave:** `docs/marketing/01-COPY-PAGINA.md`.
- **Ações:**
  1. Propor (🔶) a reestruturação da seção de ROI/Economia: alçar o argumento de **Hora-Máquina Parada e Quebra de Ferramenta** ao topo da hierarquia argumentativa (fuso parado = sangramento financeiro prioritário).
  2. Padronizar no contrato a microcopy sob todos os CTAs primários: *"Grátis até 01/09/2026 · Só pede seu e-mail · Windows · Offline · Sem cartão"*.
  3. Revisar chamadas para incorporar o vocabulário industrial correto ("fábrica", "usinagem", "tempo de setup", evitar termos burocráticos ou genéricos).
- **Critério de Conclusão Mensurável:** Arquivo `01-COPY-PAGINA.md` contém todas as propostas marcadas com 🔶. O Mestre revisa e autoriza ("pode seguir") a consolidação da copy.

### Sessão S3 — Seções Dark e Hero de Impacto
- **Objetivo:** Construir o cabeçalho, navegação enxuta e a seção Hero em `site/v2/index.html`, aplicando estética premium (Dark Mode, Glassmorphism discreto, gradientes de profundidade) e integrando o slot da imagem principal.
- **Arquivos-chave:** `site/v2/index.html`, `site/v2/style.css`, `docs/marketing/01-COPY-PAGINA.md` (§1 Hero).
- **Ações:**
  1. Montar a barra de navegação com a logo oficial (`logo_flownc.png`), selo `v4.0 Beta` e CTA de header.
  2. Construir o bloco Hero com a headline aprovada, sub-headline de impacto industrial, botão primário com microcopy e selo de garantia de funcionamento offline.
  3. Configurar o container de mídia do Hero (consumindo a imagem `HERO-01` ou loop em vídeo `HERO-01b` gerados no P3). **A imagem Hero é o único asset com `loading="eager"` e deve incluir `<link rel="preload">` no `<head>` para otimizar o LCP.** Formato WebP, peso ≤ 150 KB.
- **Critério de Conclusão Mensurável:** Seção Hero renderiza com acabamento visual de agência premium, responsiva em monitores largos (1440px+), sem overflow horizontal, LCP ≤ 3 s medido no DevTools (Slow 3G) e exibindo perfeitamente a copy canônica aprovada na S2.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S4 — Seções de Leitura (Dores, Solução, ROI e Imagens)
- **Objetivo:** Implementar o corpo explicativo da página de vendas (Grade de Dores, Os 3 Pilares da Solução, Tabela/Cards de Economia de ROI e Bloco de Prova/Autoridade), aplicando os SVGs semânticos e slots de imagens especializadas do P3.
- **Arquivos-chave:** `site/v2/index.html`, `site/v2/style.css`, `docs/marketing/03-SPEC-IMAGENS.md`.
- **Ações:**
  1. Construir a grade de Dores B2B, aplicando no Card 3 ("Torre de Babel") o SVG vetorial oficial da ficha **DOR-03** (incompatibilidade/shuffle), com atributo `aria-hidden="true"`.
  2. Montar os 3 Pilares da Solução, inserindo no Pilar 1 a nova imagem de detalhe de edição em lote (`SOL-01`, crop em zoom no compositor central), eliminando a duplicação histórica com o Hero.
  3. Construir a seção de ROI/Economia dando destaque visual absoluto (Callout Box de Liderança) ao custo da Hora-Máquina Parada, ancorado pelo ícone de spindle (**ROI-02**).
  4. Estruturar a área de Autoridade do Fundador com slot preparado para a foto real no chão de fábrica (**PROVA-04**) e citação em 1ª pessoa.
- **Critério de Conclusão Mensurável:** Todas as seções intermediárias estão implementadas, com hierarquia visual clara, sem duplicação de imagens, com SVGs acessíveis e alinhamento perfeito às dores de gestão financeira da fábrica.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S5 — Módulo de Conversão, SmartScreen e Calculadora JS
- **Objetivo:** Implementar a zona de conversão de alto impacto no rodapé da página: Formulário de captura de leads honesto, Accordion colapsado do Guia SmartScreen, FAQ acessível e Calculadora Interativa de ROI em tempo real.
- **Arquivos-chave:** `site/v2/index.html`, `site/v2/style.css`, `site/v2/js/script.js` (novo).
- **Ações:**
  1. Montar o bloco `#baixar` com formulário conectado ao endpoint de conversão (Cloudflare D1 / Pages Functions), mantendo validação nativa sem falsas mensagens de "enviado".
  2. Encapsular o Guia SmartScreen em um elemento `<details class="smartscreen-box">` fechado por padrão com o summary: *"🛡️ Primeira vez abrindo no Windows? Veja como liberar o app em 3 passos ↓"*.
  3. Implementar a **Calculadora Interativa de ROI** em `js/script.js` (sliders de Nº de Máquinas e Valor da Hora-Máquina), calculando em tempo real a economia financeira mensal e horas salvas.
  4. Vincular os painéis do FAQ via atributos semânticos (`aria-controls="faq-panel-X"`, `id="faq-panel-X"`).
- **Critério de Conclusão Mensurável:** Calculadora de ROI responde instantaneamente ao arrasto dos sliders com cálculos matemáticos corretos. O bloco SmartScreen inicia recolhido e expande sem quebrar o layout. O formulário e FAQ funcionam com perfeição em acessibilidade por teclado.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S6 — Versão Mobile Dedicated (`site/v2/mobile.html`)
- **Objetivo:** Construir e otimizar a experiência móvel em arquivo dedicado (`site/v2/mobile.html`), garantindo carregamento ultrarrápido, navegação adaptada ao toque (touch targets ≥48px) e redirecionamento de tela pequeno.
- **Arquivos-chave:** `site/v2/mobile.html` (novo), `site/v2/style.css`, `site/v2/js/mobile.js`.
- **Ações:**
  1. Adaptar o layout desktop para coluna única vertical em `mobile.html`, convertendo tabelas complexas de ROI em cards empilhados de fácil leitura.
  2. Otimizar tamanhos de fonte, espaçamentos laterais (`padding: 16px`) e garantir que todos os botões e áreas interativas tenham no mínimo 48x48px.
  3. Implementar verificação de viewport em `index.html` para direcionamento transparente de dispositivos móveis para `mobile.html`.
- **Critério de Conclusão Mensurável:** Teste de emulação mobile no DevTools (360px e 390px de largura) comprova ausência total de rolagem horizontal (`overflow-x: hidden`), textos perfeitamente legíveis sem zoom e botões confortáveis ao toque.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S7 — QA Integral e Auditoria de Performance
- **Objetivo:** Executar a bateria final de testes de qualidade no ambiente isolado, verificando o cumprimento de todas as diretrizes do plano antigo e novas especificações de performance.
- **Arquivos-chave:** Todos em `site/v2/`.
- **Ações:**
  1. Verificação semântica e de acessibilidade (a11y): checar skip-links, atributos `aria-*`, contraste de cores em todas as seções e navegação 100% por Tab.
  2. Inspeção de console: garantir zero mensagens de erro, warning ou vazamento de memória nos scripts da calculadora e interações.
  3. Auditoria de ativos: comprovar que todas as imagens servidas estão no formato WebP otimizado (com fallback adequado) e com atributos de dimensões (`width`/`height`) explícitos para evitar Layout Shift (CLS).
  4. **Auditoria de lazy-loading:** Confirmar que `loading="lazy"` está presente em toda `<img>` e `<iframe>` abaixo do fold. Verificar que nenhum asset below-the-fold bloqueia o LCP.
  5. **Teste de orçamento de peso:** Confirmar via DevTools Network que Desktop ≤ 800 KB e Mobile ≤ 500 KB (total transferido). Nenhuma imagem individual acima de 150 KB (fundos) ou 80 KB (cards).
  6. **Teste de carregamento:** LCP ≤ 3 s em emulação Slow 3G (Chrome DevTools Performance). CLS ≤ 0.1.
  7. **Zero dependências externas:** Confirmar que nenhum CDN externo ou biblioteca JS/CSS de terceiros foi incluída.
- **Critério de Conclusão Mensurável:** O site em `site/v2/` atinge LCP ≤ 3 s, CLS ≤ 0.1, peso dentro do orçamento, zero erros no console, responsivo em todas as resoluções, sem dependências externas e pronto para substituir a versão antiga.
- **Gate de Aprovação:** Reportar o relatório de QA e aguardar "pode seguir" do Mestre para entrar na S8.

### Sessão S8 — Gate de Publicação e Troca Atômica
- **Objetivo:** Apresentar o site v2 concluído para revisão final do Mestre, obter a aprovação formal e executar a substituição limpa em produção.
- **Arquivos-chave:** `site/index.html`, `site/mobile.html`, `site/v2/*`.
- **Ações:**
  1. Apresentar o relatório completo de QA e o comparativo de evolução visual.
  2. Aguardar a autorização explícita e formal do Mestre ("pode publicar o site v2").
  3. Executar a **Troca Atômica**: mover/substituir os arquivos canônicos da raiz do site (`site/index.html`, `site/mobile.html`, `site/style.css`) pelos arquivos testados de `site/v2/`.
  4. Verificar o deploy no Cloudflare Pages e confirmar o funcionamento em produção.
- **Critério de Conclusão Mensurável:** Site no ar (URL de produção) atualizado para a versão v2 sem quedas de serviço, capturando leads perfeitamente e exibindo a nova identidade visual e copy B2B.
- **Gate de Aprovação Final P2:** Reportar sucesso do deploy e encerrar a frente de vendas.

---

## 4. Plano de Verificação e Definição de Pronto (DoD)

1. **Conferência de Copy:** Nenhuma palavra no site diverge do que foi aprovado em `docs/marketing/01-COPY-PAGINA.md`.
2. **Inspeção DOM e Acessibilidade:** `aria-hidden="true"` em todos os ícones decorativos; `aria-controls` nos accordions; skip-link funcional no topo do body.
3. **Teste de Interatividade:** Calculadora de ROI executando cálculos precisos e responsivos; `<details>` do SmartScreen abrindo e fechando com transição limpa sem alterar a largura da página.
4. **Verificação de Consumo WebP:** Todas as tags `<img>` apontam para arquivos otimizados gerados no P3, sem imagens pesadas em PNG/JPEG ou duplicações entre seções.
5. **Auditoria de Console Local:** Zero erros ou alertas em ferramentas de desenvolvedor durante a navegação em Desktop e Mobile.
6. **Validação de Lazy-loading:** Toda `<img>` below-the-fold contém `loading="lazy"` e atributos `width`/`height` explícitos. Apenas o Hero usa `loading="eager"` com `<link rel="preload">`.
7. **Orçamento de Peso Aprovado:** Peso total transferido ≤ 800 KB (Desktop) / ≤ 500 KB (Mobile). Nenhuma imagem individual excede 150 KB.
8. **Zero Dependências Externas:** Nenhuma biblioteca JS/CSS de CDN foi incluída (nem Google Fonts). Toda interatividade em Vanilla JS. Fonte IBM Plex Sans/Mono self-hosted via `@font-face` local com `font-display: swap` (decisão v1.1).
