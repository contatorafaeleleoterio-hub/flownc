# SPEC-IMAGENS.md — Especificação Visual e Criativa da Página de Vendas FlowNC (v1 Beta)

> **Versão:** 1.0 · 2026-07-03
> **Estratégia:** Versão C Híbrida — Ângulo ★ "Máquina rodando sem parar" + Visual Moderno (Editor 2D / Estabilidade).
> **Objetivo:** Ficha técnica executável para cada recurso visual da landing page v1, conectando o texto final (`01-COPY-PAGINA.md`) aos tokens do Design System (`02-DS-PAGINA.md`).

---

## 1. Diretrizes Gerais e Padrões Técnicos

### Regras de Otimização e Formatos
- **Capturas Reais (📷):** Capturadas do aplicativo real rodando no Windows. Exportadas em PNG sem perdas (ou BMP de alta precisão) e obrigatoriamente convertidas para **WebP (Qualidade 82)** para produção web.
- **Resoluções Retenção (@1x / @2x):** Todas as capturas devem ser salvas na resolução nativa 2× de captura (ex.: 1600×900 viram arquivos `@2x.webp` de alto DPI) e redimensionadas em 50% para a versão padrão `@1x.webp` para garantir nitidez em telas Retina sem pesar o LCP.
- **Gráficos e Ilustrações (🎨):** Gerados diretamente como **SVG Inline** ou **HTML+CSS puro** no código da página (`style.css`), utilizando variáveis canônicas do `:root` (`--brand-blue`, `--cta-orange`, `--bg-dark`, etc.). Nenhuma ilustração SVG deve depender de arquivos externos ou imagens bitmaps geradas por IA.

### Padrão de Dados de Demonstração no App (Para Capturas 📷)
Para evitar que o sistema pareça amador com nomes como `teste1.txt` ou `arquivo_novo.nc`, toda captura do app deve ser preparada no ambiente de QA com o seguinte conjunto de programas realistas de usinagem industrial:
- `TAMPA-MOLDE-01.nc` (Programa de desbaste pesado — G54)
- `O4521.nc` (Acabamento de cavidade — G54)
- `EIXO-PINHAO-OP1.nc` (Torneamento / Canal — G55)
- `FLANGE-ADAPTADORA.nc` (Furação e Rosca — G54)
- `SUPORTE-FIXACAO-R02.nc` (Fresamento de contorno — G56)
- `BUCHA-GUIA-DIN.nc` (Usinagem interna — G54)
- `PLACA-BASE-INJ.nc` (Faceamento — G54)

---

## 2. Fichas de Produção — Capturas Reais do App (📷)

### 📷 HERO-01 — Vitrine Principal: Edições em Lote Prontas para Execução
* **Seção:** Bloco 1 — Hero (`#inicio`).
* **Função Visual:** Provar imediatamente a promessa da headline ("prepara a fila inteira em minutos"). O visitante vê a lista de programas preenchida com chips de alteração e o botão "Executar" aceso em laranja.
* **Estado do App a Preparar:**
  - **Tema:** Dark mode nativo do FlowNC.
  - **Lista de Programas (Esquerda):** 7 a 8 arquivos carregados com as checkboxes marcadas (`.chk.checked`).
  - **Edições Montadas (Chips na linha):** Pelo menos 4 arquivos exibindo chips de alteração laranja, como `[Substituir M08 → M07]` e `[Renomear + O4500]`.
  - **Indicadores de Estado:** Um programa com badge verde de sucesso `[✓ Executado]` e um programa com ícone discreto de aviso `[⚠]`.
  - **Compositor de Lote (Topo Central):** Aba "Substituir" ativa, com campos preenchidos: *Buscar:* `M08`, *Trocar por:* `M07`.
  - **Botão de Ação:** Botão principal **[Executar (5)]** aceso em laranja marca `--cta-orange`.
