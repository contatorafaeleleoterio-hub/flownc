> [!NOTE]
> **PLANO ABSORVIDO:** Este plano de melhorias (sessões M1 a M8) foi **absorvido e substituído** pelo plano P2 do Redesign Geral: `docs/PLANEJAMENTO/REDESIGN-GERAL/PLANO-02-PAGINA-VENDAS-V2.md`. As sessões e requisitos aqui descritos foram integrados à nova arquitetura do site v2 (em `site/v2/`). Mantenha este arquivo como referência histórica, mas execute pelo novo plano.

# Plano de Execução — Revisão e Melhorias da Página de Vendas FlowNC

> **Data:** 2026-07-04 · **Status:** Absorvido por `PLANO-02-PAGINA-VENDAS-V2.md`.
> **Alvo:** `site/index.html` (Desktop) e `site/mobile.html` (Mobile) + Contratos Canônicos (`docs/marketing/`).
> **Base de Diagnóstico:** Auditoria de usinabilidade, hierarquia semântica, copy B2B (Dono/Gestor), acessibilidade e **inventário visual canônico**, verificada e refinada contra a base de código real do FlowNC v4.

---

## 1. Verificação e Refinamento do Diagnóstico (O que procedeu vs. O que ajustamos)

Após cruzar a análise externa com os arquivos reais da página (`site/index.html`, `site/style.css`, `site/assets/img/`) e com a documentação canônica de marketing (`docs/marketing/01-COPY-PAGINA.md`, `03-SPEC-IMAGENS.md`), apresentamos o veredito refinado:

