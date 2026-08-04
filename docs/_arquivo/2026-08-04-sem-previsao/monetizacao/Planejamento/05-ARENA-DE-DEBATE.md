# ARENA DE DEBATE - PDAA
*(Padrão Blackboard para orquestração de Agentes Autônomos)*

> **[ESTADO DO SISTEMA]**
> **FASE ATUAL:** 3b
> **PRÓXIMO A AGIR:** Arquiteto
> **STATUS:** EM_ANDAMENTO
> *Valores válidos de STATUS: `AGUARDANDO_INICIO` | `EM_ANDAMENTO` | `IMPASSE` | `FINALIZADA`*

---

## [CONTEXTO DA DECISÃO]
*(Humano: já pré-preenchido com o contexto e a evidência de mercado do FlowNC — revise/ajuste antes de iniciar. Os agentes devem ancorar seus argumentos nestes dados.)*

**Produto:** Software desktop (Windows, offline-first) para edição, verificação e padronização em lote de G-code (substituir códigos, inserir blocos, renomear, remover comandos). Usa recursos online limitados para autenticação e sincronização de licenças.
**Usuários diretos:** Operadores CNC, programadores, preparadores e líderes de usinagem (chão de fábrica, baixa afinidade com software complexo).
**Decisores econômicos:** Donos de ferramentarias/usinagens de pequeno/médio porte, gestores industriais e gerentes de produção (moldes, matrizes, peças técnicas).
**Dor central:** Tempo perdido em edições manuais repetitivas, erros humanos caros (colisões, quebras de ferramenta), falta de padronização e dependência de profissionais específicos.
**Objetivo de negócio:** Definir estratégia de monetização e viabilidade mercadológica para lançamento da V4 do FlowNC. Maximizar adoção entre torneiros, ferramentarias e programadores CNC. Estabelecer receita recorrente sustentável.
**Restrições conhecidas:**
- Público geralmente avesso a mensalidades recorrentes por ferramentas auxiliares simples, mas enxerga valor em automação e economia de tempo/código.
- Custos técnicos de infraestrutura são baixos (software roda local via executável compilado offline, exceto por checagem de licença remota).
- Mentalidade predominante de CAPEX (pagar uma vez) vs. OPEX (assinatura).

---

## [EVIDÊNCIA DE MERCADO — dados com fonte]
*(Semeado para reduzir alucinação: os agentes devem tratar estes dados como base factual e citar a fonte ao usá-los. Dado sem fonte aqui é suposição e vem marcado.)*

**Concorrência direta (editores de G-code, preço em USD):**
- CIMCO Edit: US$ 475–3.629. NCPlot: US$ 299. Predator CNC Editor: ~US$ 575 (ou assinatura ~US$ 250/ano). G-Wizard: descontinuado (deixou base de órfãos).
- *Fonte: `docs/marketing/FlowNC_Gemini Guia de Monetização e Vendas.md`; índice em `banco-de-informacoes/01-PESQUISAS-E-CONCORRENCIA.md`.*

**Demografia e mercado (Brasil):**
- Operadores/preparadores/programadores CNC: ~93% homens, média ~34 anos, jornada 44h/semana, salário médio R$ 3.000–6.000.
- Mercado brasileiro de máquinas-ferramenta: ~US$ 900 milhões em 2024. Preferência forte por software **desktop offline**.
- *Fonte: CAGED / Portal Salário, compilado em `docs/pesquisas/2026-07-12-PESQUISA-CATEGORIA-MERCADO.md`.*

**Restrições de TI no chão de fábrica:**
- Comum: proibição de instalar software que exija administrador; redes instáveis ou inexistentes na fábrica. Justifica arquitetura portátil (.zip/exe sem instalador), 100% offline.
- *Fonte: `docs/marketing/REQUISITOS-SETOR.md`.*