* **Dimensões e Captura:** Janela maximizada ou fixada em `1600×900` (escala 2×, render real do QWebEngineView).
* **Tratamento / Crop:** Captura da tela inteira com borda de janela limpa (estilo macOS ou Windows 11 com sombra). Pode receber inclinação sutil de 3° em CSS/wrap de apresentação, mas o arquivo base deve ser frontal e nítido.
* **Arquivo Final:** `assets/img/hero-lote-completo@2x.webp` e `hero-lote-completo@1x.webp`.

---

### 📷 SOL-02 — Validação e Relatório de Auditoria
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 2: "Conferir antes de gravar").
* **Função Visual:** Evidenciar a segurança do sistema (Pilar 4 de UX: Transparência e Reversibilidade), mostrando o relatório exato de impacto antes ou após a modificação em massa.
* **Estado do App a Preparar:**
  - **Tela:** Modal de Relatório de Conferência / Resultado de Execução (`#modal-report` ou gaveta de inspeção abertos).
  - **Conteúdo:** Tabela mostrando 5 programas analisados. 4 marcados com `✓ 12 substituições aplicadas` e 1 linha em destaque de aviso: `⚠ TAMPA-MOLDE-01.nc: Código T12 não encontrado no programa`.
* **Dimensões e Captura:** Crop focado na caixa do modal/relatório com o fundo da lista em sobreposição (overlay escurecido). Resolução mínima do recorte `1000×700` (@2x).
* **Arquivo Final:** `assets/img/solucao-relatorio-auditoria@2x.webp` e `@1x.webp`.

---

### 📷 SOL-03 — Editor 2D Moderno (CodeMirror 6 + Syntax Highlighting)
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 3: "Editor com realce de sintaxe e proteção").
* **Função Visual:** É a imagem-vitrine da modernização da Versão C Híbrida. Mostra que o FlowNC não é um bloco de notas cinza, mas um editor técnico de precisão com realce de comandos CNC por família de cores.
* **Estado do App a Preparar:**
  - **Modo:** Editor 2D aberto na gaveta/painel direito com o arquivo `O4521.nc` ativo.
  - **Área do Código:** CodeMirror 6 exibindo trecho realista de programação ISO com sintaxe colorida (ex.: G-codes em azul, M-codes em laranja, ferramentas T em dourado, comentários em cinza).
  - **Linha Selecionada:** Brilho sutil de destaque na linha `N120 G43 H01 Z100.0 M08` (simulando navegação de busca ou clique no chip).
  - **Paleta de Snippets:** Barra lateral/superior do editor exibindo os botões de blocos rápidos salvos (`+ Cabeçalho Padrão`, `+ Fim de Programa`, `★ G54`).
* **Dimensões e Captura:** Recorte focando na metade direita do app (Editor + Gutters numerados + Barra de ferramentas do editor). Resolução aproximada do crop `1200×850` (@2x).
* **Arquivo Final:** `assets/img/solucao-editor-2d@2x.webp` e `@1x.webp`.

---

### 📷 SOL-04 — Perfis Isolados de Máquina e Snippets da Família
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 4: "Biblioteca operacional por máquina").
* **Função Visual:** Mostrar a organização por máquina física (ex.: Torneamento vs Centro de Usinagem), provendo segurança de que comandos de um torno não vazam para uma fresadora.
* **Estado do App a Preparar:**
  - **Topo do App:** Dropdown seletor de máquina aberto ou destacado mostrando opções: `Torno Nardini CNC` (ativo), `Centro Romi D800`, `Centro Haas VF-2`.
  - **Gaveta de Biblioteca / Snippets:** Lista de famílias operacional na paleta com itens customizados da máquina: `Troca de Palete`, `Ativar Refrigerante Alta Pressão`, `Zero Peça G55`.
* **Dimensões e Captura:** Recorte vertical/quadrado focado no canto superior (Seletor + Paleta aberta). Resolução `800×800` (@2x).
* **Arquivo Final:** `assets/img/solucao-perfil-maquina@2x.webp` e `@1x.webp`.

---