| Ponto Auditado | Diagnóstico Original | Nossa Verificação no Código Real | Ajuste / Refinamento para Implementação |
| :--- | :--- | :--- | :--- |
| **1. Aviso SmartScreen no Bloco de Conversão** | 🔴 *Crítico:* Simulação de tela azul ao lado do botão aumenta ansiedade no momento do clique. Mova para pós-envio ou accordion. | **Confirmado:** O bloco `.smartscreen-box` está exposto em `site/index.html:455-497` logo abaixo do form na seção `#baixar`. | **Refinamento:** Não removeremos o aviso (essencial para evitar abandono no boot do `.exe` sem assinatura EV). Em vez de depender só do pós-envio, vamos colapsar o bloco em um **accordion/details fechado por padrão** (*"O que esperar ao abrir no Windows pela primeira vez ↓"*). Isso limpa o visual da conversão e reduz o medo inicial. |
| **2. Microcopy de Transparência no CTA** | 🟡 *Moderado:* Rótulo "Baixar grátis" sugere download direto, mas exige e-mail. Adicionar microcopy "só o e-mail, 10s". | **Confirmado:** Os botões em `index.html:71, 212, 282` têm microcopy generalista (*"Grátis até 01/09 · Windows..."*). Só o Bloco 6 (`:416`) menciona *"Só pede um e-mail"*. | **Refinamento:** Para não violar a regra de CTA único no contrato (`01-COPY-PAGINA.md:22`), manteremos o texto do botão intacto (*"Baixar o FlowNC Beta (grátis)"*) e **padronizaremos a microcopy abaixo de todos os botões** para incluir: *"Grátis até 01/09/2026 · Só pede seu e-mail · Windows · Offline"*. |
| **3. Âncoras `#comparativo` e `#depoimentos` no Nav** | 🟢 *Menor:* Adicionar links para essas seções no menu superior. | **Divergência / Rejeitado:** Em `index.html:33-38`, o menu tem 4 links (*O Problema, Solução, Economia, FAQ*). Em `01-COPY-PAGINA.md:273`, o changelog registra que o menu foi **intencionalmente enxugado** em 03/07. | **Refinamento (Não aplicar):** Rejeitamos essa sugestão. O menu enxuto foi decisão deliberada para evitar sobrecarga cognitiva no header. Além disso, a seção `#depoimentos` ainda não possui depoimentos reais (regra anti-invenção), exibindo apenas benefícios de fundador. Linkar para ela geraria expectativa frustrada. |
| **4. Imagem Duplicada (Hero × Pilar 1)** | 🟡 *Moderado:* A imagem `hero-lote-completo@2x.png` é usada idêntica no Hero e no Pilar 1, quebrando o "tour pelo produto". | **Confirmado:** `site/index.html:77` e `site/index.html:153` apontam exatamente para o mesmo arquivo PNG. | **Refinamento:** Especificado em `03-SPEC-IMAGENS.md` a nova ficha **`SOL-01`**. Produziremos um novo screenshot focado no **compositor de abas e nos chips de alteração montados** (crop em zoom), diferenciando o Pilar 1 da visão geral do Hero. |
| **5. Hierarquia Visual no Bloco Economia/ROI** | 🟡 *Moderado:* O card "Hora-máquina parada" (R$150–250/h) está visualmente subordinado à tabela de mão de obra (R$100/lote). | **Confirmado:** Em `index.html:227-279`, a seção `#economia` começa pela tabela de tempo/operador e relega o fuso parado aos cards finais. Em `01-COPY-PAGINA.md:19`, o público pagante é o **dono/gestor**, não o operador. | **Refinamento:** Inverteremos a arquitetura da seção `#economia`. O bloco abrirá com um **headline/card dramático sobre Hora-Máquina Parada e Quebra de Ferramenta** (o maior sangramento financeiro para o gestor), ancorado com ícone de spindle (`ROI-02`), usando a tabela de economia de tempo como apoio. |
| **6. Calculadora Interativa de ROI** | 🟡 *Moderado:* A pesquisa sugere calculadora interativa em vez de apenas tabela estática. | **Analisado:** A página usa apenas uma tabela HTML e gráfico de barras fixas CSS (`ROI-01`). | **Refinamento:** Uma calculadora JS interativa (nº de programas/máquinas × valor da hora) aumenta muito o tempo na página e o engajamento B2B. Por exigir fórmulas validadas contra a regra *"uma verdade por número"*, entra como etapa condicional na Fase 4. |
| **7. Consistência do Ícone Nacional & Torre de Babel** | 🟢 *Menor:* Emoji 🇧🇷 no badge nacional (`index.html:422`) e ícone de bolha de chat na dor #3 ("Torre de Babel"). | **Confirmado:** Emoji texto em `.badge-national` e ícone de chat genérico em `.pain-grid`. | **Refinamento:** Especificados em `03-SPEC-IMAGENS.md`: substituir o emoji 🇧🇷 por SVG de pin/escudo (`PROVA-03`) e a bolha de chat pelo SVG vetorial de incompatibilidade/shuffle (`DOR-03`), garantindo consistência visual e semântica de marca. |
| **8. Gaps de Acessibilidade (a11y)** | 🟢 *Menor:* Faltam `aria-hidden` em SVGs decorativos, `aria-controls`/`id` nos accordions e skip-link. | **Confirmado:** SVGs dos cards (`index.html:96, 104...`) sem `aria-hidden`. Accordions (`:512...`) sem `aria-controls` e `id`. Sem skip-link no top do body. | **Refinamento:** Correções técnicas imediatas de risco zero. Entram na Fase 1 para deixar o HTML 100% semântico e acessível para tecnologias assistivas. |
| **9. Foto do Fundador (Credibilidade Beta)** | 🟢 *Sugestão:* Substituir parágrafo de abertura por foto autêntica do Rafael no chão de fábrica. | **Analisado:** A seção `#depoimentos` abre hoje com texto explicativo sobre o programa beta. | **Refinamento:** Especificado como **`PROVA-04` (Opcional)** em `03-SPEC-IMAGENS.md`. Quando houver foto real em ambiente industrial (sem pose de stock photo), substituirá a introdução, gerando altíssima confiança B2B. |

---

## 2. Ordem de Execução e Estratégia por Risco/Custo

Seguindo o **Protocolo de Revisão de Plano (`PROTOCOLO-DE-REVISAO-DE-PLANO.md`)**, as melhorias foram reordenadas priorizando ações de **baixo custo técnico e risco zero de quebra visual** antes de modificações estruturais ou de narrativa. 

