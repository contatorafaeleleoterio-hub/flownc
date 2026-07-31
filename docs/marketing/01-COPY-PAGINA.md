# COPY-PAGINA.md — Contrato de Copy da Página de Vendas FlowNC

> **Versão 2.0 · 2026-07-04 — ESTE DOCUMENTO É A FONTE ÚNICA DA VERDADE DOS TEXTOS DO SITE.**
> Fluxo obrigatório: agente propõe alteração AQUI → Mestre revisa e aprova → só então o texto vai para `site/index.html` / `site/mobile.html`. **Proibido editar texto direto no HTML sem passar por este documento.**
> ## ⚠ Estado real (ressincronizado em 2026-07-26 — conferido direto no HTML)
>
> **A página no ar em `docs/site/index.html` é a `PARTE E — LP v4`.** Provas: carrega `assets/lp-v4/css/lp-v4.css` e `assets/lp-v4/js/lp-v4.js`, e o H1 é o slogan `#17` ("Edição de múltiplos programas, sem medo de errar."). A promoção aconteceu entre 20 e 26/07 e **não havia sido registrada aqui**.
>
> | Parte | Estado real | Vale como contrato? |
> |---|---|---|
> | **PARTE E — LP v4** | ✅ **NO AR** | **Sim — é a única fonte da verdade do texto publicado.** |
> | PARTE D — storytelling | 📦 arquivada (esteve no ar 15/07 → ~20/07) | Não. Histórico. |
> | PARTE 1 — site v2 | 📦 arquivada em `docs/site/_paginas-arquivadas/` | Não. Histórico. |
>
> **Como ler as marcas "(NO AR)" nas Partes 1 e D:** são **falsas** — significam "estava no ar quando aquela página era a publicada". Não foram reescritas de propósito: aquelas páginas de fato traziam "Grátis até 01/09/2026", e apagar isso falsificaria o histórico. **Ao propor qualquer texto, use só a PARTE E.**
>
> Correções de texto pontuais posteriores à promoção estão no changelog (ver 2026-07-26).
> Estratégia-mãe: `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` (§3 ângulos, §6 copywriting, Anexo B glossário).

## Como usar (para agentes de refino)

1. Ler as **Regras de copy** abaixo antes de propor qualquer mudança.
2. Propor mudança editando a linha do texto e marcando `🔶 PROPOSTA` ao lado, mantendo o texto atual visível — o Mestre compara e aprova.
3. Após aprovação do Mestre, aplicar no HTML (desktop E mobile quando o texto existir nos dois), remover a marca e registrar no changelog.
4. Toda copy nova segue os mesmos campos: elemento, texto, contexto/imagem da seção.

## Regras de copy (invioláveis)

- **Honestidade absoluta:** só prometer o que o FlowNC v4 FAZ hoje. Roadmap (linter em tempo real, tradução de dialetos) só na faixa "No roadmap". **Proibido depoimento, número de usuários ou prova social inventada.**
- **Público:** programador/operador CNC BR (usa) + dono/gestor (paga). Estágio problema-consciente: nomear a dor antes de apresentar a categoria "editor CNC".
- **Ângulo central (decisão fechada):** ★ "máquina rodando sem parar" (Versão C híbrida) — vender UTILIZAÇÃO para o dono e ALÍVIO para o operador.
- **Vocabulário:** o do chão de fábrica (rodar programa, quebrar ferramenta, máquina parada, fuso girando, magazine). Zero hype ("revolucionário"), zero inglês desnecessário ("workflow", "features"). Glossário: Anexo B da pesquisa.
- **Padrão benefício→prova:** toda afirmação vem com número real, captura ou fato concreto ("Na prática:"). Nunca benefício solto.
- **CTA único:** **"Experimentar grátis"** (padrão SaaS B2B — Slack, HubSpot, Autodesk). Variação aprovada: "Quero testar o FlowNC Beta" (texto longo). Nada de CTAs concorrentes.
- **Escassez:** implícita via "beta" (não dura pra sempre) + fine-print discreto ("Grátis no beta · Windows · Sem instalação · Funciona offline"). Countdown falso/escassez artificial = proibido.
- **Data: proibida em QUALQUER superfície (26/07/2026 — endurece a regra anterior).** Nenhuma data de expiração pode aparecer em título, botão, corpo, FAQ, rodapé, Termos de Uso ou e-mail. Antes a data era tolerada nos Termos/FAQ; agora não é, por dois motivos: (a) data em texto vira **promessa** — se a versão nova atrasar, quebra confiança à toa; (b) desde a `4.0.5-beta` o app **não expira mais com parede** (`beta_guard.BLOQUEIA_AO_EXPIRAR = False`), então dizer que ele "para de abrir" é falso. Vocabulário correto: **"versão de testes"**, **"durante o beta"**, **"lançamento da versão oficial em breve"**.
- **Microcopy sob CTA (v3):** "Teste gratuito durante o beta · Sem cartão · Sem compromisso" (substitui a microcopy v2 "Grátis até 01/09/2026 · Windows · Offline · Sem cartão").
- **Vocabulário padronizado (2026-07-04):** usar **"fábrica"** no lugar de "oficina" em copy nova (padrão definido pelo Mestre).
- **Categoria = "Editor CNC" (fixo — decisão vinculante 12/07/2026, `08-DECISOES.md` `#16`):** a categoria do produto é sempre **"Editor CNC"**; **"edição em lote"** entra como **diferencial**, nunca como categoria. **Proibido** usar "editor em lote" / "editor de G-code em lote" / "Editor CNC em lote" como rótulo de categoria em headline, tagline, meta, pitch ou qualquer copy. Fonte: `docs/pesquisas/2026-07-12-PESQUISA-CATEGORIA-MERCADO.md`.

---

# PARTE 1 — DESKTOP (`site/index.html`)

## §0. Metadados e navegação

| Elemento | Texto em uso |
|---|---|
| `<title>` | FlowNC — O editor CNC moderno para o chão de fábrica |
| `<title>` | FlowNC — Editor CNC | Edição em Lote de G-Code | 🔶 PROPOSTA |
| Meta description | Com o FlowNC, o operador monta, edita e confere a fila inteira de programas CNC em minutos — com avisos de conflito e relatório do que mudou. |
| Meta description | FlowNC é o Editor CNC para Windows especializado em edição em lote de G-code. Monte a troca uma vez, verifique alterações e salve com segurança. | 🔶 PROPOSTA |
| Badge da marca (navbar) | Beta v4.0 |
| Links do menu | O Problema · Solução · Economia · FAQ |
| Botão do menu (sticky) | Baixar grátis |
| **Slogan oficial da marca** (frase-assinatura: vídeo, site, redes, qualquer peça) | **Edição de múltiplos programas, sem medo de errar.** | ✅ APROVADO pelo Mestre (2026-07-19) — decisão vinculante `08-DECISOES.md` `#17`; primeira aplicação: cartela de abertura do VIDEO-01 |
| ~~Tagline da marca (uso geral: redes sociais, bio, footer)~~ | ~~Edite múltiplos programas em poucos cliques.~~ | ⛔ SUPERADA em 2026-07-19 pelo slogan oficial acima (`#17`) |

## §1. Hero (Bloco 1 — Atenção)

**Contexto:** fundo azul-escuro com G-code sutil (programa `O1001 USINAGEM BLOCO MOTOR`); imagem = 📷 `hero-lote-completo@2x.png` (tela Edições em Lote com chips laranja e botão Executar).