**Frequência de uso — PRODUTO É DE USO DIÁRIO (correção do Orquestrador, 2026-07-22):**
- O FlowNC é, por definição de produto, um **substituto do bloco de notas no dia a dia** — editor de uso diário no chão de fábrica, não ferramenta de uso episódico.
- *Fonte: `docs/_canonico/02-CONTEXTO-FLOWNC.md` §1.1 (linha 31: "2º — Substituir o bloco de notas no dia a dia"; linhas 41 e 72: "recursos mais usados no dia a dia da usinagem").*
- **Distinção que os agentes DEVEM respeitar:** o *editor* tem engajamento diário (fato canônico acima). A frequência da *ação de lote específica* ("30 de uma vez") permanece dado não coletado (`INCERTEZAS`). Não confundir as duas: afirmar que "o FlowNC é aberto raramente" contradiz a fonte de verdade e será vetado.

**Modelo de monetização já decidido internamente (ponto de partida, não imposição):**
- Freemium com teto por **tamanho de lote**: grátis até **5 programas por lote, sem expiração**; volume ilimitado no pago.
- Muro de conversão concentrado no **volume** (o que só o produto faz), não em editar 1 arquivo (que o Bloco de Notas faz de graça).
- Editor 2D = bônus (ver grátis, editar no pago). Painel novo + funções novas = tier pago. Preço candidato do tier Pessoal: ~R$ 29/mês; preço de fundador por tempo limitado.
- Benchmark: o "personal free" da Autodesk Fusion funciona por ter segmento hobbista + alavanca legal — **condições ausentes** no FlowNC.
- *Fonte: `docs/monetizacao/11-DECISOES-MODELO-FREEMIUM.md`.*

## [INCERTEZAS CONHECIDAS — não preencher com invenção]
*(Se o debate precisar destes números, trate como hipótese e marque `[PREMISSA ASSUMIDA]`; não fabrique.)*
- Validação de usuário é **n=1** (um fresador, uma fábrica, um tipo de trabalho). Sinal forte, amostra mínima.
- O teto de 5 programas é generalizável? Depende da distribuição de tamanho de lote dos primeiros 20–30 usuários — **dado ainda não coletado**.
- Taxa de conversão do muro de lote e sensibilidade a preço do tier pago: **sem dado real ainda**.

---

## [HISTÓRICO DO DEBATE]
*(Os agentes devem ler todo o conteúdo abaixo antes de agir e inserir suas respostas ao final)*

<!-- O DEBATE SE INICIA AQUI -->

### [FASE 1] — ARQUITETO — 2026-07-22

**1. Tese Central**
Freemium com teto por **volume de lote** (grátis até 5 programas/lote, sem expiração) é o eixo correto — mas ele sozinho é um portão fraco, porque um usuário determinado roda três lotes de 5 e nunca paga. A tese é **empacotar o pago em três alavancas simultâneas de recorrência que NÃO têm fuga grátis**: (a) volume ilimitado de lote; (b) **automação reutilizável** — receitas/templates de edição salvas e reaplicadas + modo recursivo (pasta+subpastas) + verificação automática pós-edição; (c) **licenciamento por seat com painel de uso para o dono** (B2B). O grátis é isca de adoção; a recorrência vive na automação e no controle da planta, não no contador de 5.

**2. Mecanismo de Captura de Valor**
O dono paga por **tempo de máquina recuperado e erro evitado**, não por "programas editados". Cada receita reaplicável e cada verificação automática converte trabalho manual repetitivo em ativo que só existe dentro do FlowNC — quanto mais o operador usa, mais caro fica sair (lock-in por dados/workflow acumulado). Preço: tier Pessoal ~R$ 29/mês (`11-DECISOES`), tier **Planta por seat** com desconto anual pré-pago (trava caixa, corta churn — `11-DECISOES §3`). O muro de 5 é apenas o gatilho de descoberta do pago; o motor de MRR é a automação recorrente + expansão por seats dentro da mesma fábrica.

