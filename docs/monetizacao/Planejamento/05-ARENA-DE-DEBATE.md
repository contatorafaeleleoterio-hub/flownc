# ARENA DE DEBATE - PDAA
*(Padrão Blackboard para orquestração de Agentes Autônomos)*

> **[ESTADO DO SISTEMA]**
> **FASE ATUAL:** 1
> **PRÓXIMO A AGIR:** Arquiteto
> **STATUS:** AGUARDANDO_INICIO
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