| Elemento | Texto em uso |
|---|---|
| Kicker (linha acima do H1) | Editor CNC moderno · 100% em português |
| Kicker (linha acima do H1) | Editor CNC com Edição em Lote · 100% em português | 🔶 PROPOSTA |
| H1 (✅ NO AR — site v2, desde a troca de 06/07/2026) | Edite 30 programas CNC de uma vez — **sem medo de errar.** |
| H1 (fora do ar — era o v1; hoje candidata a teste A/B) | Sua máquina foi feita pra rodar a noite inteira. **Seus programas estão prontos pra isso?** |
| Subheadline (✅ NO AR — corrigido 2026-07-14, "em tempo real" removido por conflitar com o roadmap) | A mesma troca, em quantos arquivos você quiser, com visualização de cada alteração antes de gravar. |
| CTA primário (✅ NO AR) | Baixar o FlowNC Beta (grátis) |
| CTA primário (**v3 — aprovado**) | **Experimentar grátis** |
| Microtexto sob o CTA (✅ NO AR) | Experimente a primeira versão de teste gratuita até 01/09/2026 · Sistema para Desktop Windows · Offline · Sem cartão |
| Microtexto (**v3 — aprovado**) | **Teste gratuito durante o beta · Sem cartão · Sem compromisso** |
| Microtexto (fora do ar — era o v1) | Grátis até 01/09/2026 · Windows · Funciona offline · Sem cartão |
| Alt da imagem | Tela Edições em Lote do FlowNC com programas e chips de alteração *(corrigido 2026-07-05: removido "em dark mode" — o app é tema claro; dark mode é roadmap)* |

## §2. Dor (Bloco 2 — `#problema`)

**Contexto:** seção clara; storytelling + 4 cards com ícones SVG lineares (relógio, setas de repetição, balões de fala, raio).

| Elemento | Texto em uso |
|---|---|
| Kicker | O gargalo não é a sua máquina — é o preparo dos programas. |
| H2 | A rotina que trava o chão de fábrica |
| Storytelling | Toda oficina conhece essa cena: a máquina tem magazine pra virar o turno sozinha, mas a fila de programas nunca está pronta. Preparar e conferir tudo no bloco de notas dá tanto trabalho — e tanto medo de deixar passar erro — que o operador empurra pra depois. Resultado: um equipamento de centenas de milhares de reais parado, esperando texto. |
| Card 1 | **Máquina esperando programa** — O magazine está montado, a máquina podia emendar um programa no outro a noite toda. Mas preparar a fila no bloco de notas dá tanto trabalho que ninguém monta — e o fuso fica parado. |
| Card 2 | **Retrabalho** — O cliente mudou o inserto e agora são 30 programas pra corrigir. Um por um. A mesma edição, trinta vezes. Quando termina, o turno já acabou. |
| Card 3 | **Torre de Babel** — Fanuc fala uma língua, Siemens fala outra, Haas fala outra. Usar o código errado na máquina errada é receita pra alarme — ou pior. |
| Card 4 | **Medo de errar** — Um caractere trocado no código e a ferramenta quebra, a máquina para, a peça vai pro lixo. Esse medo trava o operador antes de cada envio. |
| CTA secundário | Veja como resolver ↓ (âncora para `#solucao`) |

> ✅ APROVADO p/ v2 (2026-07-05, resolve a pendência 1): abertura do storytelling vira **"Toda fábrica conhece essa cena:"** — resto do parágrafo intacto. No site v1 no ar permanece "oficina" até a troca.

## §3. Solução (Bloco 3 — `#solucao`)

**Contexto:** 4 linhas texto↔imagem alternadas; cada uma com badge de benefício, H3, parágrafo e caixa "Na prática:" (fato concreto — nunca "veja na tela").

| Elemento | Texto em uso |
|---|---|
| Kicker | FlowNC: edite em lote, confira antes de gravar e publique com confiança — tudo em português. |
| Kicker | FlowNC: O Editor CNC para verificação, padronização e edição de programas em lote. | 🔶 PROPOSTA |
| H2 | A fila do dia montada em minutos — não em uma tarde inteira. |
| Subtítulo | O FlowNC é o editor CNC moderno, em português, que transforma horas de preparo manual em minutos de trabalho conferido — do lote inteiro ao último caractere. |
| Subtítulo | O FlowNC é o Editor CNC em português que transforma horas de preparo manual em minutos de trabalho conferido — com o diferencial de edição em lote de programas. | 🔶 PROPOSTA |

**Pilar 1 — badge `EDIÇÃO EM LOTE`** · 📷 `hero-lote-completo@2x.png`
- H3: Monte a alteração uma vez. Aplique na pasta inteira.
- Parágrafo: Selecione os programas, configure a troca (substituir, inserir bloco, remover comando ou renomear) e veja exatamente o que vai mudar em cada arquivo — antes de gravar qualquer coisa. O que levava uma tarde, termina em minutos.
- Na prática: monte a troca (ex.: M08 → M07), selecione 30 programas e cada arquivo mostra o seu chip com o que será alterado — nada muda antes de você mandar.

**Pilar 2 — badge `CONFERÊNCIA`** · 📷 `solucao-relatorio-auditoria@2x.png`
- H3: Conflitos aparecem antes. Resultados aparecem depois.
- Parágrafo: Se um código não existe no programa ou se há conflito entre alterações, o FlowNC avisa com um badge âmbar **antes** de você executar. Depois, o relatório mostra exatamente o que foi aplicado em cada programa — linha por linha.
- Na prática: ao final, o relatório confirma "30 de 30 programas alterados", troca por troca, linha por linha — é a sua conferência documentada antes de mandar pra máquina.

**Pilar 3 — badge `EDITOR`** · 📷 `solucao-editor-2d@2x.png` (imagem-vitrine da página)
- H3: Código colorido, clique interativo, desfazer — dentro do mesmo app.
- Parágrafo: O editor destaca cada família de código por cor (G em azul, M em laranja, coordenadas em verde, comentários em cinza), com pesquisa rápida, ir para linha (Ctrl+G) e desfazer imediato após salvar. Tudo no mesmo ambiente, sem trocar de programa.
- Na prática: com cada família numa cor, um comando fora do lugar salta aos olhos na hora — antes de ir pra máquina, não depois do alarme.

**Pilar 4 — badge `BIBLIOTECA POR MÁQUINA`** · 📷 `solucao-perfil-maquina@2x.png`
- H3: Seus cabeçalhos, ciclos e sub-rotinas a um clique — organizados por máquina.
- Parágrafo: Cada máquina da fábrica tem seu perfil no FlowNC, com biblioteca própria de códigos e snippets. Salvou uma vez, usa sempre. Troca de máquina no seletor do topo e o FlowNC carrega a biblioteca certa.
- Na prática: troque do torno para o centro no seletor do topo e a biblioteca certa carrega na hora — comando de Fanuc não vai parar no programa da Siemens.

| Elemento | Texto em uso |
|---|---|
| Faixa roadmap | No roadmap: validação de códigos perigosos em tempo real · tradução automática entre dialetos de controladores. Quando estiver pronto, você será o primeiro a saber. |
| CTA da seção (NO AR) | Baixar o FlowNC Beta (grátis) + micro "Grátis até 01/09/2026 · Windows · Funciona offline" |
| CTA da seção (**v3**) | Experimentar grátis + micro "Teste gratuito durante o beta · Sem cartão · Sem compromisso" |

## §4. ROI / Economia (Bloco 4 — `#economia`)

**Contexto:** seção escura; tabela Manual×FlowNC, gráfico de barras (HTML/CSS) e 2 cards de âncora de custo.

> ✅ APROVADO p/ v2 (2026-07-05 — M5, hierarquia de ROI): no v2 a seção **abre** com o argumento Hora-Máquina Parada em um **Callout Box de Liderança** (destaque visual máximo, ícone de spindle ROI-02), e só depois vêm tabela, gráfico e o card de Utilização. Ordem nova: **1)** Callout "Hora-máquina parada" (texto do atual Card 1, promovido a líder da seção) → **2)** Tabela Manual×FlowNC → **3)** Gráfico de barras → **4)** Card "Utilização por turno". Nenhum texto muda de conteúdo — só a hierarquia.
> ✅ APROVADO p/ v2 (número-líder do callout): tipografia grande **"R$150–250"** com rótulo "custo de cada hora de fuso parado" — reforço direcional: pesquisa GRV Software 2024 (≈R$180–190 em SP/MG). Mantém o disclaimer; segue ⚠ não usar em anúncio pago sem validar.