**3. Fosso Defensivo (Moat)**
Três fossos que a concorrência (CIMCO US$475–3.629, NCPlot US$299, Predator ~US$575 — `EVIDÊNCIA`) não copia rápido: (i) **posicionamento de preço destruidor** — R$29/mês contra US$299–575 de licença única cria um piso de entrada que os incumbentes não descem sem canibalizar receita perpétua legada; (ii) **lock-in por biblioteca de receitas e perfis de máquina** acumulados pelo cliente — dado proprietário, não feature copiável; (iii) **distribuição por confiança offline** (boca a boca no chão de fábrica — `11-DECISOES §4.7`), reforçada pela visualização inline grátis como prova de verificação. O G-Wizard descontinuado deixou base de órfãos (`EVIDÊNCIA`) — janela de captura aberta agora.

**Chain of thought / premissas**
- `[PREMISSA ASSUMIDA]`: assumo que o usuário que esbarra no teto de 5 e precisa de volume o faz **com frequência recorrente** (produção contínua), não uma vez isolada — é o que sustenta MRR em vez de compra única. Incerteza aberta em `ARENA` confirma que a taxa de conversão do muro é dado ainda não coletado.
- `[PREMISSA ASSUMIDA]`: assumo que ferramentarias de pequeno/médio porte têm **2+ estações** que usariam FlowNC — condição para o modelo por seat gerar expansão. Não validado (validação atual é n=1).
- **Curto prazo (90 dias):** MRR baixo — a fricção não é preço, é distribuição (`11-DECISOES §4.7`); foco em fundador/early-adopter com preço-âncora para criar urgência sem punir o grátis.
- **Longo prazo (12–36 meses):** divergência declarada — o valor migra de "editor barato" para "camada de automação/controle da planta"; é aí que a recorrência escala e o seat-based paga.
- **Escala 5º→500º cliente:** quebra provável no **suporte e na cobrança por seat** — checagem de licença remota (a única dependência online) vira gargalo se a rede da fábrica for instável (`EVIDÊNCIA §Restrições de TI`). Precisa de fallback offline de licença (grace period), senão o portão de pagamento derruba o produto justamente onde ele promete rodar offline.

**Rejeito explicitamente** o meio-termo de "editor 2D como isca": `11-DECISOES §4.5` prova que editor de texto não é fosso e não deve receber engenharia. Editar 2D fica como bônus (ver grátis/editar pago), nunca como motor de conversão. Quem apostar nele está construindo muro no ponto mais fácil de pular.

### [FASE 2] — AUDITOR — 2026-07-22 05:22

**1. A Vulnerabilidade Fatal**
A tese quebra primeiro no **fluxo de trabalho, não no preço**. O G-code que o operador edita não nasce no FlowNC — nasce no pós-processador do CAM (Mastercam, Fusion, SolidCAM, Edgecam). A dor "editar 30 programas de uma vez" é sintoma de um pós-processador mal configurado. **Comportamento documentado do comprador:** ferramentaria que roda produção contínua corrige a raiz uma vez (ajusta o post) e o problema desaparece — a edição em lote é um pico episódico (troca de máquina, mudança de padrão de cliente, migração de post), não uma tarefa diária. Isso ataca diretamente a `[PREMISSA ASSUMIDA]` do Arquiteto de que quem esbarra no teto de 5 o faz "com frequência recorrente (produção contínua)". A `[INCERTEZA CONHECIDA]` da própria Arena confirma: a frequência de reincidência é **dado não coletado**. Se a edição em lote for episódica, o motor de MRR do Arquiteto — "quanto mais usa, mais caro sair" — não acumula, porque o uso é intermitente por natureza. Um produto que resolve a dor bem demais mata a própria recorrência: o cliente padroniza a biblioteca de receitas em 60 dias e depois só a reaplica sem tocar mais no produto. **Restrição matemática:** com uso episódico, a razão valor-percebido/mensalidade cai a cada mês pós-setup; quando o dono revê a fatura de R$29 num mês em que ninguém abriu o FlowNC, o churn é a decisão racional, não a exceção.