```
[FASE 1: Fundação & Acessibilidade] (Risco Zero / Custo Baixo)
  ├── Sessão M1: Acessibilidade Semântica HTML (Skip-link, aria-hidden, aria-controls)
  └── Sessão M2: Consistência Visual do Badge Nacional e Torre de Babel (SVGs)

[FASE 2: Conversão & Redução de Atrito] (Risco Baixo / Impacto Alto)
  ├── Sessão M3: Colapsar Guia SmartScreen em Accordion/Details Fechado
  └── Sessão M4: Padronização de Microcopy de Transparência nos CTAs

[FASE 3: Hierarquia B2B & Ativos Visuais] (Risco Médio / Impacto Muito Alto)
  ├── Sessão M5: Reestruturação da Hierarquia da Seção Economia (Foco em Fuso Parado + ROI-02)
  ├── Sessão M6: Produção e Aplicação de Nova Imagem para o Pilar 1 (SOL-01)
  └── Sessão M6b: Produção do Loop de Demonstração em Movimento (HERO-01b / Opcional)

[FASE 4: Engajamento Interativo] (Condicional / Média Complexidade)
  ├── Sessão M7: Implementação de Calculadora Interativa de ROI em JS
  └── Sessão M8: Aplicação da Foto de Autoridade de Fundador (PROVA-04 / Quando Disponível)
```

---

## 3. Detalhamento das Sessões de Trabalho (Atomizadas para Execução)

> **Regra de Ouro de Copy e Imagem:** Nenhuma sessão pode alterar texto diretamente em `site/index.html` sem antes passar por `docs/marketing/01-COPY-PAGINA.md`. Toda alteração ou inserção de imagem/SVG deve respeitar as especificações e códigos de `docs/marketing/03-SPEC-IMAGENS.md`.

### FASE 1: Fundação & Acessibilidade

#### Sessão M1 — Acessibilidade Semântica HTML (a11y)
* **Objetivo:** Adequar a marcação de acessibilidade em desktop e mobile sem alterar layout ou estilos visuais.
* **Arquivos-chave (Lembrete: ler por range, ≤6 leituras):**
  - `site/index.html` (linhas 1-30, 90-130, 500-615)
  - `site/mobile.html` (ranges equivalentes de body, cards de dor e FAQ)
* **Ações:**
  1. Inserir link de salto no topo de `<body>`: `<a href="#inicio" class="skip-link" style="position:absolute;left:-9999px;top:4px;z-index:9999;padding:8px 16px;background:#2E6BE6;color:#fff;text-decoration:none;">Pular para o conteúdo principal</a>` (com foco visível via CSS em `style.css`).
  2. Adicionar atributo `aria-hidden="true"` e `focusable="false"` em todos os `<svg>` decorativos dentro de `.card-icon` (`index.html:96, 104, 112, 120`).
  3. Vincular botões do FAQ aos seus painéis: adicionar `id="faq-panel-1"` a `id="faq-panel-10"` nas divs `.accordion-content` e adicionar `aria-controls="faq-panel-X"` aos respectivos botões `.accordion-btn`.
* **Critério de Conclusão Mensurável:** Inspeção DOM comprova `aria-hidden` nos SVGs, skip-link focável com tecla Tab ao carregar a página, e painéis do FAQ devidamente mapeados com `aria-controls`. Zero alteração visual no layout padrão.

#### Sessão M2 — Consistência Visual de Ícones e Badge Nacional (SVGs)
* **Objetivo:** Eliminar o emoji `🇧🇷` no selo nacional e substituir o ícone da Torre de Babel por representação semântica correta, usando os SVGs canônicos do `03-SPEC-IMAGENS.md`.
* **Arquivos-chave:**
  - `docs/marketing/03-SPEC-IMAGENS.md` (Seção 4: DOR-03 e PROVA-03)
  - `site/index.html` (linhas 112-115: card Torre de Babel; linha 421: `.badge-national`)
  - `site/mobile.html` (seções correspondentes)
  - `site/style.css` (estilos para `.badge-national`)