| Elemento | Texto em uso |
|---|---|
| Kicker | Faça a conta: 5 horas de edição manual viram minutos — e cada hora de fuso parado custa mais que meses de FlowNC. |
| H2 | Mais horas de fuso girando, com a mesma equipe. |
| Subtítulo | Cenário real de uma fábrica com 30 programas para ajustar: |
| Tabela — Tempo | Na mão: ~10 min por programa × 30 = **~5 horas** · FlowNC: Montar a alteração + executar = **minutos** |
| Tabela — Custo do operador | Na mão: ~5h × R$20/h = **~R$100 por lote** · FlowNC: Fração do tempo |
| Tabela — Risco | Na mão: Cada arquivo aberto é uma chance de erro · FlowNC: Pré-visualização + aviso antes de gravar |
| Disclaimer | (Valores médios de mercado — faça a conta com os seus.) |
| Gráfico — título | Tempo para alterar 30 programas |
| Gráfico — barras | "Na mão (bloco de notas) · ~5 horas · ~5h de edição manual cansativa" × "Com o FlowNC · Minutos" |
| Card 1 | **Hora-máquina parada** — A hora de usinagem de um centro 3 eixos no Brasil custa em média de R$ 180 a R$ 190 (dados da pesquisa nacional GRV Software 2024), podendo chegar a R$ 250 dependendo da complexidade. Cada hora de fuso parado esperando a preparação manual lenta de programas é dinheiro que escorre pelo chão da fábrica. |
| Card 2 | **Evite quebras caras** — Um erro de digitação de caractere no bloco de notas pode quebrar ferramentas de alto custo (uma fresa ou inserto quebrado custa de R$ 150 a R$ 600 na usinagem) e estragar a peça que estava no fuso. O FlowNC previne essa quebra ao permitir que você visualize as alterações e valide chips de conflito antes de publicar. |
| CTA da seção (NO AR) | Baixar o FlowNC Beta (grátis) + micro "Grátis até 01/09/2026 · Funciona offline · Sem cartão" |
| CTA da seção (**v3**) | Experimentar grátis + micro "Teste gratuito durante o beta · Sem cartão · Sem compromisso" |

> ⚠ Valores R$150–250/h e R$150–600 (fresa) são **estimativas a confirmar** (Anexo C da pesquisa). O disclaimer cobre a página, mas não usar em anúncio sem validar.

## §5. Comparativo (Bloco 5 — `#comparativo`)

| Elemento | Texto em uso |
|---|---|
| Kicker | Por que não continuar no grátis? Porque grátis não edita em lote, não avisa conflito, não gera relatório e não fala português. |
| Kicker | Por que não continuar no grátis? Porque grátis não é um Editor CNC completo: não edita em lote, não avisa conflito, não gera relatório e não fala português. | 🔶 PROPOSTA |
| H2 | FlowNC vs. o que você usa hoje |
| Colunas | Recurso · FlowNC · Grátis (Notepad++ / NC Viewer) · Editores tradicionais (em inglês) |
| Linhas (12) | Edição em lote (pasta inteira) · Pré-visualização antes de gravar · Avisos de conflito · Relatório do que mudou · Interface em português (PT-BR) · Suporte em português · Interface moderna (2026) *(corrigido 2026-07-05: "dark mode" removido da linha do comparativo — recurso ainda não existe, é roadmap; aplicar no site v1 e v2)* · Perfis por máquina · Snippets editáveis por máquina · Preço em R$ (✓ grátis no beta / Grátis / US$250–575 dólar) · Funciona 100% offline · Pix na compra (pós-beta) |
| Nota | (Comparação baseada em recursos publicados dos concorrentes em julho/2026.) |

## §6. Prova / Convite de fundador (Bloco 6 — `#depoimentos`)

**Contexto:** SEM depoimentos (regra de honestidade — entram só quando existirem de verdade, com nome/cidade/foto reais). Hoje o bloco é o convite de fundador com 3 cards de benefício.

| Elemento | Texto em uso |
|---|---|
| Kicker | Feito no Brasil, em português, por quem entende a rotina da usinagem. |
| H2 | Seja um dos primeiros a testar |
| Storytelling | O FlowNC está em fase beta — e os primeiros testadores estão ajudando a moldar o produto. Se você trabalha com programação CNC no dia a dia, sua opinião vale mais do que qualquer pesquisa de mercado. // Queremos saber: o que funciona, o que falta, o que atrapalha. Em troca, você recebe acesso antecipado e gratuito ao FlowNC completo — enquanto os outros ainda vão estar editando no bloco de notas. |
| Card 1 (NO AR) | **Acesso completo, grátis** — Todos os recursos liberados até 01/09/2026. Sem versão capada, sem função escondida atrás de cadastro — o FlowNC inteiro, de graça, durante o beta. |
| Card 1 (**v3 — aprovado**) | **Acesso completo durante o beta** — Todos os recursos liberados, sem versão capada, sem função escondida atrás de cadastro. Teste o FlowNC inteiro. |
| Card 2 | **Você molda o produto** — O que os primeiros testadores apontarem — o que funciona, o que falta, o que atrapalha �| Kicker | Sem complicação: só o seu e-mail para receber as atualizações do Beta. |
| H2 | Pronto para liberar sua máquina do bloco de notas? |
| Subtítulo (NO AR) | O FlowNC Beta é gratuito até **01/09/2026**. O software processa tudo localmente no seu computador — seus programas CNC não sobem para a internet e a segurança industrial dos dados da sua fábrica está garantida. |
| Subtítulo (**v3 — aprovado**) | O FlowNC Beta está aberto para testes. O software processa tudo localmente no seu computador — seus programas CNC não sobem para a internet e a segurança industrial dos dados da sua fábrica está garantida. |
| Form — label 1 | E-mail * (placeholder: seu@email.com) |
| Form — label 2 | Nome (opcional) (placeholder: Como podemos te chamar?) |
| Form — botão | Baixar o FlowNC Beta |
| Form — microcopy | Download direto em ZIP · Sem spam — apenas avisos de versão nova e do lançamento · Saia da lista quando quiser |
| Form — erro (JS) | Confira o endereço de e-mail e tente de novo. |
| Form — sucesso (JS) | Pronto! O download vai começar em instantes. Se não começar, clique aqui para baixar manualmente. |

**Guia SmartScreen (3 passos rápidos, de forma amigável):**
- Título: Primeira vez abrindo? O Windows pode mostrar avisos — é normal. Veja como rodar em 1 minuto:
- Intro: O FlowNC Beta ainda não tem assinatura digital paga (ela entra no lançamento oficial). Por isso o navegador e o Windows podem desconfiar do executável. O programa é seguro e roda offline:
- PASSO 1 — no navegador: Se o Chrome ou Edge segurar o download com a mensagem de "arquivo não baixado com frequência", clique nos três pontinhos ao lado do arquivo e escolha **"Manter"** (comportamento padrão do navegador para programas novos).
- PASSO 2 — extraia o ZIP (não pule!): Clique com o botão direito no ZIP baixado → **"Extrair Tudo…"** → escolha uma pasta. Não execute direto de dentro do ZIP, caso contrário o app não conseguirá gravar suas configurações locais.
- PASSO 3 — no aviso do Windows: Ao abrir o **FlowNC.exe**, clique em **"Mais informações"** no aviso azul do SmartScreen e selecione **"Executar assim mesmo"**. O app roda offline e não altera as configurações do seu Windows.
- Faixa final: O FlowNC não acessa a internet, não coleta dados e não altera nada fora da pasta que você escolher. Seu PC, suas regras.lique nos **três pontinhos (⋯)** ao lado do download e em **"Manter"** (ou "Manter assim mesmo").
- PASSO 2 — extraia o ZIP (não pule!): Clique com o botão direito no ZIP baixado → **"Extrair Tudo…"** → escolha uma pasta (ex.: Área de Trabalho). **Não** execute o FlowNC.exe de dentro do ZIP — assim ele não consegue salvar seus dados e não abre.
- PASSO 3 — no aviso azul do Windows: Ao abrir o **FlowNC.exe**, pode aparecer a tela azul "O Windows protegeu o computador": → clique em **"Mais informações"** e depois em **"Executar assim mesmo"**. Só na primeira vez.
- Faixa final: O FlowNC não acessa a internet, não coleta dados e não altera nada fora da pasta que você escolher. Seu PC, suas regras.