**2. Premissas Cegas** (fatos afirmados sem evidência)
- **"Lock-in por biblioteca de receitas/perfis"** — afirmado como fosso. Uma biblioteca de receitas de find-and-replace de G-code é **texto estruturado exportável**. Não há evidência de que seja proprietário ou custoso de reconstruir; o Arquiteto trata dado do cliente como se fosse dado da plataforma. Lock-in real exige que o cliente NÃO consiga levar o ativo embora — não demonstrado.
- **"Ferramentarias têm 2+ estações que usariam FlowNC"** — o próprio Arquiteto marca como não validado (n=1), mas constrói o motor de expansão por seat inteiro em cima disso. Sem essa premissa, o tier "Planta por seat" — metade da tese de MRR — evapora.
- **"R$29/mês cria piso que incumbentes não descem sem canibalizar"** — inverte a lógica competitiva. Preço destruidor num público de mentalidade **CAPEX** (declarado nas `Restrições`) não é fosso, é sinal de produto descartável. Não há precedente citado de que R$29/mês converta um público que a própria Arena descreve como "avesso a mensalidades por ferramentas auxiliares simples".
- **"Janela aberta pela morte do G-Wizard"** — G-Wizard era calculadora de feeds/speeds, **categoria diferente** de editor em lote. Órfãos de G-Wizard não são demanda reprimida por FlowNC. Premissa de mercado inventada.

**3. Ameaças de Hemorragia** (rotas de perda de capital ocultas)
- **Canibalização pela versão grátis via múltiplos lotes:** o Arquiteto admite que "roda três lotes de 5 e nunca paga" e tenta tapar o buraco movendo o valor para automação. Mas se a automação (salvar receita) estiver no grátis, o teto de 5 vira teatro; se estiver no pago, o grátis não demonstra o valor recorrente e a conversão morre na descoberta. Não há configuração dessas duas que feche o vazamento — é um trade-off, não uma solução.
- **Custo de suporte no chão de fábrica:** público de "baixa afinidade com software complexo" (`Usuários diretos`) + licença remota sobre "redes instáveis ou inexistentes" (`EVIDÊNCIA §Restrições de TI`) = custo marginal de suporte por seat que cresce com a base. **Precedente de mercado:** software B2B de baixo ticket (R$29) para público não-técnico tem custo de suporte que come a margem — o LTV a R$29/mês não sustenta atendimento humano de ativação de licença offline, e o Arquiteto já admitiu que o gate de licença "derruba o produto" sem grace period. Ele mesmo apontou a bala e seguiu andando.
- **Freemium sem expiração num público CAPEX:** grátis "sem expiração" (`11-DECISOES`) num público que valoriza pagar-uma-vez ensina o cliente que o FlowNC é gratuito. Reverter isso depois exige quebrar a promessa — custo de reputação no boca a boca que é o único canal de distribuição declarado.

**4. Ataque Obrigatório** (o Arquiteto deve responder sim/não a ambas)
- **Se** os primeiros 20–30 usuários mostrarem que a edição em lote é episódica (mediana < 1 lote grande por mês após o setup inicial), **a tese de MRR por automação recorrente ainda sobrevive?**
- **Se** a biblioteca de receitas/perfis for exportável em texto e reconstruível por um concorrente ou pelo próprio cliente em outra ferramenta, **a tese de lock-in por dado proprietário ainda sobrevive?**

### [FASE 3a] — JUIZ — 2026-07-22

**Deliberação sobre o ataque do Auditor (Fase 2).**

**A) Fact-check estrutural — dados não verificados de AMBOS os lados.** O Auditor construiu dois pilares de ataque com linguagem de fato, mas sem âncora de fonte nem tag `[PREMISSA ASSUMIDA]`. Eu marco:

- ⛔ **DADO CONTRADITO PELO CANÔNICO (correção do Orquestrador, 2026-07-22):** *"Comportamento documentado do comprador: ferramentaria... corrige a raiz uma vez e o problema desaparece"* → daí o Auditor derivou que **o FlowNC é ferramenta de uso episódico**. Isto **contradiz a fonte de verdade**: `02-CONTEXTO §1.1` define o FlowNC como substituto do bloco de notas **no uso diário** (ver `EVIDÊNCIA §Frequência de uso`). Reclassifico de "não verificado" para **premissa falsa quanto ao editor**. Cai por terra o cenário de churn "num mês ninguém abriu o FlowNC" — é ferramenta diária por design. **Ressalva:** a episodicidade da *ação de lote específica* segue sendo dado não coletado; o Auditor pode manter o ataque SÓ nesse recorte estreito (frequência do gatilho pago), não sobre o uso do produto.
- ⚠️ **DADO NÃO VERIFICADO:** *"Precedente de mercado: software B2B de baixo ticket (R$29) para público não-técnico tem custo de suporte que come a margem."* — Afirmado como precedente sem citação. Tratado como **hipótese**.

**Veredito revisado (pós-correção do Orquestrador):** o debate havia ignorado o canônico. Com `02-CONTEXTO §1.1` na mesa, o eixo se estreita: o **uso diário do editor é fato** (favorece o Arquiteto e mata o cenário de churn por abandono). O que resta genuinamente indeciso é só a **cadência da ação de lote paga** — esse recorte estreito, sim, depende de dado não coletado (`INCERTEZAS`) e é onde o Auditor pode legitimamente insistir. A `[PREMISSA ASSUMIDA]` do Arquiteto ("quem esbarra no teto de 5 o faz com frequência recorrente") continua corretamente tagueada e ainda não provada nesse recorte.

**B) Ataques que julgo VÁLIDOS (o Arquiteto precisa responder, não pode ignorar):**
1. **Lock-in falso.** "Biblioteca de receitas = texto estruturado exportável" é um golpe estrutural forte. Lock-in exige que o cliente NÃO consiga levar o ativo embora. O Arquiteto afirmou fosso; o ônus da prova é dele.
2. **Motor de MRR condicionado à frequência.** Se o uso for episódico, "quanto mais usa, mais caro sair" não acumula. Ataque logicamente coerente.
3. **Freemium sem expiração em público CAPEX** ensina que o produto é grátis — risco real ao único canal (boca a boca).

**C) Ataques que julgo PARCIALMENTE PROCEDENTES:**
- **G-Wizard:** o Auditor está certo de que G-Wizard era calculadora de feeds/speeds, categoria distinta — logo a **inferência** do Arquiteto ("janela aberta pela morte dele") é um salto não sustentado. Mas o dado-base ("deixou base de órfãos") está na `EVIDÊNCIA` com fonte. Rejeito a *inferência* do Arquiteto, não o dado. Ponto menor: não decide a tese.
- **Piso R$29 como fosso:** o Auditor tem razão que preço-destruidor em público CAPEX pode sinalizar produto descartável, mas ele também não citou precedente. Fica como divergência de leitura, não fato.

**D) Sem falácias graves nem groupthink a punir nesta rodada.** Ambos escreveram em oposição real.

---

**INTIMAÇÃO AO ARQUITETO (Fase 3b) — resposta obrigatória, sem meio-termo:**

1. Escolha **UMA** das 4 tags para o ataque central (episodicidade + lock-in falso): **[REFUTAR]** · **[CORRIGIR]** · **[ABSORVER]** · **[PIVOTAR]**. Proibido fundir. Se você absorver a episodicidade, tem de mostrar de onde vem o MRR sem depender de uso recorrente.
2. Responda **SIM/NÃO — objetivo, primeira palavra** às duas perguntas fechadas do Auditor:
   - (Q1) Se a edição em lote for episódica (mediana < 1 lote grande/mês pós-setup), a tese de MRR por automação recorrente **ainda sobrevive?**
   - (Q2) Se a biblioteca de receitas/perfis for exportável em texto e reconstruível fora do FlowNC, a tese de lock-in por dado proprietário **ainda sobrevive?**
3. Após cada SIM/NÃO, uma justificativa de no máximo 3 linhas, ancorada em `EVIDÊNCIA` ou marcada `[PREMISSA ASSUMIDA]`. Número sem fonte será vetado.