* **Ações:**
  1. Em `index.html` e `mobile.html`, substituir o `<svg>` do Card 3 (Torre de Babel) pelo código SVG inline oficial da ficha **`🎨 DOR-03`** (incompatibilidade/shuffle), garantindo atributo `aria-hidden="true"`.
  2. Substituir o texto do emoji `🇧🇷` em `.badge-national` pelo SVG vetorial da ficha **`🎨 PROVA-03`** (Opção A: Pin de Localização ou Opção B: Escudo de Confiança).
  3. Em `style.css`, ajustar o alinhamento vertical (`display: inline-flex; align-items: center; gap: 6px;`) para que o ícone vetorial dialogue perfeitamente com a tipografia do selo.
* **Critério de Conclusão Mensurável:** O caractere `🇧🇷` é removido do código-fonte HTML. O selo "Feito no Brasil" e o card da Torre de Babel renderizam com ícones vetoriais nítidos em qualquer OS/navegador no Windows sem depender de fontes de emoji.

---

### FASE 2: Conversão & Redução de Atrito

#### Sessão M3 — Colapsar Guia SmartScreen em Accordion/Details
* **Objetivo:** Remover a barreira visual de ansiedade (simulação de tela azul de bloqueio do Windows) da área de decisão imediata do CTA de download, preservando a instrução técnica de suporte (`SMART-01`).
* **Arquivos-chave:**
  - `docs/marketing/01-COPY-PAGINA.md` (§7. Oferta Beta + download)
  - `site/index.html` (linhas 455-497: `.smartscreen-box`)
  - `site/style.css` (estilos para `.smartscreen-box` / `<details>`)
* **Ações:**
  1. No contrato `01-COPY-PAGINA.md`, atualizar a especificação do Guia SmartScreen para definir que o conteúdo deve ser encapsulado em um componente colapsável (fechado por padrão).
  2. Em `site/index.html:455-497`, envolver ou transformar a div `.smartscreen-box` em um elemento `<details class="smartscreen-details max-w-800">` com um `<summary>` convidativo e tranquilizador: **"🛡️ Primeira vez abrindo no Windows? Veja o que esperar e como liberar o app em 3 passos ↓"**.
  3. Em `style.css`, estilizar o `<summary>` para parecer um banner informativo limpo (borda azul sutil, cursor pointer, sem aparência de erro/bloqueio crítico), revelando os passos e as simulações apenas quando o visitante clicar.
* **Critério de Conclusão Mensurável:** Ao rolar até `#baixar`, o formulário de e-mail e o botão principal ficam limpos e em destaque absoluto. O bloco SmartScreen inicia recolhido e expande suavemente sem quebrar o layout ao clicar no summary.

#### Sessão M4 — Padronização de Microcopy de Transparência nos CTAs
* **Objetivo:** Eliminar a quebra de expectativa entre o clique nos botões superiores/hero e a chegada à seção `#baixar` (que solicita e-mail).
* **Arquivos-chave:**
  - `docs/marketing/01-COPY-PAGINA.md` (§1 Hero, §3 Solução, §4 Economia, §6 Prova)
  - `site/index.html` (linhas 72, 213, 283, 416)
  - `site/mobile.html` (CTAs correspondentes)
* **Ações:**
  1. Em `01-COPY-PAGINA.md`, registrar a padronização oficial da microcopy sob os botões de CTA primários para: **"Grátis até 01/09/2026 · Só pede seu e-mail · Windows · Offline · Sem cartão"**.
  2. Em `site/index.html` e `site/mobile.html`, atualizar os elementos `.micro-text` abaixo de cada `.btn-primary` para refletir exatamente essa copy.
* **Critério de Conclusão Mensurável:** Todos os botões de conversão da página exibem a microcopy padronizada no contrato, informando antecipadamente que o acesso é gratuito e solicita apenas o e-mail, reduzindo a taxa de abandono no formulário.

---

### FASE 3: Hierarquia B2B & Ativos Visuais

#### Sessão M5 — Reestruturação da Hierarquia da Seção Economia (Foco em Fuso Parado + ROI-02)
* **Objetivo:** Alinhar a argumentação financeira ao decisor de compra (Dono/Gestor Industrial), colocando o custo de **Hora-Máquina Parada e Quebra de Ferramenta** no topo da hierarquia da seção `#economia`, ancorado visualmente pelo ícone `ROI-02`.
* **Arquivos-chave:**
  - `docs/marketing/01-COPY-PAGINA.md` (§4. ROI / Economia)
  - `docs/marketing/03-SPEC-IMAGENS.md` (Seção 4: ROI-02)
  - `site/index.html` (linhas 219-286: `section#economia`)
  - `site/style.css` (estilos para destaque primário de ROI)