## §8. FAQ (Bloco 8 — `#faq`) — 10 perguntas

| # | Pergunta | Resposta (resumo fiel — texto integral no HTML) |
|---|---|---|
| 1 | Funciona com a minha máquina? | Se lê G-code (Fanuc, Siemens, Haas, Mazak, Heidenhain…), serve; edita arquivo-texto padrão; perfis evitam misturar comandos. |
| 2 | Preciso de internet pra usar? | Não; 100% offline; ideal pro chão de fábrica. |
| 3 | O pessoal de TI precisa liberar alguma coisa? | Executável portátil; extrai o ZIP e roda; sem admin, sem alterar o sistema. |
| 4 | O que acontece quando o beta acabar? | Aviso nos últimos 7 dias; depois tela com link p/ nova versão ou compra; arquivos intactos. |
| 4b | Quanto vai custar depois do beta? | Preço anunciado antes do fim do beta; em reais, Pix e NF; referência "menos que uma fresa de topo"; beta tester tem condição especial. |
| 5 | Vai ter nota fiscal? | Sim, no lançamento; beta é gratuito. |
| 6 | Roda em qual Windows? | Windows 10+ (64 bits), sem hardware especial. |
| 7 | E pastas grandes, centenas de programas? | Feito pra isso; lote seleciona quantos quiser; lista não trava. |
| 8 | Vocês veem meus programas? | Não; 100% local, zero telemetria; único dado é o e-mail do formulário, só para avisos. |
| 9 | Preciso saber programar pra usar? | Não; feito pra operador/preparador/programador; interface em português e visual. |

## §9. Fechamento + rodapé (Bloco 9)

| Elemento | Texto em uso |
|---|---|
| Kicker | Volte pra produção. Deixe o retrabalho com o FlowNC. |
| H2 | O gargalo não é a sua máquina. **É o bloco de notas.** |
| Subheadline | A fila de programas pronta e conferida em minutos — é isso que separa uma máquina parada de uma máquina rodando sem parar. |
| CTA terminal (NO AR) | Baixar o FlowNC Beta (grátis) + micro "Grátis até 01/09/2026 · Windows · Offline · Sem cartão · Sem cadastro longo" |
| CTA terminal (**v3**) | Experimentar grátis + micro "Teste gratuito durante o beta · Sem cartão · Sem compromisso" |
| Rodapé | v4.0 · Beta · contato.flownc@gmail.com · Joinville, SC — Brasil · Termos de Uso · Política de Privacidade · © 2026 FlowNC · Todos os direitos reservados. |
| Rodapé | v4.0 · Beta · Editor CNC com edição em lote · contato.flownc@gmail.com · Joinville, SC — Brasil · Termos de Uso · Política de Privacidade · © 2026 FlowNC · Todos os direitos reservados. | 🔶 PROPOSTA |

---

# PARTE 2 — MOBILE (`site/mobile.html`)

**Contexto:** versão compacta app-native; celular é redirecionado para ela automaticamente. Papel do mobile: **capturar o e-mail e mandar o link pro PC** (o FlowNC é software Windows). Só os textos que divergem do desktop:

| Elemento | Texto em uso |
|---|---|
| `<title>` | FlowNC Mobile — O editor CNC moderno |
| `<title>` | FlowNC Mobile — Editor CNC com Edição em Lote | 🔶 PROPOSTA |
| Hero | kicker/H1 iguais ao desktop; subheadline SEM a 2ª frase ("A máquina para de esperar…") |
| Card de conversão — título | 📩 Pegar o link para baixar no PC |
| Card de conversão — texto | O FlowNC é um software para Windows (PC). Digite seu e-mail para participar do Beta gratuito e receber o link do instalador portátil: |
| Botão | Quero o link de download → |
| Microcopy | Sem spam — só avisos de versão nova e do lançamento. |
| Link direto | Ou baixar o arquivo .zip direto no celular (211 MB) ⚠ *baixa sem e-mail — decisão pendente do Mestre (pendência 4)* |
| Sucesso (JS) | ✅ Cadastro recebido! Aqui está o seu link de download: Baixar FlowNC Beta (.zip · 211 MB) — Dica: copie este link e abra no computador da fábrica — o FlowNC roda no Windows. |
| Dor — H2 | A rotina que trava a fábrica (3 cards: Máquina esperando programa · Retrabalho interminável · Medo de quebrar ferramenta) |
| Solução — kicker | Edite em lote · Confira · Publique |
| Solução — pilares | mesmos badges do desktop; H3/parágrafos encurtados (texto integral no HTML) |
| Economia — cards | "NA MÃO: ~5 Horas por lote / Cada arquivo aberto manualmente é uma chance de erro" × "COM O FLOWNC: Minutos / Montagem visual, pré-visualização de chips e gravação atômica" |
| Comparativo | 4 itens: lote · pré-visualização · avisos+relatório · PT-BR |
| FAQ | 4 itens: máquina compatível · internet · TI/admin · preço pós-beta |
| Barra fixa inferior (NO AR) | FlowNC Beta v4.0 · Grátis até 01/09/2026 · Windows · botão "Baixar grátis ↓" |
| Barra fixa inferior (**v3**) | FlowNC Beta v4.0 · Teste gratuito por tempo limitado · Windows · botão "Experimentar grátis ↓" |

> ⚠ "gravação atômica" (card Economia) é jargão técnico — candidato a simplificar (pendência 5).

---

# PARTE 3 — Textos legais

- `site/termos.html` — Termos de Uso (versão simples).
- `site/privacidade.html` — Política de Privacidade (dados locais; e-mail só para avisos; Cloudflare Web Analytics sem cookies; e-mails em D1/KV).
- Alterações nesses textos também passam por este contrato (adicionar seção aqui quando forem refinados).

# Pendências de copy (fila de refino para agentes)

1. Padronizar "oficina"→"fábrica" nos pontos restantes (storytelling do §2; conferir com o Mestre antes).
2. Formalizar a **condição de fundador** (§6, card 3) — o que exatamente o beta tester ganha no lançamento.
3. Confirmar valores de mercado do §4 (hora-máquina R$150–250, fresa R$150–600) antes de usar em anúncio.
4. Decidir o link direto sem e-mail no mobile (vaza lead × reduz atrito).
5. Simplificar "gravação atômica" no mobile.
6. v2 (pós-tráfego): banco de headlines alternativas para teste A/B — §6 da pesquisa (headlines 1–10).


---

## Bloco 10 — E-mail de boas-vindas ao lead (transacional)

> Enviado automaticamente pelo `/api/lead` (Resend) quando o visitante se cadastra. Objetivo: relacionamento (agradecer a confiança), reforçar o link de download, desarmar o aviso do SmartScreen e abrir canal direto (Reply-To = Gmail). **Só sai com domínio verificado no Resend.**

**Assunto:** Seu download do FlowNC Beta — obrigado pela confiança

**Corpo (texto):**

Olá, {nome}! *(sem nome: "Olá!")*

Obrigado por se cadastrar para testar o FlowNC — o editor CNC em português que monta a fila inteira de programas em minutos.
Obrigado por se cadastrar para testar o FlowNC — o Editor CNC em português com edição em lote que monta a fila inteira de programas em minutos. 🔶 PROPOSTA

Seu link de download (Windows, .zip, ~211 MB):
{DOWNLOAD_URL}

Como abrir (leva 1 minuto):
1. Extraia o ZIP em qualquer pasta do PC.
2. Dê dois cliques em FlowNC.exe.
3. Se o Windows mostrar o aviso azul "O Windows protegeu o computador" (SmartScreen), clique em "Mais informações" e depois em "Executar assim mesmo". O aviso aparece porque o beta ainda não tem assinatura digital paga — o programa roda 100% offline e não mexe em nada além das pastas que você escolher.

O FlowNC está em teste aberto durante o beta. Em troca, pedimos só uma coisa: seu feedback. Achou um problema, sentiu falta de algo ou quer sugerir uma melhoria? É só RESPONDER este e-mail — cai direto comigo.