### 📷 FIM-01 — Faixa de Fechamento (Reuso Inteligente do Hero)
* **Seção:** Bloco 9 — Fechamento (`#baixar` / Rodapé de conversão).
* **Função Visual:** Reativar a memória visual do produto no momento final da decisão do usuário antes de clicar em "Baixar Grátis".
* **Especificação Técnica:** Reutilização do arquivo base do `HERO-01` (`hero-lote-completo@2x.webp`), aplicado como background de uma faixa horizontal com crop focado na região dos chips e botão Executar, esmaecida sob um gradiente azul/escuro pesado (`rgba(10, 14, 26, 0.85)`). Não requer nova captura no app.

---

## 3. Fichas de Produção — Elementos Gráficos e SVGs Inline (🎨)

### 🎨 HERO-03 — Fundo Atmosférico com Código G em Marca D'água
* **Seção:** Background absoluto do Bloco 1 (`#inicio`).
* **Composição:** Padrão sutil em SVG de linhas de código CNC flutuando com baixíssima opacidade sobre o fundo esverdeado/escuro `--bg-dark` (`#0A0E1A`).
* **Conteúdo Textual do SVG:**
  `% O1001 (USINAGEM CAV AUTO)`
  `G17 G21 G90 G40 G80`
  `G54 X-45.2 Y12.8 S4500 M03`
  `G43 H01 Z50.0 M08`
* **Especificação CSS:** `color: rgba(46, 107, 230, 0.07); font-family: var(--mono); font-size: 14px; user-select: none; pointer-events: none;`.

---

### 🎨 DOR-01 — "O Jeito Antigo": O Caos do Bloco de Notas
* **Seção:** Bloco 2 — O Problema (`#problema`).
* **Composição:** Ilustração estruturada em HTML+CSS/SVG mostrando 3 janelas do Bloco de Notas do Windows sobrepostas e desorganizadas.
* **Elementos da Ilustração:**
  - Janela 1: `O2583.txt - Bloco de Notas` (com cursor piscando e código sem cor).
  - Janela 2: `O2584.txt` sobreposta, com destaque vermelho informal em um erro de digitação (`G544 X100` — erro humano).
  - Janela 3: Um aviso amarelo flutuante simulando dúvida do operador: *"Será que eu já troquei o Z nesta peça?"*.
* **Paleta:** Contraste intencional usando cinza desbotado (interface antiga) versus indicadores de alerta vermelho `--err` (`#EF4444`).

---

### 🎨 DOR-02 — Ícones Lineares de Agravantes Operacionais (3 Ícones SVG)
* **Seção:** Bloco 2 — Cards de Agravantes (`#problema`).
* **Estilo:** Ícones vetoriais lineares (traço 2px), renderizados em `--brand-blue` (`#2E6BE6`) sobre fundo `--surface-light`.
* **Especificação Individual:**
  1. **Retrabalho Invisível:** Ícone de setas circulares em loop com um relógio no centro.
  2. **A Torre de Babel:** Ícone de dois documentos de texto conectados por um símbolo de "indefinido/interrogação" (representando programas de CAMs diferentes na mesma fila).
  3. **Medo e Tensão:** Ícone de um botão de emergência industrial (E-Stop) ou raio de alerta engrenado.

---

### 🎨 ROI-01 — Infográfico Comparativo: "5 Horas vs 3 Minutos"
* **Seção:** Bloco 4 — Economia e ROI (`#economia`).
* **Composição:** Gráfico de barras horizontais em SVG/CSS limpo de alto impacto em container escuro (`--surface-dark`).
* **Barra 1 (Antes - Manual no Bloco de Notas):**
  - Largura: `100%`.
  - Cor: Cinza opaco (`#475569`).
  - Rótulo Interno: `Edição manual arquivo por arquivo: ~5 horas/semana`.
