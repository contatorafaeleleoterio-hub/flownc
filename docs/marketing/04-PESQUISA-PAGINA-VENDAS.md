# Documento Estratégico — Página de Vendas do FlowNC
> Versão refinada · 2026-07-02 · Base: pesquisa Deep Research + contexto real do produto (FlowNC v4).
> Marcações: **[DADO]** = fonte verificável · **[PADRÃO]** = recorrência em 3+ fontes · **[HIPÓTESE]** = inferência a validar.
> **Regra de ouro:** a página só promete o que o FlowNC v4 FAZ hoje. Linter em tempo real e tradução automática de dialetos são ROADMAP — aparecem no máximo como "em breve".
> **FASE ATUAL = BETA (2026-07-02):** a primeira versão da página opera em modo beta — CTA "Baixar o FlowNC Beta (grátis)", avaliação de ~60 dias com expiração embutida, sem cards de preço. Detalhes e consequências no **Anexo D**; plano operacional em `PLANO-BETA-TESTADORES.md`. A estrutura dos blocos abaixo vale para as duas fases; o que muda entre beta e lançamento está marcado no Anexo D.

# Índice

- [Sumário Executivo](#sumário-executivo)
- [1. Mercado](#1-mercado)
- [2. Concorrentes (Páginas de Venda)](#2-concorrentes-páginas-de-venda)
- [3. Oportunidades de Posicionamento](#3-oportunidades-de-posicionamento)
- [4. Estrutura Recomendada da Página (com especificação de imagem por bloco)](#4-estrutura-recomendada-da-página)
- [5. Design (Princípios 2024–2026)](#5-design-princípios-2024-2026)
- [6. Copywriting (Exemplos para FlowNC)](#6-copywriting-exemplos-para-flownc)
- [7. Arquitetura da Informação e Anti-Abandono](#7-arquitetura-da-informação-e-anti-abandono)
- [8. Plano de Testes A/B](#8-plano-de-testes-ab)
- [9. Inventário de Imagens (lista única de produção)](#9-inventário-de-imagens)
- [Anexo A: Evidências dos Concorrentes](#anexo-a-evidências-dos-concorrentes)
- [Anexo B: Glossário de Termos do Público](#anexo-b-glossário-de-termos-do-público)
- [Anexo C: Fontes](#anexo-c-fontes)
- [Anexo D: Decisões pendentes do Mestre](#anexo-d-decisões-pendentes-do-mestre)

# Sumário Executivo

As 10 decisões mais importantes:

1. **Posicionamento central:** "o primeiro editor CNC moderno em português, feito para a oficina brasileira". Nenhum concorrente ocupa esse espaço [HIPÓTESE forte — nenhuma página concorrente em PT-BR foi encontrada].
2. **Promessa nº 1 = edição em LOTE.** É o recurso mais diferenciado e mais fácil de quantificar: "altere 30 programas de uma vez, com pré-visualização e relatório". Concorrentes não destacam isso [PADRÃO]. E o lote habilita a promessa de nível superior para o GESTOR: **máquina rodando sem parar** — fila de programas pronta e conferida = magazine montado e produção emendada por horas (ângulo ★ da §3 e da Versão C).
3. **Conta de ROI explícita na página:** 30 programas × 10 min de edição manual = 5h de trabalho; com FlowNC, minutos. Ancorar contra hora-máquina parada (~R$150–250/h no BR [DADO a confirmar por região]) e custo de ferramenta quebrada (fresa/inserto R$150–600).
4. **Duas personas, uma página:** o programador usa, o dono paga. A página alterna blocos "produtividade/modernidade" (programador) e "custo/risco evitado" (dono). Os testes A/B separam as ênfases.
5. **Demo navegável é o trunfo visual:** o mockup HTML do FlowNC é navegável — usar como demo interativa embutida na página, coisa que NENHUM concorrente tem [PADRÃO: concorrentes usam só screenshots estáticos].
6. **Prova social honesta de produto novo:** sem inventar números. Usar programa Beta ("depoimentos dos primeiros usuários"), vídeo speed-run (edição manual vs FlowNC) e a própria demo como prova. Números fictícios ("100+ usuários") só depois de existirem de verdade.
7. **Oferta padronizada:** trial de **30 dias sem cartão** + garantia de reembolso de **30 dias** após a compra. (Prazo único em toda a página — ver Anexo D para decisão final do Mestre.)
8. **CTA único e repetido:** um só objetivo por página ("Testar grátis" / "Abrir a demo"), repetido no hero, após a solução, após o ROI e no fechamento, com sticky no menu. CTAs diferentes competindo entre si derrubam conversão [PADRÃO CRO].
9. **Design fiel à identidade:** azul FlowNC = marca, laranja #E85D04 = ação (botões), screenshots reais do app no tema claro (dark mode = roadmap; corrigido 2026-07-05) como protagonistas — não mockups genéricos de laptop.
10. **Honestidade como diferencial:** recursos de roadmap (linter em tempo real, tradução de dialetos) aparecem numa seção "O que vem por aí" — isso constrói credibilidade num público desconfiado de promessa exagerada [HIPÓTESE apoiada em tom de fóruns].

# 1. Mercado

**Tamanho e dinâmica.** O mercado global de software CNC (CAM + editores) foi avaliado em ~US$3,1 bi em 2023, crescimento de ~2,8% a.a. [DADO]. Não é mercado de massa: é nicho industrial pulverizado. No Brasil, dados específicos são escassos; o setor de máquinas-ferramenta movimentou ~US$900M em 2024 [DADO], com predominância de pequenas ferramentarias e oficinas de usinagem [HIPÓTESE].

**Tendências 2024–2026.** Migração global para SaaS/nuvem e entrada de IA no CAM [PADRÃO]. Porém o chão de fábrica brasileiro ainda privilegia desktop offline — internet instável na fábrica e políticas de TI restritivas [PADRÃO em fóruns/HIPÓTESE]. O FlowNC (desktop, offline, leve) está ALINHADO com essa preferência — isso é argumento de venda, não atraso.

**Licenciamento.** Grandes players migraram para assinatura; usuários pequenos resistem e preferem licença perpétua [HIPÓTESE consistente com reclamações recorrentes em fóruns]. Estratégia FlowNC: trial 30 dias → assinatura acessível E opção perpétua (quem odeia mensalidade tem porta de entrada).

**Consciência do cliente (escala Schwartz).** O programador CNC brasileiro está no estágio **problema-consciente**: sofre com retrabalho e medo de erro, mas majoritariamente NÃO sabe que existe "editor CNC moderno" — usa Bloco de Notas, Notepad++ ou o próprio controlador [PADRÃO em fóruns BR]. Consequência direta para a página: **não vender "o melhor editor CNC" (pressupõe categoria conhecida); vender a transformação** ("existe um jeito muito melhor de fazer o que você faz na mão hoje"). O bloco de dor vem ANTES da apresentação da categoria.

**Perfil demográfico.** Programador CNC BR: ~34 anos em média, ensino médio/técnico, ~93% homens, 44h/semana [DADO — CAGED/Portal Salário]. Perfil pragmático e desconfiado de novidade: precisa VER funcionando (daí o peso da demo e do vídeo) [HIPÓTESE].

**Decisor × usuário.** Programador usa; dono/gestor paga. A página fala com os dois: ganho de tempo e conforto para o técnico; custo evitado e produção protegida para o dono.

**Vocabulário BR (usar na copy):** "rodar programa", "zerar a peça", "estourar/quebrar ferramenta", "máquina parada", "programa da Fanuc/da Siemens", "chão de fábrica", "retrabalho". Evitar: jargão de marketing ("revolucionário", "disruptivo") e inglês desnecessário ("workflow", "features") [HIPÓTESE]. Glossário completo no Anexo B.

**Promessas saturadas (evitar):** "o mais usado do mundo", "editor completo/full-featured", "aumente sua produtividade" (genérico) [PADRÃO]. **Ângulos abertos:** idioma/local, edição em lote quantificada, UX moderna vs "cara de 2005", suporte em português, demo sem cadastro.

# 2. Concorrentes (Páginas de Venda)

Transcrições literais no Anexo A. Síntese por concorrente:

- **CIMCO Edit** — página institucional sóbria. Hero funcional ("CNC program editing and simulation"), bullets de recursos (file compare, backplot), trial 30 dias, sem preço na página principal, sem prova social relevante, sem quebra de objeção. Emocionalmente fria [PADRÃO do setor].
- **Predator CNC Editor** — o mais "vendedor": "industry's most widely used", versão Light grátis como isca, preço explícito (US$575 único ou US$250/ano), garantia 30 dias, reviews 5 estrelas, tabela comparativa de edições, FAQ técnico. É o benchmark de estrutura comercial do nicho.
- **NCPlot** — site estático desatualizado, tom didático, US$299, trial 15 dias, foco Macro B. Zero persuasão. Visual "anos 2000" — exemplo perfeito do contraste que o FlowNC quer criar.
- **G-Wizard Editor (descontinuado)** — vendia números agressivos ("56% longer tool life", "94% time saved"), garantia 30 dias, planos US$99/ano a US$299 vitalício. Deixou público órfão que valoriza automação e conta de ROI — alvo de captura direta (SEO/Ads: "alternativa G-Wizard Editor").
- **Gratuitos (NC Viewer, Notepad++ + plugins, VS Code)** — o concorrente real do FlowNC no Brasil não é o CIMCO, é o **grátis**. A página precisa responder "por que pagar?" de frente: grátis não tem edição em lote, não tem pré-visualização multi-arquivo, não tem relatório de conflito, não tem suporte em português.
- **Benchmark de forma (SaaS moderno):** hero com benefício + mídia do produto, prova social cedo, pricing transparente em cards, FAQ em acordeão, CTA único repetido [PADRÃO].

**Padrões × lacunas:**

| Elemento | Padrão dos concorrentes | Oportunidade FlowNC |
|---|---|---|
| Headline | Funcional/genérica ("editor completo") [PADRÃO] | Benefício local e concreto: "edite 30 programas de uma vez, em português" |
| Benefícios | Lista de recursos técnicos [PADRÃO] | Benefício quantificado (horas e R$ economizados) |
| Prova social | Rara ou fraca [PADRÃO] | Vídeo comparativo real + depoimentos Beta BR + demo interativa |
| Objeções | Ignoradas (exceto garantia Predator) [PADRÃO] | FAQ direto: grátis, máquina antiga, TI, internet, pirataria |
| Idioma | 100% inglês [DADO] | PT-BR nativo — página, produto e suporte |
| Mídia | Screenshots estáticos pequenos [PADRÃO] | Demo navegável embutida + GIFs do fluxo real |
| Oferta | Trial + preço único ou assinatura | Trial 30d sem cartão + Pix + perpétua E assinatura |

# 3. Oportunidades de Posicionamento

**Dores não abordadas por ninguém:**
- **★ Produção contínua travada pelo preparo dos programas (dor do GESTOR — a mais valiosa).** O sonho de todo dono de oficina: magazine montado com as ferramentas, programas alinhados, e a máquina **chamando um programa atrás do outro, por horas, sem interrupção** (no limite, virando o turno sozinha — a "usinagem desassistida/lights-out" [PADRÃO na literatura de manufatura]). O gargalo NÃO é a máquina: é o preparo. Montar e conferir uma sequência de dezenas de programas no bloco de notas dá tanto trabalho e tanto medo de erro que **o operador evita** — e a máquina, que custou centenas de milhares de reais, fica esperando programa em vez de cortar cavaco. Nenhum concorrente vende essa ponte [PADRÃO: páginas analisadas vendem "edição", não "máquina rodando sem parar"]. O FlowNC ataca as duas pontas: **facilidade para o operador** (montar/editar/conferir o lote inteiro sem cansaço mental, com avisos e relatório) e **eficiência para o dono** (mais horas de fuso girando por dia com a mesma equipe). Métrica de venda: **utilização da máquina (spindle time)** — cada hora a mais de máquina rodando vale R$150–250 [DADO a confirmar]; um turno desassistido viabilizado = a máquina "paga" o software em dias [HIPÓTESE com conta explícita].
- **Retrabalho em lote** — a dor mais citada e a mais ignorada pelas páginas concorrentes. É o ângulo-motor do FlowNC (e é o MEIO que habilita a produção contínua acima).
- **Torre de Babel de controladores** — perfis por máquina do FlowNC atacam hoje; tradução de dialetos é "em breve".
- **Medo de errar direto no controlador** — relatos de fóruns ("nunca edito no painel da máquina"). FlowNC: edite no PC com pré-visualização, avisos de conflito e relatório ANTES de mandar para a máquina. **Cuidado:** não prometer "simulação" nem "validação em tempo real" (roadmap).
- **TI/instalação** — "instala em minutos, funciona offline, não mexe no seu CAM".

**Tabela objeção → resposta → local na página:**

| Objeção | Contra-argumento | Onde |
|---|---|---|
| "Uso Notepad++ de graça" | "Notepad++ edita um arquivo por vez, às cegas. FlowNC altera a pasta inteira com pré-visualização, aviso de conflito e relatório do que mudou." | Bloco comparativo + FAQ |
| "Meu controlador é antigo" | "FlowNC edita o arquivo de programa (texto padrão) — se sua máquina lê G-code, serve. Perfis por máquina evitam mistura de comandos." | FAQ |
| "TI não deixa instalar / sem internet na fábrica" | "Leve, offline, sem servidor. E a demo roda no navegador, sem instalar nada." | FAQ + CTA demo |
| "Já resolvo no CAM" | "CAM gera o programa; o ajuste fino de dezenas de arquivos gerados continua manual. É aí que o FlowNC entra." | Bloco de dor |
| "Por que pagar?" | Tabela FlowNC × grátis × concorrentes (lote, PT-BR, suporte, relatório, preço) | Bloco comparativo |
| "E se eu me arrepender?" | Trial 30 dias sem cartão + reembolso em 30 dias após a compra | Oferta |

**Ângulos diferenciados (ordem de força):**
0. **(★) Máquina rodando sem parar** — "seus programas prontos, conferidos e alinhados = magazine montado e a máquina emendando um programa no outro, por horas". Fala de UTILIZAÇÃO (a métrica do dono) e de ALÍVIO (a rotina do operador) ao mesmo tempo. É o único ângulo que vende o FlowNC como peça de PRODUÇÃO, não como "editor". Explorado na Versão C do teste A/B (§8).
1. **(a) PT-BR/Brasil** — único; custo zero para comunicar; defensável.
2. **(b) Lote = ROI mensurável** — a conta na página: `30 programas × 10 min = 5h → minutos no FlowNC`. Valores de referência BR: salário programador CNC ~R$3.000–4.500/mês (~R$17–26/h) [DADO Portal Salário/Indeed]; hora-máquina R$150–250 [DADO a confirmar]; fresa/inserto R$150–600 [DADO a confirmar].
3. **(c) Órfãos do G-Wizard** — campanha de captura dedicada (Ads/SEO), não bloco central da página.
4. **(d) UX moderna vs arcaico** — comparação visual lado a lado (print NCPlot/editor antigo × FlowNC moderno (tema claro)).
5. **(e) 🟢 Preparar a sequência / ordem das ferramentas** — não é o resultado na máquina (isso já é o ★ nº 0), é o passo antes dele: fazer os programas baterem com a ordem de ferramentas já montada no magazine, sem conferir T/H arquivo por arquivo. É a finalidade que originou o produto (ver `02-CONTEXTO-FLOWNC.md` §1.1). Ainda não explorado em nenhuma versão testada.

**Oferta percebida superior:** âncora ("custa menos que uma fresa de topo"), bônus BR (biblioteca de snippets Fanuc em português pré-carregada; onboarding por vídeo em português), garantia 30 dias, Pix + cartão, trial sem cartão.

# 4. Estrutura Recomendada da Página

Página única longa (long-scroll), navegação ancorada, sticky CTA. Para cada bloco: objetivo, conteúdo, prova, CTA, justificativa e **ESPECIFICAÇÃO DE IMAGEM** (📷 = captura real do FlowNC · 🎨 = arte a criar · 🎬 = vídeo/GIF a produzir).

---

## Bloco 1 — Hero (Atenção)

- **Objetivo:** dor + solução + ação em 5 segundos.
- **Headline:** "Edite 30 programas CNC de uma vez — sem medo de errar."
- **Subheadline:** "FlowNC é o editor CNC moderno em português: altere, confira e publique lotes inteiros de programas em minutos, com pré-visualização e relatório de tudo o que mudou."
- **CTA primário:** botão laranja "Testar grátis por 30 dias" + secundário fantasma "Abrir a demo no navegador".
- **Prova no hero:** microtexto sob o botão: "Sem cartão de crédito · Windows · Funciona offline".
- **Por quê:** ~57% da atenção fica acima da dobra [DADO NN/g]; headline + mídia + CTA precisam caber nela.

**Imagens:**
- 📷 **HERO-01 (principal):** captura real da tela **Edições em Lote** do FlowNC no tema claro (padrão do app; dark mode = roadmap), janela inteira, mostrando: lista com 8–10 programas (`O0001.nc`, `PLACA-BASE.nc`...), 4–5 com chips laranja de alteração montada, um badge verde ✓ "executado", o compositor de edições à direita com a aba "Substituir" preenchida (ex.: `M08` → `M07`) e o botão laranja **Executar** aceso. Resolução 2×, PNG otimizado→WebP. Leve inclinação/perspectiva (máx. 5°) com sombra suave sobre o fundo azul-escuro da marca. *Motivo: é o recurso-promessa; o visitante precisa VER o lote.*
- 🎬 **HERO-02 (substituto ideal do estático, se o peso permitir):** GIF/vídeo mudo de 8–12s do fluxo real: seleciona 6 programas com as caixinhas → monta uma substituição → clica Executar → barra de progresso enche → relatório "6 de 6 programas alterados". Loop, ≤1,5MB (GIF) ou MP4/WebM lazy-load. *Motivo: demonstração > descrição para público cético.*
- 🎨 **HERO-03 (fundo):** gradiente azul-escuro da marca com padrão sutil de linhas de G-code desfocadas (opacidade ≤6%) — nada que dispute com o screenshot.

---

## Bloco 2 — Dor (Interesse)

- **Objetivo:** identificação imediata ("isso sou eu").
- **Conteúdo:** storytelling curto (3–4 frases) do programador que virou a noite refazendo a mesma troca em 30 programas, um por um, e ainda quebrou uma ferramenta por um código esquecido. Quatro dores em cards: **Retrabalho** (a mesma edição, 30 vezes), **Torre de Babel** (cada máquina fala um dialeto), **Medo** (um caractere errado = ferramenta quebrada, máquina parada), **Máquina esperando programa** (o magazine está montado, a máquina podia emendar um programa no outro a noite toda — mas preparar a fila no bloco de notas dá tanto trabalho que ninguém monta, e o fuso fica parado).
- **CTA secundário:** link-âncora "Veja como resolver ↓".
- **Por quê:** público problema-consciente precisa ver a dor nomeada antes de aceitar que existe categoria de solução.

**Imagens:**
- 🎨 **DOR-01:** ilustração/composição "o jeito antigo": janela de Bloco de Notas com G-code sem cor nenhuma, 15 abas abertas, cursor perdido — estilo flat, tons de cinza, um único destaque vermelho num `G0` errado. *Motivo: contraste visual que prepara o "antes → depois".*
- 🎨 **DOR-02 (ícones dos 3 cards):** ícones lineares 2px no estilo do DS: relógio (retrabalho), três balões de fala com códigos diferentes (Babel), ferramenta quebrada com faísca (medo). Cor: cinza com detalhe laranja.
- 📷 **DOR-03 (opcional, rodapé do bloco):** print real (anonimizado) de post de fórum BR relatando horas de edição manual — como "prova da dor". Se usado, borrar nomes/avatares.

---

## Bloco 3 — Solução (Interesse → Desejo)

- **Objetivo:** apresentar o FlowNC como a virada, recurso por recurso, sempre amarrado a benefício.
- **Conteúdo:** título "Edite como um desenvolvedor. Publique como um profissional." 4 pilares:
  1. **Edição em lote com pré-visualização** — "monte a alteração uma vez, aplique na pasta inteira e veja o que vai mudar antes de gravar".
  2. **Avisos e relatório** — "conflitos e códigos não encontrados viram avisos ANTES de executar; depois, relatório do que foi aplicado em cada programa".
  3. **Editor 2D integrado** — "código colorido por família (G, M, coordenadas), clique interativo, desfazer, reverter — dentro do mesmo app".
  4. **Biblioteca de snippets + perfis de máquina** — "seus cabeçalhos, ciclos e sub-rotinas a um clique, organizados por máquina".
- **Selo "em breve":** faixa discreta ao fim do bloco: "No roadmap: validação de códigos perigosos em tempo real e tradução entre dialetos." (honestidade explícita).
- **CTA:** "Testar grátis agora".

**Imagens (uma por pilar, alternando lado texto/imagem):**
- 🎬 **SOL-01 (pilar 1):** GIF 6–8s da pré-visualização real: usuário digita a troca no compositor e os chips aparecem na lista de programas; hover num chip mostra o detalhe. ≤1MB.
- 📷 **SOL-02 (pilar 2):** captura real do **modal de relatório** pós-execução ("30 de 30 programas") ao lado de uma linha com **aviso ⚠ âmbar** de código não encontrado. Pode ser composição de 2 prints sobrepostos com sombra.
- 📷 **SOL-03 (pilar 3):** captura real do **Editor 2D** com um programa Fanuc típico aberto: cores visíveis (G azul, M laranja, coordenadas verdes, comentário cinza itálico), paleta de snippets aberta à direita, barra-guia embaixo. Zoom que deixe o código LEGÍVEL (fonte mono ≥13px no render final). *Esta é a imagem "bonita" da página — capricho máximo.*
- 📷 **SOL-04 (pilar 4):** captura do **seletor de máquina** aberto na topbar (dropdown "Torno Nardini / Centro Romi D800 / + Adicionar máquina") composta com a paleta de snippets (famílias G/M/Ciclos fixos/Cabeçalho/Sub-rotinas). Crop focado, não tela inteira.

---

## Bloco 4 — ROI / A Conta (Desejo — fala com o DONO)

- **Objetivo:** transformar desejo em justificativa financeira.
- **Conteúdo:** "Faça a conta:" — comparativo Manual × FlowNC (30 programas: ~5h × R$20/h ≈ R$100 por lote, toda semana × FlowNC: minutos). Segunda âncora: "uma hora de máquina parada custa mais que meses de FlowNC; uma fresa quebrada, idem." Terceira âncora (utilização): "sua máquina só dá lucro com o fuso girando — programas prontos e conferidos em minutos significam a fila do dia montada cedo e a máquina emendando um programa no outro, inclusive à noite." Valores marcados como estimativa ("valores médios de mercado — faça a conta com os seus").
- **CTA:** "Quero economizar esse tempo".
- **Por quê:** o dono precisa de um número para aprovar a compra; dar o número pronto remove atrito.

**Imagens:**
- 🎨 **ROI-01:** infográfico de barras horizontais "Tempo para alterar 30 programas": barra cinza longa "Na mão: ~5 horas" × barra laranja curta "FlowNC: minutos". Tipografia grande, estilo flat do DS. SVG (leve e nítido).
- 🎨 **ROI-02:** card "O que custa mais?" com três valores lado a lado: fresa quebrada (R$XXX) · 1h de máquina parada (R$XXX) · FlowNC (R$XX/mês) — o terceiro em destaque laranja. Ícones lineares. *Valores finais dependem do pricing (Anexo D).*

---

## Bloco 5 — Comparativo (quebra de objeção racional)

- **Objetivo:** responder "por que não continuar no grátis?" e "por que não os gringos?".
- **Conteúdo:** tabela FlowNC × Notepad++/grátis × editores tradicionais (CIMCO/Predator/NCPlot, sem citar nomes na tabela — "editores tradicionais em inglês"): edição em lote ✓/✗, pré-visualização multi-arquivo, avisos de conflito, PT-BR, suporte local, interface moderna, preço em R$ com Pix, funciona offline.
- **Por quê:** o comprador cético compara de qualquer jeito; melhor que compare dentro da NOSSA página, no NOSSO enquadramento.

**Imagens:**
- 🎨 **COMP-01:** a própria tabela como componente HTML estilizado (não imagem) — coluna FlowNC destacada com borda laranja e fundo levemente azulado; checks verdes ✓ e traços cinza —. Responsiva (vira cards no mobile).
- 🎨 **COMP-02 (opcional, acima da tabela):** composição lado a lado "2005 × 2026": crop de editor CNC antigo (visual datado, recriado como ilustração para evitar problema de marca) × crop real 📷 do Editor 2D do FlowNC. Rótulos discretos "como era" / "como é".

---

## Bloco 6 — Prova Social e Credibilidade

- **Objetivo:** confiança. REGRA: só prova verdadeira.
- **Conteúdo (fase de lançamento):** 2–4 depoimentos do programa Beta (nome, cidade, foto real, máquina que opera), o vídeo speed-run, selo "Desenvolvido no Brasil 🇧🇷 · Suporte em português". Quando existirem: logos de oficinas clientes e contagem real de usuários.
- **Por quê:** posição após o comparativo consolida a decisão antes do preço.

**Imagens:**
- 🎬 **PROVA-01:** vídeo speed-run 45–60s, tela dividida: esquerda "na mão" (Bloco de Notas, timer correndo), direita FlowNC (mesma tarefa, timer parando cedo). Timer grande no canto de cada lado. Thumbnail: os dois timers contrastados. Hospedar no YouTube (embed lazy) — vira asset de Ads também.
- 📷 **PROVA-02:** fotos reais dos beta testers (rosto ou de costas na máquina — chão de fábrica real, não banco de imagem). Se indisponível, avatar com iniciais no estilo do DS — NUNCA foto de stock genérica de "operário sorrindo" [PADRÃO anti-stock em CRO].
- 🎨 **PROVA-03:** selo/badge "Feito no Brasil · Suporte em PT-BR" no estilo do DS (azul, contorno fino).

---

## Bloco 7 — Oferta e Garantia (Ação)

- **Objetivo:** converter. Zero fricção, zero ambiguidade.
- **Conteúdo:** cards de plano (nomes e preços conforme decisão do Mestre — Anexo D): **Trial 30 dias grátis (sem cartão)** · **Assinatura (mensal/anual)** · **Licença Perpétua**. Métodos: Pix e cartão. Garantia única em toda a página: **reembolso em até 30 dias**. Microcopy anti-risco sob o botão: "Cancele quando quiser · Nota fiscal · Seus arquivos ficam com você".
- **Por quê:** preço transparente é diferencial no nicho (CIMCO esconde preço) [DADO].

**Imagens:**
- 🎨 **OFERTA-01:** 3 cards de preço em componente HTML — o plano recomendado com borda laranja e etiqueta "Mais escolhido". Ícones de Pix e bandeiras de cartão (assets oficiais, monocromáticos para não poluir).
- 🎨 **OFERTA-02:** selo circular de garantia "30 dias · devolução simples" — azul com detalhe laranja, estilo linha do DS (não usar selo dourado clichê de infoproduto).

---

## Bloco 8 — FAQ (última objeção)

- **Objetivo:** reter quem chegou até aqui com uma dúvida específica.
- **Conteúdo (acordeão):** Funciona com minha máquina? · Preciso de internet? · TI precisa liberar algo? · O que acontece quando o trial acaba? · Tem nota fiscal? · Roda em que Windows? · E arquivos grandes/pastas com centenas de programas? · Vocês veem meus programas? (privacidade: "tudo local, nada sobe pra nuvem").
- **Imagens:** nenhuma — acordeão limpo. Ícone chevron do DS.

---

## Bloco 9 — Fechamento (CTA terminal)

- **Objetivo:** última conversão + fechar a narrativa.
- **Conteúdo:** "Volte pra engenharia. Deixe o retrabalho com o FlowNC." + botão laranja grande "Testar grátis por 30 dias" + link "ou abra a demo no navegador". Rodapé: contato, CNPJ, termos, privacidade.
- **Imagens:**
- 📷 **FIM-01:** faixa larga com a captura do FlowNC (reuso do HERO-01 com crop diferente, esmaecida sob overlay azul 70%) — fecho visual que devolve o produto à memória.
- 🎨 **FIM-02:** logo wordmark FlowNC azul (ativo oficial `assets/brand/logo_flownc.png`) em versão branca para o rodapé escuro.

---

**Demo navegável:** embutir como seção própria entre os blocos 3 e 4 OU como modal acionado pelos CTAs secundários "Abrir a demo". Moldura de janela do Windows desenhada em CSS em volta do iframe, título "Você está na demo — clique à vontade". É o elemento mais diferenciado da página; garantir que funcione bem no mobile (se não funcionar, esconder no mobile e mostrar o vídeo HERO-02 no lugar).

# 5. Design (Princípios 2024–2026)

- **Hierarquia:** corpo ≥16px, títulos grandes e curtos, parágrafos de 3–4 linhas, uma ideia por bloco [PADRÃO].
- **Cores:** fundo claro nas seções de leitura, seções âncora (hero, fechamento) em azul-escuro da marca; laranja EXCLUSIVO para ação (nunca decorativo) — coerente com a identidade FlowNC (azul = marca, laranja = ação).
- **Mídia:** screenshots REAIS (tema claro do app) > mockups genéricos [PADRÃO CRO: autenticidade converte]; GIFs ≤1,5MB com lazy-load; vídeo único (speed-run) via embed.
- **Dispositivo:** B2B industrial ≈70–80% desktop [DADO benchmarks], mas o primeiro contato via anúncio/grupo de WhatsApp é mobile — a página DEVE ler bem no celular (uma coluna, tabela→cards, CTAs de dedo).
- **Performance:** WebP/AVIF, SVG para infográficos, lazy-load abaixo da dobra, sem framework pesado — meta LCP <2,5s (é Cloudflare Pages estático: alcançável).
- **Anti-clichê:** sem countdown falso, sem selo dourado de infoproduto, sem stock photo de operário — o público fareja marketing enlatado [HIPÓTESE forte].

# 6. Copywriting (Exemplos para FlowNC)

**Tom:** empático com o chão de fábrica, pragmático, confrontador com o status quo arcaico, sem hype.

**Headlines (testáveis):**
1. "Edite 30 programas CNC de uma vez — sem medo de errar."
2. "Chega de refazer o mesmo código máquina por máquina."
3. "O editor CNC moderno, em português, que sua oficina esperava."
4. "A mesma alteração em 30 programas: 5 horas na mão, minutos no FlowNC."
5. "Pare de programar no Bloco de Notas. Sério."

**Headlines do ângulo "máquina rodando sem parar" (Versão C):**
6. "Sua máquina foi feita pra rodar a noite inteira. Seus programas estão prontos pra isso?"
7. "Magazine montado, fila de programas conferida — e a máquina emendando um programa no outro."
8. "O gargalo não é a sua máquina. É o bloco de notas."
9. "Mais horas de fuso girando, com a mesma equipe."
10. "A fila do dia montada em minutos — não em uma tarde inteira."

**Subheadline (Versão C):** "Com o FlowNC, o operador monta, edita e confere a fila inteira de programas em minutos — com avisos de conflito e relatório do que mudou. A máquina para de esperar programa e você ganha horas de produção por dia, sem contratar ninguém."

**Copy de apoio (parágrafo do ângulo, usar no bloco de dor ou ROI):** "Toda oficina conhece essa cena: a máquina tem magazine pra virar o turno sozinha, mas a fila de programas nunca está pronta. Preparar e conferir tudo no bloco de notas dá tanto trabalho — e tanto medo de deixar passar erro — que o operador empurra pra depois. Resultado: um equipamento de centenas de milhares de reais parado, esperando texto. O FlowNC transforma esse preparo de horas em minutos, com conferência e relatório. O operador ganha alívio. Você ganha fuso girando."

**Subheadlines:** "Altere, confira e publique lotes inteiros de programas com pré-visualização, avisos de conflito e relatório — tudo em português, tudo no seu PC."

**Lead narrativo:** "Toda oficina tem aquele dia: o cliente mudou o inserto, e agora são 30 programas pra corrigir. Um por um. Torcendo pra não deixar passar nada — porque o que passa, quebra ferramenta e para máquina. O FlowNC existe pra acabar com esse dia."

**Benefício → prova (padrão de escrita):** cada afirmação de benefício vem seguida de: número (quando real), captura de tela, ou "veja na demo". Nunca benefício solto.

**CTAs exatos:** primário "Testar grátis por 30 dias" · secundário "Abrir a demo no navegador" · pós-ROI "Quero economizar esse tempo" · terminal "Começar agora — grátis".

**Escassez/urgência:** software não tem estoque — escassez artificial destrói credibilidade aqui. Alternativa honesta: condição de lançamento real e datada ("preço de lançamento até DD/MM — depois sobe para R$X") ou vagas reais do programa Beta.

# 7. Arquitetura da Informação e Anti-Abandono

**Jornada:** Atenção (hero) → Identificação (dor) → Interesse (solução) → Desejo (ROI + comparativo) → Confiança (prova) → Ação (oferta) → Resgate (FAQ + terminal).

**Dados de abandono:** ~57% do tempo de leitura acontece acima da dobra; ~74% nas duas primeiras "telas" [DADO NN/g]. Contramedidas:
- Hero completo (dor+solução+CTA+mídia) na primeira tela.
- Sticky CTA no menu a partir do primeiro scroll.
- CTA intermediário a cada ~2 blocos, sempre A MESMA ação.
- Cada seção abre com um resumo de uma linha em negrito (leitor que escaneia entende a página só pelos resumos).
- Âncoras de menu: Recursos · Demo · Preço · FAQ.
- A demo navegável segura o visitante indeciso que iria embora "pesquisar mais" — é a retenção mais forte da página.

# 8. Plano de Testes A/B

**Versão A — "A conta do prejuízo" (persona: dono/gestor)**
- Headline: "Uma fresa quebrada custa mais que um ano de FlowNC."
- Ordem: Hero(custo) → Dor(prejuízo/máquina parada) → ROI (sobe para 2º) → Solução → Comparativo → Prova → Oferta.
- Ênfase visual: ROI-01/ROI-02 no topo; relatório de execução (SOL-02) como imagem principal.
- Hipótese: apelo financeiro-racional converte melhor quem PAGA. Tráfego: Ads com termos de custo/parada de produção.

**Versão B — "Programe como gente grande" (persona: programador 25–40)**
- Headline: "O editor CNC com cara de 2026 — em português."
- Ordem: Hero(produto/demo) → Solução (sobe para 2º, com SOL-03 gigante) → Dor → Comparativo visual (2005×2026) → ROI → Prova → Oferta.
- Ênfase visual: Editor 2D colorido, GIFs de fluxo, demo embutida no topo.
- Hipótese: apelo de modernidade/orgulho profissional gera trial de quem USA (e o usuário puxa a compra por dentro). Tráfego: grupos/fóruns/YouTube de usinagem.

**Versão C — "Máquina rodando sem parar" (persona: dono/gestor com foco em PRODUÇÃO — complementa, não substitui, as dores das outras versões)**
- Headline: "Sua máquina foi feita pra rodar a noite inteira. Seus programas estão prontos pra isso?"
- Narrativa: parte do sonho do gestor (produção contínua, turno desassistido) e mostra o gargalo invisível — o preparo dos programas no bloco de notas, que o operador evita por dar trabalho e medo. O FlowNC é apresentado como a peça que faltava na PRODUÇÃO (não como "um editor"): fila de programas montada, editada e conferida em minutos, com avisos e relatório → magazine montado → máquina emendando um programa no outro.
- Ordem: Hero(utilização) → Dor(a cena da máquina esperando programa + as demais dores mapeadas: retrabalho, Babel, medo — como agravantes) → ROI com a 3ª âncora (horas de fuso ganhas/dia; "um turno desassistido paga o software em dias") → Solução (pilares reordenados: lote+conferência primeiro, como habilitadores da fila) → Comparativo → Prova → Oferta.
- Ênfase visual: ROI-03 (linha do turno "antes × depois"), HERO-01/SOL-02 (lote + relatório = fila conferida), vídeo speed-run.
- Diferença-chave vs Versão A: A vende **evitar prejuízo** (medo); C vende **ganhar produção** (ambição). Mesmo bolso, emoção oposta.
- Hipótese: enquadramento de ganho de utilização converte melhor gestores em crescimento (fila de pedidos cheia) do que o enquadramento de perda; e gera menos resistência do operador (que aparece como beneficiado — "menos cansaço mental", não como culpado pelo erro). Tráfego: Ads/conteúdo com termos de produtividade industrial, utilização de máquina, produção desassistida; grupos de donos de ferramentaria.

As três versões mantêm: mesma oferta, mesma garantia, mesmo CTA, mesmas provas. Medir: taxa de trial/download iniciado (primária), abertura da demo e profundidade de scroll (secundárias). Operacional: lançar A×B primeiro OU A×C conforme o canal disponível — com pouco tráfego, testar 2 por vez, nunca 3 [PADRÃO estatístico: 3 braços exigem ~50% mais tráfego para significância].

# 9. Inventário de Imagens

Lista única de produção (referenciada nos blocos da §4):

| ID | Tipo | Descrição curta | Fonte |
|---|---|---|---|
| HERO-01 | 📷 | Tela Edições em Lote completa, chips + Executar | Captura do app (dados demo caprichados) |
| HERO-02 | 🎬 | GIF fluxo: selecionar → montar → executar → relatório | Gravação do app |
| HERO-03 | 🎨 | Fundo azul com G-code sutil | Criar (SVG/CSS) |
| DOR-01 | 🎨 | "Jeito antigo": bloco de notas caótico | Criar (ilustração flat) |
| DOR-02 | 🎨 | 3 ícones lineares (retrabalho/Babel/medo) | Criar (estilo DS) |
| DOR-03 | 📷 | Print de fórum BR (anonimizado) — opcional | Coletar |
| SOL-01 | 🎬 | GIF pré-visualização de chips | Gravação do app |
| SOL-02 | 📷 | Modal relatório + linha com aviso ⚠ | Captura do app |
| SOL-03 | 📷 | Editor 2D com cores + paleta de snippets | Captura do app (imagem-vitrine) |
| SOL-04 | 📷 | Seletor de máquina + famílias de snippets | Captura do app (crop) |
| ROI-01 | 🎨 | Infográfico barras 5h × minutos | Criar (SVG) |
| ROI-02 | 🎨 | Card "o que custa mais?" | Criar (HTML/SVG) |
| ROI-03 | 🎨 | Linha do turno "antes × depois": barra de 24h da máquina — antes: blocos curtos de usinagem separados por longos vazios "esperando programa"; depois: blocos emendados até de madrugada, com rótulo "fila conferida no FlowNC" (Versão C) | Criar (SVG) |
| COMP-01 | 🎨 | Tabela comparativa | Componente HTML |
| COMP-02 | 🎨+📷 | "2005 × 2026" lado a lado | Ilustração + captura |
| PROVA-01 | 🎬 | Vídeo speed-run 45–60s | Produzir |
| PROVA-02 | 📷 | Fotos beta testers | Coletar no Beta |
| PROVA-03 | 🎨 | Selo "Feito no Brasil" | Criar (estilo DS) |
| OFERTA-01 | 🎨 | Cards de preço + Pix/cartão | Componente HTML |
| OFERTA-02 | 🎨 | Selo garantia 30 dias | Criar (estilo DS) |
| FIM-01 | 📷 | Faixa de fechamento (reuso HERO-01) | Reaproveitar |
| FIM-02 | 🎨 | Logo branca para rodapé | Derivar do ativo oficial |

**Padrões técnicos das capturas:** app no tema claro (padrão atual; dark mode = roadmap), janela 1600×900 ou superior, escala 2×, dados de demonstração realistas (nomes de programa plausíveis: `TAMPA-MOLDE-01.nc`, `O4521.nc` — nunca `arquivo1.txt`), sem dados pessoais, exportar PNG → converter WebP (qualidade 82), versão @1x e @2x.

# Anexo A: Evidências dos Concorrentes

*(Transcrições literais coletadas na pesquisa — manter como evidência, não copiar na copy.)*

- **Predator:** "Predator CNC Editor is the industry's most widely used CNC code editor, trusted by manufacturers of all sizes…"; versões Standard/Professional/Light-FREE; "$575 one-time or $250/year"; garantia 30 dias; reviews 5 estrelas.
- **CIMCO Edit:** "The editor-of-choice for professional CNC programmers…"; bullets "Much faster editing", "File compare", "Backplot"; trial 30 dias; sem preço público na página principal.
- **NCPlot:** "NCPlot v2 is an editor and backplotter for 4 axis mill and 2 axis lathe G-Code programs…"; US$299; trial 15 dias.
- **G-Wizard (Wayback):** "30 DAY MONEY BACK GUARANTEE"; "56% Longer Tool Life, 94% Time Saved"; US$99/ano · US$299 vitalício. Descontinuado como editor → público órfão.
- **Fóruns:** recorrência de "use ncviewer.com" e "Notepad++ com plugin" como resposta padrão a "como editar G-code no PC" [PADRÃO].

# Anexo B: Glossário de Termos do Público

- **CNC:** máquina-ferramenta comandada por programa (código G).
- **G-code / código G:** linguagem dos programas CNC (G0, G1, G43…).
- **Rodar programa:** executar o programa na máquina.
- **Zerar a peça:** definir o ponto zero de trabalho.
- **Estourar/quebrar ferramenta:** quebrar fresa/inserto por erro de programa ou parâmetro.
- **Máquina parada:** tempo sem produzir = prejuízo direto (a métrica que o dono sente).
- **Fresa / inserto:** ferramentas de corte consumíveis.
- **Fanuc / Siemens / Haas / Mazak / Heidenhain:** fabricantes de controladores; cada um com dialeto próprio.
- **Macro B:** programação avançada Fanuc (variáveis, loops).
- **Ciclo fixo:** instrução pronta do controlador (furação, rosca).
- **Backplot:** visualização 2D do caminho da ferramenta.
- **DNC:** transferência de programas PC↔máquina.
- **Snippet:** trecho de código reutilizável (cabeçalho de segurança, sub-rotina).
- **Pós-processador:** módulo do CAM que gera o G-code no dialeto da máquina.
- **Magazine:** o "carrossel" de ferramentas da máquina — montado com as ferramentas certas, permite trocar de programa sem intervenção.
- **Produção desassistida / lights-out:** máquina rodando sozinha (madrugada, hora do almoço) chamando um programa atrás do outro — só viável com fila de programas pronta e conferida.
- **Utilização / fuso girando (spindle time):** % do tempo em que a máquina está de fato cortando — A métrica de lucro do dono; máquina esperando programa = utilização desperdiçada.
- **Pix:** pagamento instantâneo BR (diferencial de checkout local).

# Anexo C: Fontes

*(URLs e datas de acesso conforme coletados na pesquisa Deep Research — manter a lista original anexa; abaixo, as categorias.)*

- Mercado: CNC Software Market Report 2024; dados setor máquinas-ferramenta BR 2024.
- Perfil profissional: Portal Salário/CAGED (programador CNC).
- Concorrentes: predator-software.com; cimco.com; ncplot.com; cnccookbook.com (Wayback); Reddit r/CNC, r/Machinists; eMastercam.
- CRO/UX: Nielsen Norman Group (scroll/atenção); Unbounce benchmarks B2B; CXL; Baymard.
- Custos BR: Indeed/Portal Salário (salários); pesquisas de hora-máquina (Usinagem Brasil) — **confirmar valores antes de publicar**.

# Anexo D: Decisões e pendências

## Decisões tomadas (2026-07-02) — impactam a página

- **✅ FASE BETA COM DOWNLOAD NA PÁGINA:** antes do lançamento pago, a página de vendas terá o botão **"Baixar o FlowNC Beta (grátis)"** entregando o .exe real (ZIP, 2 cliques para abrir). Plano completo em `PLANO-BETA-TESTADORES.md`. Consequências na página:
  - O CTA primário da fase beta é "Baixar o Beta grátis" (substitui temporariamente "Testar grátis por 30 dias" do Bloco 1/7/9). Na virada para o lançamento pago, volta o CTA de trial.
  - **Período de teste do beta: ~60 dias** (data de expiração fixa embutida no build; margem definida pelo Mestre). A página informa: "avaliação gratuita até DD/MM".
  - A página de download precisa da **instrução ilustrada do SmartScreen** ("Mais informações → Executar assim mesmo"), pois o exe do beta não é assinado.
  - Hospedagem do ZIP no próprio site (Cloudflare Pages/R2); nome `FlowNC-Beta-<versão>.zip`.
  - O bloco de oferta (Bloco 7) na fase beta vira "de graça durante o beta — em troca, queremos seu feedback"; os cards de preço entram só no lançamento.
- **✅ Experiência de abertura do exe:** splash "Abrindo o FlowNC…" + trava de clique duplicado já implementados no app (valem do próximo build) — elimina a pior primeira impressão possível do download (exe que "não abre").
- **✅ Demo navegável (mockup HTML):** confirmada como diferencial; formato recomendado = vídeo/GIF na landing + botão para página dedicada `/demo` (cópia `demo.html` do contrato, com faixa "Você está na demo — nada é gravado", becos sem saída fechados com toast e assets empacotados). Na fase beta, demo e download do beta convivem: demo = experimentar sem baixar; beta = usar de verdade.

## Decisões da rodada 2 (2026-07-02) — infraestrutura da página

- **✅ Domínio:** lançar no domínio gratuito do Cloudflare Pages (`*.pages.dev`); o domínio próprio está disponível e será comprado em breve — quando comprado, aponta-se sem retrabalho.
- **✅ Captura de e-mail ANTES do download:** SIM. Implementação 100% gratuita e já preparada para o painel administrativo: formulário na página → Cloudflare Pages Function grava o lead (nome opcional + e-mail + versão da página A/B/C + data) num banco D1/KV gratuito → libera o download. ⏳ Mestre cria hoje o Gmail que recebe notificação/exportação da lista.
- **✅ E-mail de contato/feedback:** Gmail (⏳ Mestre cria e informa o endereço — entra na página, no rodapé e no "Sobre" do app).
- **✅ Expiração do beta:** 60 dias a partir do build, conforme melhores práticas já definidas no `PLANO-BETA-TESTADORES.md` (data fixa embutida, aviso 7 dias antes, tela de expirado com link).
- **✅ Rodapé/CNPJ (atualizado 2026-07-03):** CNPJ **fora do escopo por enquanto** (decisão do Mestre) — rodapé sai com e-mail de contato e cidade; CNPJ entra quando houver o definitivo. Termos de uso e privacidade em versão simples redigidos junto com a página.
- **✅ Medição:** Cloudflare Web Analytics (gratuito, sem cookies, sem banner LGPD) + contadores próprios de download/lead no D1 (alimentam o painel).
- **✅ Mecânica do A/B:** decisão adiada; recomendação registrada = 2 versões por vez em URLs distintas por canal. Qual dupla estreia (A×B ou A×C) decide-se na hora de publicar.
- **★ NOVO REQUISITO — Painel administrativo (fase pós-página):** painel para o Mestre acompanhar downloads, leads/contatos capturados e visitas por versão (A/B/C). Base: o Mestre tem um painel próprio já feito que fornecerá como ponto de partida. A página já nasce GRAVANDO os dados certos (lead com versão de origem, evento de download com versão e data) para o painel só ler depois. Escopo do painel = documento próprio quando for construído; aqui fica o registro de que é etapa obrigatória após a página.

## Pendências do Mestre

1. **Preços e nomes dos planos** (assinatura mensal/anual e perpétua, em R$) — os cards OFERTA-01 e o ROI-02 dependem disso. (Só necessários no lançamento pago, pós-beta.)
2. **Prazo de garantia do lançamento** — documento padronizou **30 dias** de reembolso (o beta de 60 dias não altera isso: beta é grátis, garantia é da compra). Confirmar.
3. **Programa Beta — contrapartida:** aprovar a troca "acesso beta por depoimento/foto" (necessário para PROVA-01/02 antes do lançamento).
4. **Condição de lançamento** (preço promocional datado — única "urgência" permitida).
5. ~~**Entregar quando tiver:** endereço Gmail~~ → ✅ `contato.flownc@gmail.com` (03/07/2026). ~~CNPJ~~ (fora do escopo por ora), ~~painel base~~ (✅ fornecido 2026-07-03 — lógica extraída e refinada em `PLANO-PAINEL-ADMIN.md`), ~~data do beta~~ (✅ expiração 01/09/2026).