Abraço,
Equipe FlowNC
FlowNC — contato.flownc@gmail.com

# PARTE D — Página Storytelling "A máquina que esperava" (`site/v3/d.html`)

> **Status: copy APROVADA pelo Mestre em 2026-07-11 · NO AR desde 2026-07-15** (promovida de `site/v3/d.html` para `docs/site/index.html`; a Parte 1/v2 foi arquivada em `docs/site/_paginas-arquivadas/`). Fonte: `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md` (Cenário 1 — Aquisição, variações ⭐). Arco de 7 beats + FAQ, usinagem protagonista, sistema no máximo 2 telas no corpo (resto na demo). **Será substituída pela PARTE E (LP v4) quando aprovada e construída.**
>
> ⚠️ **CONGELAMENTO:** headline, sub-headline, eyebrow e blocos principais são FIXOS — não podem ser alterados no arquivo `d.html`. Teste A/B permitido em arquivo separado. Ver protocolo completo em `02-CONGELAMENTO-COPY-D.md`.

| Beat / Elemento | Texto |
|---|---|
| **D1 Herói** · eyebrow | Para quem edita programa CNC um por um |
| **D1 Herói** · eyebrow | O Editor CNC para quem edita programas um por um | 🔶 PROPOSTA |
| **D1** · H1 | A mesma troca em 30 programas. **De uma vez.** |
| **D1** · sub | São 23h. Faltam 18 programas, e é a mesma troca de ferramenta em todos eles. Você abre um por um no Bloco de Notas, cansado, com a máquina esperando — sabendo que basta um código passar batido pra peça virar sucata e o turno virar retrabalho. Esse frio na barriga tem conserto. E é mais simples do que você imagina. |
| **D1** · CTA / microcopy | Experimentar grátis · *Teste gratuito durante o beta · Sem cartão · Sem compromisso* |
| **D1** · gancho (loop) | E se o gargalo nunca tivesse sido a sua máquina? |
| **D2 Dor** · H2 | Se você prepara ou programa máquina CNC, essa rotina é sua |
| **D2** · cards | *A mesma troca, 30 vezes* — Abrir, procurar, trocar, salvar. Programa por programa, até o fim da lista. · *Um código que passa batido* — É tudo que separa uma peça boa de uma sucata — e o seu turno de um retrabalho. · *Bloco de Notas não confere nada* — Você edita às cegas: sem aviso, sem comparação, sem rede de segurança. · *Máquina esperando, você correndo* — Fuso parado cobra pressa. Pressa cobra erro. E a revisão sobra pra você, cansado. |
| **D3 Custo** · frase | A troca em si leva um minuto. O jeito manual transforma esse minuto numa tarde — e ainda te deixa revisando na dúvida até a última peça sair boa. |
| **D3** · gancho | Existe um jeito de a fila inteira sair pronta em minutos — e conferida antes de gravar. |
| **D4 Virada** · teaser | E se você fizesse a troca uma vez — e visse, arquivo por arquivo, o que vai mudar antes de gravar qualquer coisa? Sem mudar o seu jeito de trabalhar. Sem programa complicado de aprender. |
| **D5 Revelação** · H2 | Monte a alteração uma vez. Ele aplica em todos os programas que você marcar. |
| **D5** · prova 1 (fila) | **Na prática:** você abre a pasta, marca os programas e monta a troca — substituir código, inserir bloco, remover ou renomear. E se um código não for encontrado, ou houver conflito, um aviso âmbar aparece antes de executar. |
| **D5** · prova 2 (conferência) | **Na prática:** a gravação é tudo-ou-nada — ou o arquivo é gravado certo e inteiro, conferido por SHA-256 (verificação automática, byte a byte), ou nada muda. No fim, um relatório lista o que foi aplicado em cada programa. |
| **D6 Prova** · H2 | Sem depoimento inventado. A prova é você fazer. |
| **D6** · texto | Nenhum depoimento fabricado. Rode com seus próprios arquivos e tire sua conclusão — offline, sem custo, sem instalação. *(menção ao fundador removida por decisão do Mestre em 2026-07-11; texto refinado em 2026-07-16 — retirado o prazo "dez minutos" não medido e o passo a passo tipo tutorial.)* |
| **D6b Oferta** · texto | Tudo gratuito. Portátil e 100% offline: baixou, extraiu o ZIP, rodou — sem instalação, sem senha de administrador, sem internet, sem cartão. Lê G-code de Fanuc, Siemens, Haas, Mazak e Heidenhain. Windows 10 ou mais novo. |
| **D7 Fechamento** · eyebrow | O gargalo nunca foi a sua máquina. Era o Bloco de Notas. |
| **D7** · título / sub | São 23h. Os 18 programas já foram. — A troca feita de uma vez, conferida antes, relatório no fim. A máquina volta a rodar, e o frio na barriga fica no passado. A única diferença entre essa noite e as outras? Você baixou o FlowNC hoje. |

**Cenário 2 (Monetização/assinatura)** também aprovado em `14-COPY-DOIS-CENARIOS.md`, mas **congelado** até decidir cancelamento, limite do Grátis e portabilidade da licença — não entra nesta página enquanto beta.

---

# PARTE E — LP v4 (nova página de vendas) 🔶 — GATE 2 APROVADO (Mestre, 2026-07-17)

> **Status: ✅ GATE 2 APROVADO pelo Mestre em 2026-07-17** (Estágio 2 do protocolo `docs/operacional/protocolo_pagina_vendas_flownc/PROTOCOLO.md`). A marca 🔶 sai quando o HTML for aplicado em produção (Estágio 3).
> Copy aprovada seção a seção pelo Mestre em 2026-07-16 e revisada em 2026-07-17 (blueprint/histórico:
> `docs/site/LP_v4/LP_v4_copy-secoes.md` + decisões em `LP_v4_aprovado.md`).
> Quando for ao ar em `docs/site/index.html`, **substitui a Parte D** (Partes 1 e D ficam superadas).
> Regras da LP v4: persona única fresador/operador · página 100% anônima · copy curta sem storytelling ·
> "salvar" nunca "gravar" · backup fora da copy · sem prova inventada.

## ⚠ E.0 — Conflitos com regras deste contrato (✅ 1–3 decididos a favor da LP v4 no GATE 2, 2026-07-17 · 🔶 4 decidido em 2026-07-20)

1. **CTA:** regra v3 = CTA único "Experimentar grátis". A LP v4 usa o par "Baixar o FlowNC grátis"
   (desktop) / "Me manda o link pra baixar no PC" (celular) + "Receber o link" (formulário).
   Aprovar a LP v4 = a regra v3 de CTA deixa de valer para esta página.
2. ~~**Data explícita:** regra atual proíbe "grátis até 01/09/2026" em título/destaque. A LP v4 traz
   "Beta gratuito — licença de uso até 01/09/2026" como H2 da Seção 7 (aprovado pelo Mestre em
   2026-07-16 — transparência do beta > escassez implícita). Aprovar = exceção registrada.~~
   **✅ RESOLVIDO em 26/07/2026 — a exceção foi revogada.** O H2 virou "Beta gratuito — versão de
   testes" e a data saiu de toda superfície (site, Termos, e-mail). A transparência que justificava
   a exceção deixou de existir junto com a parede: o app não expira mais.
3. **Microcopy sob CTA:** regra v3 = "Teste gratuito durante o beta · Sem cartão · Sem compromisso".
   LP v4 usa "Grátis no beta · Windows · Sem instalação · Funciona offline" + microlinha
   "O link de download chega no seu e-mail.".
4. **Persona única × dois públicos nomeados** (🔶 novo, 2026-07-20 — decidido pelo Mestre a favor
   da seção). O GATE 2 travou persona única para a LP v4: "o fresador/operador CNC… o dono da
   oficina fica pra fase paga (pós-beta). Nada de papo corporativo ou ROI"
   (`docs/site/LP_v4/LP_v4_aprovado.md`). A Seção 5B (E.6-A) nomeia **dois** públicos —
   "pra quem edita" e "pra quem responde pela máquina". Decisão: **exceção aberta só para esta
   seção.** O resto da página segue fechado — **não** reabre ROI, conta de economia, preço,
   comparativo nem linguagem corporativa. O segundo público entra pelo ganho operacional
   (máquina rodando), nunca por planilha.