* **Barra 2 (Depois - Com FlowNC):**
  - Largura: `8%` (proporcional, evidenciando a redução drástica).
  - Cor: Laranja de conversão vibrante `--cta-orange` (`#E85D04`).
  - Rótulo Interno: `Lote conferido no FlowNC: ~3 minutos`.

---

### 🎨 ROI-02 — Card de Estrutura de Custos ("O que custa mais caro?")
* **Seção:** Bloco 4 — Economia e ROI (`#economia`).
* **Composição:** Card visual em HTML+CSS dividindo a tela em duas colunas.
* **Coluna Esquerda:** `Licença de Software CAM / Ferramenta de Corte` (Rótulo discreto, cinza `--tx-2-dark`).
* **Coluna Direita (Destaque Laranja):** `Hora-Máquina Parada Esperando Programa` (Texto em `--f-h3`, bold, com ícone de cronômetro vermelho/laranja ao lado).

---

### 🎨 ROI-03 — A Linha do Turno 24h (Antes × Depois) — Ângulo ★
* **Seção:** Bloco 4 — Economia e ROI (`#economia`). É a ilustração central da Versão C Híbrida ("Máquina rodando sem parar").
* **Composição:** Duas linhas do tempo horizontais paralelas (SVG) representando um turno contínuo de 24 horas de um Centro de Usinagem.
* **Linha A (Sem FlowNC — Setup Gargalo):**
  - Blocos verdes curtos (`Usinagem Peça 1`) seguidos de longos buracos pretos/vermelhos marcados como: `[1h40m: Máquina Parada — Operador editando G55 no PC]`.
* **Linha B (Com FlowNC — Fila Rodando):**
  - Blocos verdes contínuos colados uns nos outros varando o turno da noite (`Usinagem Peça 1` → `Peça 2` → `Peça 3`).
  - Rótulo acima do ponto de transição: `⚡ Fila conferida em 3 minutos no FlowNC — Máquina não para`.

---

### 🎨 PROVA-03 & OFERTA-02 — Selos de Confiança e Identidade
* **Seção:** Bloco 6 (Prova) e Bloco 7 (Oferta Beta).
* **PROVA-03 (Selo Nacional):** Badge em SVG com contorno pílula (`--radius-pill`), fundo `--surface-light`, ícone sutil nas cores da bandeira (verde/amarelo discretos ou azul técnico) com o texto mono: `FEITO NO BRASIL POR PROGRAMADORES CNC`.
* **OFERTA-02 (Garantia / Trial Beta):** Selo técnico circular ou pílula em azul `--brand-blue` informando: `BETA GRÁTIS ATÉ 01/09/2026 · SEM CARTÃO DE CRÉDITO`.

---

### 🎨 FIM-02 — Logomarca Oficial Branca para o Rodapé
* **Seção:** Bloco 9 — Rodapé (`footer`).
* **Composição:** Uso obrigatório da arte master derivada de `docs/logo/` (`logo_flownc.png` ou string canônica em base64 `logo_flownc.b64.txt`).
* **Regra Inegociável:** Proibido recriar a logo por IA ou digitar texto estilizado com fontes genéricas. A logo deve ser exibida com alta fidelidade, mantendo as **3 barras inclinadas de velocidade** preservadas intactas.

---

## 4. Ordem e Checklist de Produção

### Cronograma Executivo (Sessão P4 e P5)
1. **Sessão P4 (Capturas):** O agente ou operador de QA abre o FlowNC rodando o build mais recente, carrega os 7 arquivos padrão de demonstração (`TAMPA-MOLDE-01.nc`, etc.), ajusta a janela para 1600×900 e extrai os arquivos brutais em PNG. Em seguida, roda conversão em lote para `.webp` (q=82) nas escalas `@2x` e `@1x` dentro de `site/assets/img/`.
2. **Sessão P5 (Montagem HTML):** Os SVGs listados em `HERO-03`, `DOR-01`, `DOR-02`, `ROI-01/02/03` e selos são programados diretamente no código da landing page, garantindo carregamento instantâneo (Zero requisições HTTP adicionais para artes gráficas).