* **Ações:**
  1. Em `01-COPY-PAGINA.md`, propor a reestruturação do Bloco 4: o card *"Hora-máquina parada (R$150–250/h) e Quebra de Fresa (R$150–600)"* sobe para se tornar um **Destaque Primário (Callout Box ou H3 de Liderança)** logo após a introdução da seção. A tabela comparativa de tempo de digitação (5h vs minutos) desce para apoio operacional secundário.
  2. Em `site/index.html`, reorganizar o DOM do bloco `#economia`: posicionar o card de Hora-Máquina no topo, inserindo no cabeçalho desse card o SVG inline oficial da ficha **`🎨 ROI-02`** (spindle/engrenagem em laranja `--cta-orange`).
  3. Em `style.css`, aplicar estilo de destaque para esse card líder (ex.: borda laranja sutil, fundo `--surface-dark-2`, tipografia de valor em destaque).
* **Critério de Conclusão Mensurável:** Ao rolar até `#economia`, o primeiro número/impacto visual lido pelo gestor é ancorado pelo ícone industrial e refere-se ao sangramento de capital por fuso parado, e não ao custo de mão de obra de digitação do operador.

#### Sessão M6 — Produção e Aplicação de Nova Imagem para o Pilar 1 (SOL-01)
* **Objetivo:** Substituir a duplicação da imagem do Hero (`hero-lote-completo@2x.png`) no Pilar 1 por um ativo visual exclusivo, enriquecendo o tour pelo produto e atendendo à ficha **`📷 SOL-01`**.
* **Arquivos-chave:**
  - `docs/marketing/03-SPEC-IMAGENS.md` (Seção 3: SOL-01)
  - `docs/marketing/01-COPY-PAGINA.md` (§3. Solução - Pilar 1)
  - `site/index.html` (linha 153: imagem do Pilar 1)
* **Ações:**
  1. Seguir as diretrizes de captura em `03-SPEC-IMAGENS.md`: abrir o FlowNC no Windows com os arquivos de demonstração industrial (`O2583.nc`, etc.), configurar a troca `M08 → M07` no compositor central e posicionar o cursor sobre o ícone de lápis de edição do chip na linha do arquivo.
  2. Realizar a captura em alto enquadramento, fazer o recorte em zoom no compositor e lista superior, otimizar para WebP qualidade 82 e salvar os pares em: `site/assets/img/solucao-edicao-lote@2x.webp` e `@1x.webp`.
  3. Atualizar a tag `<img>` em `site/index.html:153` para apontar para o novo asset `solucao-edicao-lote@2x.webp` (com fallback ou srcset para `@1x`).
* **Critério de Conclusão Mensurável:** A página deixa de exibir imagens duplicadas. O Hero mostra a visão geral do Lote, enquanto o Pilar 1 apresenta um detalhe visual aproximado focado na montagem de regras e chips.

#### Sessão M6b — Produção do Loop de Demonstração em Movimento (HERO-01b / Opcional)
* **Objetivo:** Adicionar demonstração dinâmica em vídeo/loop na seção inicial ou Pilar 1, aumentando a taxa de conversão em público B2B cético conforme recomendado na pesquisa e ficha **`📷 HERO-01b`**.
* **Ações:**
  1. Gravar tela de 5 a 8 segundos no Windows mostrando a montagem da regra `M08 → M07`, o clique em "Adicionar à Fila" e a animação dos chips brotando na lista de programas.
  2. Exportar em formato vídeo MP4/WebM sem áudio, altamente comprimido (<1.5 MB), configurado no HTML como `<video autoplay loop muted playsinline>`.
* **Critério de Conclusão Mensurável:** Vídeo em loop rodando suavemente na página sem degradar a métrica de LCP ou causar travamento de rolagem.

---