## E.1 — Metadados e peças de apoio

| Elemento | Texto |
|---|---|
| `<title>` | FlowNC — Editor CNC: corrija 30 programas de uma vez |
| Meta description | Editor CNC pra Windows: aplique uma alteração em todos os programas de uma vez e confira antes de salvar. Grátis no beta, sem instalação, funciona offline. |
| Barra de navegação | Demo · Como funciona · Instalação · FAQ · [Baixar grátis] |
| Botão fixo de rolagem | Baixar grátis (âncora na Seção 9) |

Todos os botões de baixar da página rolam para a Seção 9 (formulário de e-mail).

## E.2 — Seção 1 · Topo

| Elemento | Texto |
|---|---|
| Linha acima do título | Editor CNC · Pra quem edita programa CNC no bloco de notas |
| Título (H1) | **Edição de múltiplos programas, sem medo de errar.** 🔶 *(atualizado 2026-07-20 — decisão do Mestre: o slogan oficial `#17` vira o H1. Supera "Corrija 30 programas de uma vez — sem medo de errar.", **retirada**. A categoria "Editor CNC" segue na linha acima, como manda `#17` — o slogan acompanha, nunca substitui.)* |
| Subtítulo | Monte a alteração uma vez, aplique em todos os programas — e confira antes de salvar. |
| Botão (computador) | Baixar o FlowNC grátis |
| Microlinha do botão | **Padrão (celular/tablet/Mac):** O link de download chega no seu e-mail.<br>**Desktop Windows:** Baixa na hora aqui no PC — e o link vai pro seu e-mail também. |
| Botão (celular) | Me manda o link pra baixar no PC |
| Linha abaixo do botão | Grátis no beta · Windows · Sem instalação · Funciona offline |

## E.3 — Seção 2 · Demonstração

| Elemento | Texto |
|---|---|
| Título (H2) | Veja funcionando. |
| Apoio | Uma alteração aplicada em 30 programas, do início ao fim. 🔶 *(atualizado 2026-07-20 — o slogan saiu daqui e virou o H1; esta linha recupera o "30 programas" que a página perdeu no topo, sem o "sem corte e sem truque" que o Mestre já havia descartado)* |
| Legendas dos passos | 1 · Aponte a pasta dos programas — 2 · Monte a alteração — 3 · Confira e salve |
| Botão após o vídeo | (mesmo par computador/celular da Seção 1) |

Vídeo com **30 programas** (obrigatório — sustenta o "sem corte e sem truque").

## E.4 — Seção 3 · O problema

| Elemento | Texto |
|---|---|
| Título (H2) | Você conhece essa rotina: |
| Dor 1 | Chegou o plano de processo — e a edição é programa por programa, no bloco de notas. |
| Dor 2 | O serviço mudou de máquina — e tem código pra corrigir em todos os programas. |
| Dor 3 | Magazine montado — e as chamadas de ferramenta pra acertar, T por T. |
| Fecho | Não é falta de atenção. É ferramenta errada pro trabalho. |

## E.5 — Seção 4 · Como funciona

| Elemento | Texto |
|---|---|
| Título (H2) | Simples assim: |
| Apoio | Se o programa abre no bloco de notas, o FlowNC edita — G-code padrão ISO, de Fanuc a Siemens. |
| Passo 1 | **Aponte a pasta** — o FlowNC lista todos os programas. |
| Passo 2 | **Monte as alterações** — substituir códigos, alterar ferramenta, o que precisar. |
| Passo 3 | **Confira e salve** — você vê o que muda em cada programa antes de salvar. |
| Fecho | Aquela alteração chata e repetitiva? Vira uma tarefa só. |

> ✅ **Correção E2 (validador rodada #1) — APROVADA e aplicada em 2026-07-18** (Mestre "ok está bom").
> A linha de Apoio acima trouxe a resposta de **compatibilidade** do FAQ (item 1) pro **corpo**
> da página — antes ela só vivia no FAQ (sanfona, no fim), e é a dúvida que trava a decisão.
> Aplicada em `docs/site/_refino/lp-v4/index.html` (seção Como funciona). Sobe E2 de 3/5 → 5/5
> (score 88 → ~90). Vai à produção junto com a Parte E. Não é texto novo: realoca verdade já
> aprovada. Regras conferidas: categoria "Editor CNC" · sem "gravar" · sem prova inventada · copy curta.

## E.6 — Seção 5 · O que ele faz

| Elemento | Texto |
|---|---|
| Título (H2) | Além da edição em lote: |
| Função 1 | **Editor moderno** — edição e salvamento rápidos, sem depender do bloco de notas. |
| Função 2 | **Avisos antes de salvar** — código não encontrado ou conflito, ele avisa na hora. |
| Função 3 | **Inserir, remover e renomear** — em todos os programas, de uma vez. |
| Função 4 | **Biblioteca por máquina** — seus códigos salvos, separados por comando. |
| Função 5 | **Modelos de alteração** — montou uma vez, salvou, usa sempre. |
| Fecho | E tem mais — mas isso você descobre usando. |

## E.6-A — Seção 5B · Operador × Gestor ✅ APROVADA (Mestre, 2026-07-20)

> ✅ Aprovada pelo Mestre e **aplicada** em `docs/site/_refino/lp-v4/index.html` (seção `#quem-ganha`,
> rótulo "05 / Operador × Gestor"). Segue com a marca 🔶 da Parte E enquanto a LP v4 inteira não for
> promovida à produção. Entra entre a Seção 5 (O que ele faz) e a Seção 6 (Como
> instalar) — depois do leitor saber o que o app faz, antes da parte logística.
> Numerada `E.6-A` de propósito: não renumera E.7–E.12 nem quebra referência cruzada existente.
> Depende do conflito **E.0 nº 4** (exceção à persona única).

| Elemento | Texto |
|---|---|
| Título (H2) | O mesmo trabalho, visto de dois lugares. |
| Apoio | Preparar a sequência inteira de uma vez muda o dia de quem edita — e muda a produção de quem responde pela máquina. |
| **Bloco 1 — rótulo** | Pra quem edita |
| Bloco 1 — título | Você prepara a sequência inteira de uma vez. |
| Bloco 1 — corpo | Magazine montado, plano de processo na mão — e os T/H, as origens e os cabeçalhos pra acertar em dezenas de programas. No FlowNC você monta a alteração uma vez, aplica em todos e confere antes de salvar. |
| Bloco 1 — fecho | O trabalho continua seu. O que sai é a conferência arquivo por arquivo. |
| **Bloco 2 — rótulo** | Pra quem responde pela máquina |
| Bloco 2 — título | A máquina não fica esperando programa. |
| Bloco 2 — corpo | O gargalo raramente é a máquina — é o preparo. Quando montar e conferir uma sequência longa dá trabalho demais, a sequência encolhe: poucos programas por vez, com parada entre eles. Com os programas prontos e conferidos, a fila entra inteira e a máquina emenda um no outro. |
| Bloco 2 — fecho | Mesma equipe, mesma máquina — menos tempo parada esperando o preparo. |
| Fecho da seção | É um Editor CNC só. O ganho é que aparece em dois lugares. |

**Racional.** A seção nasce do **nível 1 da hierarquia de propósito** (`docs/_canonico/02-CONTEXTO-FLOWNC.md`
§1.1 — "preparar a máquina para rodar"), não de vantagens genéricas: os dois blocos são a **mesma
origem** lida de dois lugares. Bloco 1 = alívio de não conferir arquivo por arquivo — dor nº 7 do
`05-BANCO-DE-COPY v2.md` ("conferir ferramenta por ferramenta antes de rodar", disponível e nunca
usada em copy). Bloco 2 = ângulo **★ nº 0** do `04-PESQUISA-PAGINA-VENDAS.md` ("máquina rodando sem
parar"), somado ao ângulo (e) nº 5 ("preparar a sequência / ordem das ferramentas").

**Guarda de honestidade (§1.1).** "Magazine montado" é **premissa**, não entrega: quem monta o
magazine é o operador; o FlowNC prepara os programas dessa montagem. Nenhuma linha da seção diz ou
sugere que ele ordena magazine ou monta sequência sozinho.

**Conferência das regras travadas:** categoria "Editor CNC" no fecho, sem nenhuma variação de
"editor em lote" como categoria · slogan não usado (não substitui categoria) · backup ausente ·
"antes de salvar", nunca "gravar" · zero número (sem %, R$ ou "X horas").

## E.7 — Seção 6 · Como instalar

| Elemento | Texto |
|---|---|
| Título (H2) | Sem instalação. Baixou, rodou. |
| Passo 1 | **Baixe o ZIP** — direto aqui no PC ou pelo link que vai pro seu e-mail. |
| Passo 2 | **Extraia a pasta** — botão direito → "Extrair tudo". Não rode de dentro do ZIP. |
| Passo 3 | **Abra o FlowNC.exe** — pronto. Pode rodar até de um pendrive. |
| Bloco destacado — título | ⚠ O Windows vai mostrar este aviso. É normal. |
| Bloco destacado — texto | Todo app novo, sem assinatura digital, passa por isso. Clique em **Mais informações → Executar assim mesmo** e o FlowNC abre normalmente. |
| Legenda do print | É esta tela azul. Ela aparece só na primeira vez que você abre cada versão. |

## E.8 — Seção 7 · Aviso do beta

| Elemento | Texto |
|---|---|
| Selo (`.date-badge`) | Versão de testes |
| Título (H2) | Beta gratuito — versão de testes |
| Linha 1 | Em fase de lançamento. Grátis durante todo o beta. |
| Linha 2 | Quando sair uma versão nova, você recebe o aviso por e-mail — o app continua abrindo normalmente. |
| Linha 3 | Novas versões saem com frequência — o link chega no seu e-mail. |
| Linha 4 | E vem mais por aí: novas funções já em desenvolvimento pras próximas versões. |
| Linha 5 | Você é um dos primeiros usuários — sua sugestão molda as próximas versões: **contato.flownc@gmail.com** |

Nota: atualização NÃO é automática — o usuário baixa a versão nova pelo link do e-mail (nunca prometer auto-update).

**Sem data e sem parede (decisão do Mestre, 26/07/2026 — opção A).** Nenhum texto desta seção pode citar data nem dizer que o app "para de abrir". A regra completa está em **Regras de copy → "Data: proibida em QUALQUER superfície"**, e vale para site, Termos de Uso e e-mail.

## E.9 — Seção 8 · Perguntas frequentes

| # | Pergunta | Resposta |
|---|---|---|
| 1 | Funciona com a minha máquina? | Se o seu programa abre no bloco de notas, funciona. O FlowNC edita texto puro, com os códigos padrão ISO da indústria. |
| 2 | Preciso de internet pra usar? | Não. Só o download precisa de internet — depois é 100% offline. |
| 3 | Funciona no celular? | Não. É um app pra Windows (computador). Pelo celular, cadastre seu e-mail e baixe depois no PC. |
| 4 | O TI precisa liberar alguma coisa? | Não. Sem instalação e sem senha de administrador: extraiu o ZIP, rodou. |
| 5 | Vai ficar pago depois do beta? | Sim, a versão oficial será paga — o lançamento vem em breve. Quem usa o beta é avisado por e-mail antes, e as condições serão publicadas aqui na página. |
| 6 | O .exe não abre. E agora? | Extraia o ZIP antes de abrir (botão direito → Extrair tudo). O aviso azul do Windows é normal — o passo a passo está logo acima. |
| 7 | Vocês veem meus programas? | Não. Tudo roda no seu computador. O único dado que pedimos é o e-mail do download. |

## E.10 — Seção 9 · Chamada final + e-mail

| Elemento | Texto |
|---|---|
| Título (H2) | Chega de editar um por um. |
| Apoio | **Padrão:** Digite seu e-mail e receba o link pra baixar o FlowNC Beta.<br>**Desktop Windows:** Digite seu e-mail: o download começa na hora, e o link ainda vai pro seu e-mail como garantia. |
| Campo | seu e-mail |
| Botão | **Padrão:** Receber o link<br>**Desktop Windows:** Baixar agora |
| Linha abaixo | Grátis · Sem spam — só o link e o aviso de versão nova · Política de Privacidade |
| Mensagem pós-envio | **Padrão:** Pronto! O link tá no seu e-mail. Se não chegar em 1 minuto, olhe o spam.<br>**Desktop Windows:** Baixando o FlowNC… o link também foi pro seu e-mail, como garantia. |
| Erro — e-mail inválido | Confere o e-mail — parece incompleto. |
| Erro — falha no envio | **Padrão:** Não foi dessa vez — tente de novo ou escreva pra contato.flownc@gmail.com<br>**Desktop Windows:** O download começou. Só não consegui guardar seu e-mail — se quiser receber o aviso de versão nova, escreva pra contato.flownc@gmail.com. |

**Variante "Desktop Windows"** = quando o JS marca `<html class="is-instant-download">`, o que acontece em desktop Windows com mouse (`navigator.userAgent` + `pointer: fine`) — **nunca** por largura de tela. Um iPad largo recebe a variante Padrão. Fonte do comportamento: `assets/lp-v4/js/lp-v4.js` (bloco do formulário) e as regras `.only-email` / `.only-instant` em `assets/lp-v4/css/lp-v4.css`.

## E.11 — Seção 10 · Rodapé

| Elemento | Texto |
|---|---|
| Linha 1 | **FlowNC** · Editor CNC · Beta |
| Linha 2 | contato.flownc@gmail.com · Joinville, SC |
| Linha 3 | Termos de Uso · Política de Privacidade |
| Linha 4 | © 2026 FlowNC — Todos os direitos reservados. |

## E.12 — E-mail de boas-vindas (substitui o Bloco 10 quando a LP v4 for ao ar)

**Assunto:** Seu link pra baixar o FlowNC

**Corpo:**

> Aqui está o link pra baixar o FlowNC Beta: {DOWNLOAD_URL}
> 3 passos: baixe o ZIP → extraia a pasta (botão direito → Extrair tudo) → abra o FlowNC.exe.
> O Windows mostra um aviso azul na primeira vez — é normal: **Mais informações → Executar assim mesmo**.
> Grátis durante o beta · Sem instalação · Funciona offline.
> Sugestões? Responda este e-mail.
> — FlowNC · Editor CNC

---

# Changelog

- **2026-07-26 (ressync de estado — a LP v4 está no ar e o contrato não sabia):** conferência direta no HTML mostrou que `docs/site/index.html` carrega `assets/lp-v4/*` e o H1 do slogan `#17` — ou seja, a **Parte E (LP v4)** foi promovida entre 20 e 26/07 e o cabeçalho deste contrato ainda dizia que ela era "proposta 🔶 que vai substituir a página no ar", com a Parte D marcada como no ar. Cabeçalho reescrito com tabela de estado real das três partes. **As marcas "(NO AR)" nas Partes 1 e D foram mantidas de propósito** — significam "estava no ar naquela geração"; reescrevê-las falsificaria o histórico (aquelas páginas realmente traziam "Grátis até 01/09/2026"). Isso resolve a pendência aberta no item anterior: não havia 7 linhas erradas para consertar, havia **um cabeçalho desatualizado em duas gerações**. Regra de escassez endurecida: data proibida em **qualquer** superfície, inclusive Termos e FAQ, que antes eram exceção.
- **2026-07-26 (sem data e sem parede — Seção 7 e FAQ 5):** decisão do Mestre (opção A). A frente do MVP Explorer foi parada e a monetização sai do ar por enquanto; o 4.0 vira o sistema oficial. Dois efeitos na copy: (a) **nenhuma data** — `01/09/2026` sai do H2 e do corpo da Seção 7, porque data em texto vira promessa e, se a versão nova atrasar, quebra confiança à toa; (b) **nenhuma parede** — a linha "esta versão beta expira e para de abrir" virou factualmente falsa: desde a `4.0.5-beta` o app **continua abrindo** depois da data (`beta_guard.BLOQUEIA_AO_EXPIRAR = False`, commit `51a0549`). Novo H2 "Beta gratuito — versão de testes"; selo `.date-badge` passa a "Versão de testes" (elemento que estava no ar e não constava do contrato — dívida quitada); FAQ 5 mantém o "sim, será paga" (honestidade) e troca "depois do beta" por "lançamento em breve", sem preço nem prazo. Estende a diretriz de CTA v3 (09/07) do CTA para o corpo da S7 e o FAQ. ⚠ Resíduo pré-existente: várias linhas marcadas "(NO AR)" nas seções E.2/E.5/E.6/E.9/E.11 ainda citam "Grátis até 01/09/2026" — o HTML no ar **não** as contém (só 3 ocorrências, todas na S7). Sincronizar numa próxima passada.
- **2026-07-20 (slogan `#17` vira o H1 da LP v4):** decisão do Mestre — a frase-assinatura "Edição de múltiplos programas, sem medo de errar." passa a ser o **H1** da página (E.2). O H1 anterior, "Corrija 30 programas de uma vez — sem medo de errar.", foi **retirado** (volta ao `05-BANCO-DE-COPY v2.md` como candidata fora do ar). A linha acima do título mantém a categoria "Editor CNC" + público, cumprindo `#17` (o slogan acompanha a categoria, nunca a substitui). O apoio da Seção 2 (E.3), que era o slogan, passa a "Uma alteração aplicada em 30 programas, do início ao fim." — recupera a concretude do "30 programas", que era o ativo do H1 antigo. Aplicado em `docs/site/_refino/lp-v4/index.html`. ⚠ Para revisão do Mestre: o topo agora abre com promessa de marca (genérica) em vez de promessa concreta com número — pode custar conversão; o número reaparece só na Seção 2.
- **2026-07-20 (E.6-A — Seção 5B "Operador × Gestor" 🔶 PROPOSTA):** copy nova proposta (2 blocos: "pra quem edita" / "pra quem responde pela máquina"), escrita a partir do **nível 1 da hierarquia de propósito** gravada em `docs/_canonico/02-CONTEXTO-FLOWNC.md` §1.1 (commit `afd12f9`) — preparar a máquina pra rodar. Fontes de tom: dor nº 7 do `05-BANCO-DE-COPY v2.md` (operador) e ângulo ★ nº 0 do `04-PESQUISA-PAGINA-VENDAS.md` (gestor). Conflito **E.0 nº 4** aberto e decidido pelo Mestre: exceção à persona única do GATE 2, válida **só** para esta seção — sem reabrir ROI, preço ou comparativo. Alvo confirmado = LP v4 em refino (`docs/site/_refino/lp-v4/index.html`); produção (Parte D) intocada. HTML só depois da aprovação.
- **2026-07-17 (PARTE E — LP v4 🔶):** copy completa da nova página (10 seções + metadados/peças de apoio + e-mail de boas-vindas) transportada do blueprint aprovado (`docs/site/LP_v4/LP_v4_copy-secoes.md`) para este contrato como 🔶 PROPOSTA — Estágio 2 do protocolo especializado. 3 conflitos de regra sinalizados em E.0 para o GATE 2 (CTA v3 × par de botões novo; data 01/09/2026 no H2 da S7; microcopy v3 × linha de apoio nova). Estado do topo e status da Parte D ressincronizados (Parte D NO AR desde 2026-07-15 como `docs/site/index.html`).
- **2026-07-16 (D6 Prova social — refino):** texto do bloco D6 encurtado e reescrito ("Nenhum depoimento fabricado. Rode com seus próprios arquivos e tire sua conclusão — offline, sem custo, sem instalação."). Removido o prazo "dez minutos" (não era medição real — só a redução de tempo de edição, medida em `LESSONS.md`, é validada) e o passo a passo "copie uma pasta / rode uma troca" (tom de tutorial, não de copy de vendas). Headline D6 ("Sem depoimento inventado. A prova é você fazer.") mantida sem alteração. Aprovado pelo Mestre nesta sessão.
- **2026-07-15 (categoria oficial travada):** adicionada regra inviolável "Categoria = Editor CNC (fixo)" — "edição em lote" é diferencial, nunca categoria; proibido "editor em lote"/"editor de G-code em lote" como rótulo de categoria. Ratifica a decisão `08-DECISOES.md` `#16` (fonte: pesquisa de categoria de 12/07/2026). Slogan da marca "Edite múltiplos programas em poucos cliques." aprovado pelo Mestre e registrado em §0 (tagline da marca — não altera o H1 do site).
- **2026-07-12 (congelamento da copy D):** documento `02-CONGELAMENTO-COPY-D.md` criado; headline, sub-headline, eyebrow e blocos principais travados. Teste A/B permitido em arquivo separado. Referência adicionada ao topo da Parte D.
- **2026-07-11 (Parte D — página Storytelling):** copy do Cenário 1 (Aquisição, variações ⭐) aprovada pelo Mestre e registrada como Parte D; construída em `site/v3/d.html` (no-index, sandbox). Menção ao fundador (D6) removida a pedido do Mestre e substituída por prova de transparência ("copie uma pasta e compare"). Cenário 2 (assinatura) congelado. Não publicada.
- **2026-07-09 (diretriz de CTA v3):** nova política de CTA e escassez (decisão do Mestre): CTA "Experimentar grátis" (padrão SaaS B2B); "grátis até [data]" proibido em superfície visível — escassez via "beta" + fine-print "Teste gratuito durante o beta · Sem cartão · Sem compromisso"; data de expiração só em Termos/FAQ/rodapé mínimo. Linhas v3 adicionadas ao lado das linhas NO AR em cada seção; e-mail transacional e FAQ atualizados.
- **2026-07-03 (v1.0):** copy escrita na sessão P1 e implementada no site.
- **2026-07-03:** revisão de conversão — 13 correções aplicadas (depoimentos falsos → convite de fundador; "Prova:"→"Na prática:"; PILAR→badges de benefício; FAQ de preço; microcopy anti-spam; kickers sem duplicação; datas com ano; menu enxuto; "Volte pra produção"; sem ®).
- **2026-07-04 (v2.0):** documento refeito como CONTRATO sincronizado com o site: "fábrica" padronizado pelo Mestre em vários pontos; guia SmartScreen expandido para 3 passos com simulações visuais; honeypot anti-bot nos formulários; envio de lead para `/api/lead` no mobile.
- **2026-07-04:** Bloco 10 novo — e-mail transacional de boas-vindas ao lead (implementado em `site/functions/api/lead.js`; aguarda domínio verificado no Resend para ativar).
- **2026-07-05 (S2 do PLANO-02 site v2 — APROVADO pelo Mestre "pode seguir"):** para o site v2: H1 novo (contraste Carlton, nº 8 do banco — o H1 do v1 volta ao banco como 🟢 p/ teste A/B); microcopy ÚNICA sob todos os CTAs ("Grátis até 01/09/2026 · Só pede seu e-mail · Windows · Offline · Sem cartão"); "oficina"→"fábrica" no storytelling do §2 (pendência 1 resolvida no v2); §4 ROI reestruturado (Callout Hora-Máquina Parada no topo, M5, número-líder R$150–250). O site v1 no ar permanece com os textos antigos até a Troca da S8 — que agora PRESERVA a v1 (decisão do Mestre: mover para `site/v1/`, nunca apagar).
- **2026-07-06 (ressync do hero — confirmado pelo Mestre):** o **site v2 em produção** (`site/index.html` e `site/mobile.html`) usa o H1 **"Edite 30 programas CNC de uma vez — sem medo de errar"** (banco §3-10) — **não** a headline Carlton nº 8 ("A máquina de meio milhão…") que o planejamento da S2 previa. §1 deste contrato ressincronizado: "Edite 30 programas" = NO AR; "máquina rodando a noite inteira" (v1) e "A máquina de meio milhão" (Carlton) = candidatas fora do ar. ⚠ a subheadline no ar contém "em tempo real" (beira o roadmap) — registrado para revisão.