### FASE 4: Engajamento Interativo (Condicional / Aprimoramento)

#### Sessão M7 — Calculadora Interativa de ROI B2B em JS
* **Objetivo:** Implementar ferramenta interativa onde o gestor simula sua economia financeira real ao adotar o FlowNC, substituindo médias estáticas por engajamento personalizado.
* **Pré-requisito (Gate de Medição):** Fases 1, 2 e 3 100% concluídas e validadas no ar.
* **Arquivos-chave:**
  - `docs/marketing/01-COPY-PAGINA.md` (§4. ROI / Economia)
  - `site/index.html` (bloco `#economia`)
  - `site/js/script.js` (lógica de cálculo)
  - `site/style.css` (estilos da calculadora)
* **Ações:**
  1. Documentar em `01-COPY-PAGINA.md` as fórmulas oficiais e limites da calculadora, respeitando a honestidade de números:
     - *Inputs:* Nº de máquinas CNC (slider 1 a 20), Nº de programas editados/semana (slider 10 a 200), Valor médio da hora-máquina (R$100 a R$500, default R$180).
     - *Cálculo de Tempo:* Economia de 8 min por programa editado (10 min manual - 2 min lote conferido).
     - *Cálculo Financeiro:* Horas economizadas/mês × (Valor Hora-Máquina + R$25 de operador).
  2. Implementar o card interativo `.roi-calculator` em `index.html` com sliders HTML5 `<input type="range">`, estilizados em `style.css` com a identidade dark/laranja da marca.
  3. Em `js/script.js`, criar função reativa leve sem dependências que atualize os valores de economia em tempo real (Horas/mês ganhas e R$ economizados/mês) conforme o usuário move os sliders.
* **Critério de Conclusão Mensurável:** Calculadora 100% funcional, responsiva no celular e desktop, sem causar lag de scroll ou erros no console. Os números gerados são realistas e acompanhados de disclaimer de estimativa de mercado.

#### Sessão M8 — Aplicação da Foto de Autoridade de Fundador (PROVA-04 / Quando Disponível)
* **Objetivo:** Substituir a introdução textual do bloco `#depoimentos` por fotografia autêntica e citação em 1ª pessoa de Rafael Eleotério no chão de fábrica, conforme ficha **`📷 PROVA-04`**.
* **Pré-requisito:** Produção de foto real em ambiente de usinagem (proibida foto de stock/banco de imagens).
* **Ações:**
  1. Otimizar a fotografia para `assets/img/fundador-rafael@2x.webp` e `@1x.webp`.
  2. Em `01-COPY-PAGINA.md`, registrar a citação em 1ª pessoa sobre a motivação de criar o FlowNC.
  3. Atualizar o DOM da seção `#depoimentos` em `index.html` para exibir um card de autoridade de fundador com a foto, citação e cargo.
* **Critério de Conclusão Mensurável:** Seção de prova social enriquecida com credibilidade humana autêntica, alinhada à política anti-invenção do projeto.

---

## 4. Plano de Verificação e Qualidade (Definição de Pronto - DoD)

Para cada sessão concluída, o agente executante deve validar os seguintes pontos antes de submeter para aprovação do Mestre:

1. **Conferência de Copy Canônica:** Verificar via `git diff` que nenhuma alteração de texto foi feita em `site/index.html` sem estar idêntica e previamente aprovada em `docs/marketing/01-COPY-PAGINA.md`.
2. **Fidelidade ao Design System e Spec de Imagens:** Validar se todas as novas marcações utilizam as variáveis globais de `:root` de `style.css` e se os ícones/imagens cumprem as fichas de `docs/marketing/03-SPEC-IMAGENS.md`.
3. **Teste Responsivo e Sem Quebras:** Abrir `site/index.html` no navegador local em resolução Desktop (1440px) e Mobile (380px, via DevTools ou `mobile.html`), garantindo que accordions, skip-links e novas tabelas/cards não gerem rolagem horizontal indesejada (`overflow-x`).
4. **Inspeção de Console e Performance:** Verificar que o console JavaScript permanece sem erros ou avisos e que os novos assets WebP carregam instantaneamente sem degradar o LCP da página.
