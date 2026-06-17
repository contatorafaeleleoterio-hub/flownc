# PEPMLS v3.0 — Protocolo de Estruturação para Planejamento de Monetização e Lançamento de Software

## Metadados
- **Versão:** 3.0
- **Tipo:** protocolo de análise estratégica genérico — instrução para gerar um panorama macro de monetização e lançamento aplicável a qualquer software.
- **Quando usar:** sistema funcional, validado e testado; objetivo é planejar a passagem de "produto funcional" para "produto comercializável".
- **Independência:** este protocolo **não é vinculado a nenhum produto específico**. Deve ser instanciado com as variáveis do projeto na Etapa 0 (Contexto).
- **Última revisão:** 2026-06-15

---

## Finalidade

Produzir uma **visão estratégica e conceitual** do caminho entre um software pronto e sua disponibilização comercial — para entender o fluxo geral **antes** de decidir detalhes técnicos e implementar. Ao final, o leitor compreende o fluxo macro completo para transformar um sistema funcional em produto que gera receita.

## Escopo

Aplica-se a **qualquer formato de entrega**:

| Formato | Exemplos |
|---|---|
| Web (SaaS) | Aplicação acessada por navegador |
| Desktop / Instalável | Executável Windows, macOS, Linux |
| Mobile | App iOS / Android |
| API / Serviço | Endpoint consumido por outros sistemas |
| Extensão / Plugin | Extensão de navegador, plugin de IDE |
| CLI / Ferramenta de linha de comando | Utilitário de terminal |
| Híbrido | Desktop com componentes em nuvem |

E a **qualquer modelo de receita**: assinatura recorrente, licença vitalícia, freemium, pay-per-use, baseado em créditos, marketplace, híbrido ou combinações.

---

## Princípios (diretrizes gerais)

A análise deve:

1. **Manter foco estratégico e conceitual** — panorama macro, não manual técnico.
2. **Apresentar apenas etapas essenciais** — completude na cobertura, não no detalhe.
3. **Nomear capacidades e decisões, nunca ferramentas, código ou configuração** — o protocolo é agnóstico a tecnologias.
4. **Permanecer neutro a tecnologias** — pode citar categorias de solução e, no máximo, um exemplo ilustrativo entre parênteses.
5. **Declarar explicitamente as suposições** quando um input faltar.
6. **Priorizar velocidade de monetização (time-to-revenue)** como critério de decisão quando houver caminhos equivalentes.

## Critérios de priorização

Recomendar, preferencialmente:

- ✅ Custo zero ou mínimo; planos gratuitos de serviços; sem investimento inicial pesado
- ✅ Soluções amplamente adotadas, documentadas e sustentáveis
- ✅ Baixo lock-in / alta reversibilidade — fácil trocar depois
- ✅ Arquitetura fácil de evoluir (começar simples, escalar depois)
- ✅ **Merchant of Record** quando viável (terceiro assume venda, imposto e compliance)
- ✅ **Sem exigir domínio próprio** no início — uso de subdomínios/serviços de terceiros é aceitável
- ✅ Self-service e baixo toque operacional (especialmente para indie/solo dev)

---

## Estrutura obrigatória da análise

### Etapa 0 — Contexto e entradas (variáveis do projeto)

Antes de tudo, fixar as **variáveis de instância** do protocolo:

| Variável | Descrição | Exemplo |
|---|---|---|
| **Tipo/formato do produto** | Web, desktop, mobile, API, CLI, plugin, híbrido | Desktop + cloud sync |
| **Público-alvo** | Quem usa e quem paga (podem ser diferentes) | Usuário: dev; Comprador: CTO |
| **Problema resolvido** | A dor específica que o produto endereça | Automatizar deploy |
| **Modelo de receita pretendido** | Assinatura, vitalícia, freemium, uso, créditos, híbrido | Freemium + assinatura |
| **Região fiscal / idioma** | País de operação e idioma do cliente | Brasil / PT-BR |
| **Estágio do produto** | MVP, beta, v1 estável, maduro | v1 estável |
| **Tamanho da equipe** | Solo/indie, pequena equipe, empresa | Solo dev |
| **Possui audiência prévia?** | Sim/Não — impacta a janela de lançamento | Não |
| **O produto usa IA/LLM?** | Sim/Não — impacta modelo de pricing e custos variáveis | Sim (API OpenAI) |

> **Regra:** se algum item faltar, **assumir o cenário mais comum e declarar a suposição**.

---

### Etapa 1 — Validação de disposição a pagar (willingness-to-pay)

Em nível conceitual, confirmar que **existe quem pague** antes de montar a infraestrutura de cobrança:

- **Sinais de demanda:** busca ativa pelo problema (volume de pesquisa, perguntas em fóruns, comunidades); existência de soluções pagas no mercado; tentativas manuais/gambiarras que o público usa hoje.
- **Análise de alternativas:** o que o público usa atualmente (concorrentes diretos, substitutos, soluções internas, "fazer nada"). Quanto pagam por essas alternativas.
- **Faixa de preço aceitável:** pesquisa com potenciais clientes, benchmark de concorrentes, ou teste direto (cobrar barato desde o início como validação).
- **Validação mínima:** pode ser qualquer uma — pesquisa de intenção, lista de espera com compromisso, beta com conversão para pago, ou "cobrar desde o dia 1 e ver se alguém paga".

> **Objetivo:** evitar construir infraestrutura de venda para produto que ninguém compra.

---

### Etapa 2 — Posicionamento e precificação

Definir, em alto nível:

#### 2.1 — Proposta de valor
Uma frase que comunica: **para quem é, o que faz, e por que é melhor que a alternativa**. Formato: *"O [categoria] que [benefício único] para [público]."*

#### 2.2 — Modelo de receita

| Modelo | Quando usar | Considerações |
|---|---|---|
| **Assinatura (recorrente)** | Valor entregue continuamente; produto evolui | Receita previsível; exige retenção constante |
| **Licença vitalícia** | Mercado conservador; produto estável | Receita pontual; manutenção paga à parte |
| **Freemium** | Alto volume; efeito de rede; produto viral | Reduz CAC; risco de "free riders" |
| **Pay-per-use / Consumo** | APIs, infra, ferramentas de processamento | Alinha receita ao valor; difícil prever receita |
| **Baseado em créditos** | Produtos com IA/LLM (custo variável) | Protege margem contra custos de inferência |
| **Marketplace / Taxa de transação** | Plataformas que conectam partes | Escala com GMV; exige massa crítica |
| **Híbrido** | Maioria dos casos modernos | Base fixa + componente variável (uso/créditos/add-ons) |

#### 2.3 — Métrica de valor
A **unidade pela qual o cliente percebe ganho** — é o que escala o preço. Exemplos: por usuário/posto, por projeto, por volume processado, por funcionalidade desbloqueada, por tempo de uso.

> **Regra:** a métrica deve crescer junto com o valor que o cliente extrai do produto.

#### 2.4 — Estrutura de planos (Good-Better-Best)

Padrão recomendado de **3 níveis** (no máximo 4):

| Nível | Propósito | Estratégia |
|---|---|---|
| **Free / Trial** | Adquirir usuários, demonstrar valor | Limite de uso ou tempo; sem cartão de crédito |
| **Essencial (Good)** | Converter; preço de entrada acessível | Funcionalidades core; limite confortável |
| **Pro (Better)** | Capturar valor de power users | Limites expandidos; recursos avançados |
| **Enterprise/Team (Best)** | Ticket alto; personalização | Multi-usuário, suporte prioritário, SLA |

> **Decisão Freemium × Trial gratuito:**
> - **Freemium:** produtos de alto volume, efeito de rede, ou que precisam de distribuição viral.
> - **Trial por tempo (7–30 dias):** produtos que precisam de tempo para demonstrar valor, ou cujo custo marginal por usuário free é alto.

#### 2.5 — Precificação com IA (se aplicável)
Se o produto consome APIs de IA/LLM com custo variável:
- Implementar **sistema de créditos** ou **pricing baseado em uso** para proteger margem bruta.
- Definir limite de uso no plano free (evitar abuso).
- Considerar markup de 3–5× sobre custo de inferência como margem saudável.

---

### Etapa 3 — Distribuição e empacotamento do produto

Conceitualmente: como o produto chega ao usuário final.

#### Por formato de produto:

| Formato | Empacotamento | Distribuição |
|---|---|---|
| **Web/SaaS** | Nenhum (acesso por URL) | Link direto, marketplace de apps |
| **Desktop** | Instalador assinado digitalmente | Site próprio, loja de apps (MS Store, Mac App Store) |
| **Mobile** | Pacote assinado (APK/IPA) | App Store, Google Play |
| **API** | Documentação + chave de acesso | Portal de desenvolvedores |
| **CLI** | Pacote de gerenciador (brew, npm, pip) | Registros de pacotes |
| **Plugin/Extensão** | Arquivo de extensão | Marketplace do host (VS Code, Chrome, etc.) |

#### Considerações gerais:
- **Assinatura de código** (code signing): crítico para desktop e mobile — evita bloqueio por antivírus/SmartScreen/Gatekeeper.
- **Auto-atualização:** mecanismo para o produto se atualizar sem intervenção manual.
- **Versionamento:** estratégia de releases (SemVer, rolling, LTS).

---

### Etapa 4 — Hospedagem e infraestrutura

Visão geral, **bifurcada por formato**:

#### Produto Web/SaaS:
- Onde roda o serviço (computação).
- Onde ficam os dados (armazenamento/banco).
- Priorizar **planos gratuitos** de provedores de nuvem para início.
- CDN para assets estáticos e landing page.

#### Produto Desktop/Mobile/CLI:
- Infraestrutura mínima: servidor de **download** + **licença/ativação** + **atualização**.
- O produto roda no hardware do usuário — hospedagem se resume a distribuição e controle de acesso.

#### Produto com IA/LLM:
- Considerar custos variáveis de inferência (GPU, API de terceiros).
- Proxy/cache para otimizar chamadas recorrentes.
- Rate limiting para proteger custos.

> **Princípio:** aproveitar recursos já disponíveis e serviços gratuitos sempre que possível. Começar com o mínimo e escalar conforme a receita justifique.

---

### Etapa 5 — Cobrança e monetização

Em alto nível, o **fluxo básico de cobrança**:

```
Usuário escolhe plano → Fornece pagamento → Sistema processa → Acesso liberado/atualizado
```

#### 5.1 — Gateway de pagamento vs. Merchant of Record (MoR)

| Aspecto | Gateway (direto) | Merchant of Record |
|---|---|---|
| **Quem é o vendedor legal** | Você | O MoR (vende em seu nome) |
| **Imposto/compliance** | Sua responsabilidade | MoR assume |
| **Custo por transação** | ~2–3% | ~5–8% |
| **Esforço operacional** | Alto (fiscal, jurídico, fraude) | Baixo (tudo delegado) |
| **Melhor para** | Operação local, equipe fiscal própria | Solo/indie, expansão global rápida |

> **Recomendação para indie/solo dev:** começar com **MoR** (caminho mais rápido, menos burocracia). Migrar para gateway direto quando o volume justificar a economia.

#### 5.2 — Métodos de pagamento por região
Adaptar ao mercado-alvo: cartão de crédito (global), Pix/boleto (Brasil), SEPA (Europa), ACH (EUA), wallets locais. **Pix é decisivo no Brasil.**

#### 5.3 — Modelos de cobrança

| Modelo | Como funciona | Quando usar |
|---|---|---|
| **Assinatura recorrente** | Cobrança automática mensal/anual | Valor contínuo; produto evolui |
| **Cobrança única (vitalícia)** | Pagamento único + manutenção anual opcional (~20%) | Mercado conservador; produto estável |
| **Baseado em uso** | Cobrado conforme consumo real | APIs, processamento, IA |
| **Créditos pré-pagos** | Usuário compra pacote e consome | IA/LLM (custo variável) |
| **Upgrade/add-on** | Cobrança separada por funcionalidades extras | Expansão de receita em base existente |

---

### Etapa 6 — Proteção, licenciamento e controle de acesso

Relacionar as **capacidades** normalmente necessárias para operar comercialmente:

#### 6.1 — Autenticação e identidade
- Quando necessário: **sempre** para SaaS/web e assinaturas; **opcional** para desktop com licença offline.
- Single Sign-On (SSO) para planos enterprise.

#### 6.2 — Licenciamento e ativação

| Tipo | Descrição | Melhor para |
|---|---|---|
| **Chave de licença (node-locked)** | Vinculada a uma máquina/dispositivo | Desktop, single-user |
| **Licença flutuante** | N licenças para M máquinas | Equipes, multi-posto |
| **Baseado em conta** | Login libera acesso | SaaS, web, mobile |
| **Token/API key** | Chave de acesso programático | APIs, serviços |

- **Trial:** período gratuito (7–30 dias) com funcionalidade completa ou limitada.
- **Carência offline:** se o público opera sem internet (ex.: chão de fábrica, campo), permitir período de uso offline.

#### 6.3 — Proteção contra uso indevido
Proporcional ao valor do produto — quanto maior o ticket, maior a proteção necessária:
- **Baixo valor:** limite suave (rate limiting, watermark, funcionalidade reduzida).
- **Alto valor:** verificação de licença, ofuscação, hardware binding, telemetria de uso.

> **Princípio:** proteção excessiva que prejudica o usuário legítimo é pior que pirataria moderada.

#### 6.4 — Entitlements (controle de funcionalidades por plano)
- Separar a lógica de "quem pode fazer o quê" do código principal do produto.
- Feature flags / gates por plano: funcionalidade X só para Pro, limite de Y para Free.

---

### Etapa 7 — Gestão de usuários e contas

#### Quando uma área de login/conta é necessária:

| Cenário | Login necessário? |
|---|---|
| SaaS / Web | Sim (quase sempre) |
| Assinatura recorrente | Sim |
| Desktop + licença vitalícia | Geralmente não (chave de ativação basta) |
| API / serviço | Sim (via API key + dashboard) |
| Mobile com in-app purchase | Gerenciado pela loja (Apple/Google) |

#### Capacidades do portal do cliente:
- Ver/alterar plano e pagamento.
- Gerenciar licenças/dispositivos.
- Acessar histórico de faturas.
- Solicitar suporte.
- Cancelar / reativar.

> **Recomendação:** usar solução de autenticação gerenciada (auth-as-a-service) em vez de construir do zero.

---

### Etapa 8 — Jurídico e fiscal

Panorama, sem aprofundar:

#### 8.1 — Formalização
- **Brasil:** MEI (até o limite de faturamento) ou ME/CNPJ para emitir nota e receber legalmente.
- **Global:** varia por país; MoR simplifica drasticamente pois assume a responsabilidade fiscal.

#### 8.2 — Emissão de nota fiscal
- **Própria:** via integração com serviço de emissão de NF-e/NFS-e.
- **Delegada:** Merchant of Record emite em seu nome.

#### 8.3 — Documentos mínimos obrigatórios ao cliente
- Termos de Uso / EULA (End User License Agreement).
- Política de Privacidade (obrigatória — LGPD/GDPR).
- Política de Reembolso (prazo, condições).
- Política de Cookies (se web).

#### 8.4 — Conformidade de dados
- **Brasil:** LGPD.
- **Europa:** GDPR.
- **Global:** minimizar coleta de dados; criptografia em trânsito e em repouso; consentimento explícito.

> **Princípio:** se você usa MoR, a maior parte da conformidade fiscal é assumida pelo MoR. Documentos ao cliente continuam sendo sua responsabilidade.

---

### Etapa 9 — Aquisição e lançamento (go-to-market)

#### 9.1 — Os 4 pilares do GTM

| Pilar | Pergunta que responde |
|---|---|
| **Público-alvo** | Para quem estou vendendo? |
| **Proposta de valor** | Por que deveriam comprar? |
| **Preço** | Quanto e como cobrar? |
| **Canais de distribuição** | Onde vão descobrir o produto? |

#### 9.2 — Canais de aquisição (ordenados por custo e velocidade)

| Canal | Custo | Velocidade | Melhor para |
|---|---|---|---|
| **Comunidades do nicho** (fóruns, Discord, Slack, grupos) | Zero | Rápido | Qualquer produto técnico |
| **"Dark social"** (conversas privadas, indicações) | Zero | Médio | Produtos que resolvem dor real |
| **SEO / Conteúdo** (blog, YouTube, tutorial) | Baixo | Lento (3–6 meses) | Produto com demanda de busca |
| **AEO** (otimização para respostas de IA) | Baixo | Médio | Produtos técnicos em 2025+ |
| **Vitrines de lançamento** (Product Hunt, Hacker News, etc.) | Zero | Pico pontual | V1, primeiros 1000 usuários |
| **Parcerias / Revendas** | Comissão | Médio | B2B, mercado conservador |
| **Ads pagos** (Google, Meta, LinkedIn) | Alto | Rápido | Validação rápida com budget |
| **Marketplace de apps** (App Store, VS Code, etc.) | Taxa da loja | Médio | Produtos que se encaixam |

#### 9.3 — Estratégia PLG (Product-Led Growth)
Para produtos que permitem self-service:
- **Reduzir o Time-to-Value (TTV):** o usuário deve atingir o "momento Aha!" em < 5 minutos.
- **Onboarding sem fricção:** sem exigir cartão no trial; setup mínimo; tour contextual.
- **Flywheel de distribuição:** o uso do produto gera exposição (saída pública, convites, integrações).

#### 9.4 — Janela de lançamento

| Cenário | Tempo estimado |
|---|---|
| Já tem audiência (lista de e-mail, comunidade) | ~30 dias |
| Primeiro lançamento, sem audiência | ~60–90 dias |
| Produto complexo / enterprise | ~90–120 dias |

#### 9.5 — Fases do lançamento

| Fase | Objetivo |
|---|---|
| **Fase 0 — Beta / Early Access** | Coletar feedback, depoimentos, lista de e-mail; validar dor e preço |
| **Fase 1 — Lançamento** | Produto comercializável: empacotamento + licença + cobrança + landing + planos |
| **Fase 2 — Escala** | Novos canais, revendas, planos team/enterprise, expansão geográfica |
| **Fase 3 — Expansão de receita** | Upsell, add-ons, integrações pagas, planos premium |

---

### Etapa 10 — Métricas e pós-venda

#### 10.1 — Métricas essenciais

| Métrica | O que mede | Por que importa |
|---|---|---|
| **Conversão (visitor → trial → paid)** | Eficácia do funil | Se o funil está funcionando |
| **MRR / ARR** | Receita recorrente mensal/anual | Saúde financeira |
| **Churn rate** | % de clientes que cancelam por período | Sustentabilidade da receita |
| **NRR (Net Revenue Retention)** | Receita retida + expansão - churn | Se a base de clientes cresce em receita |
| **CAC (Custo de Aquisição)** | Quanto custa adquirir 1 cliente | Eficiência do marketing |
| **LTV (Lifetime Value)** | Receita total esperada por cliente | Relação com CAC (LTV > 3× CAC = saudável) |
| **TTV (Time to Value)** | Tempo até o "Aha!" moment | Eficácia do onboarding |
| **NPS** | Satisfação / recomendação | Potencial de crescimento orgânico |

#### 10.2 — Operação contínua
- **Suporte:** canal de atendimento (e-mail, chat, base de conhecimento/FAQ).
- **Atualizações:** cadência previsível de releases (mensal, trimestral).
- **Retenção:** comunicação proativa, novidades, educação de uso.
- **Feedback loop:** coletar input dos clientes e priorizar roadmap.

---

### Etapa 11 — Gestão de custos e margem

#### 11.1 — Custos típicos de operação

| Categoria | Exemplos | Frequência |
|---|---|---|
| **Infraestrutura** | Hosting, CDN, banco de dados | Mensal |
| **Pagamentos** | Taxa por transação (2–8%) | Por venda |
| **Licenças/certificados** | Code signing, domínio, SSL | Anual |
| **Ferramentas** | Monitoramento, analytics, e-mail marketing | Mensal |
| **IA/LLM** (se aplicável) | Custo de inferência por chamada | Por uso |
| **Jurídico** | Registro de marca, termos, contabilidade | Eventual |

#### 11.2 — Proteção de margem
- **Meta de margem bruta:** > 70% para SaaS; > 60% para produtos com custo variável (IA).
- Se o produto usa IA: markup de 3–5× sobre custo de inferência.
- Monitorar unit economics mensalmente: receita por cliente − custo de servir esse cliente.

---

### Etapa 12 — Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Ninguém paga | Validar disposição a pagar antes de investir (Etapa 1); preço baixo para teste |
| Pirataria / uso indevido | Preço acessível + valor em cloud + proteção proporcional ao ticket |
| Mercado anti-assinatura | Oferecer opção vitalícia + manutenção |
| Custos de IA descontrolados | Pricing por créditos/uso + rate limiting + cache |
| Dependência de um único canal | Diversificar canais desde a Fase 2 |
| Churn alto | Foco em TTV + onboarding + feedback loop + comunicação proativa |
| Compliance / fiscal | MoR para simplificar; LGPD/GDPR desde o início |
| Falso-positivo de antivírus (desktop) | Certificado de assinatura de código |
| Burnout do solo dev | Automatizar suporte (FAQ, chatbot); priorizar ruthlessly |

---

### Etapa 13 — Fluxo geral (síntese)

Encadeamento lógico completo — como o produto pronto vira receita:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    FLUXO: PRODUTO → RECEITA                                │
│                                                                             │
│  [0] Contexto    Fixar variáveis do projeto                                │
│       ↓                                                                     │
│  [1] Validar     Confirmar que alguém pagaria                              │
│       ↓                                                                     │
│  [2] Precificar  Posicionar, escolher modelo, definir planos               │
│       ↓                                                                     │
│  [3] Empacotar   Preparar o produto para distribuição                      │
│       ↓                                                                     │
│  [4] Hospedar    Infraestrutura mínima necessária                          │
│       ↓                                                                     │
│  [5] Cobrar      Processar pagamentos e liberar acesso                     │
│       ↓                                                                     │
│  [6] Proteger    Licença, controle de acesso, entitlements                 │
│       ↓                                                                     │
│  [7] Contas      Portal do cliente (se aplicável)                          │
│       ↓                                                                     │
│  [8] Regularizar Jurídico, fiscal, compliance                              │
│       ↓                                                                     │
│  [9] Lançar      GTM, canais, PLG, fases de lançamento                     │
│       ↓                                                                     │
│  [10] Medir      Métricas, suporte, retenção, feedback                     │
│       ↓                                                                     │
│  [11] Margem     Custos, unit economics, proteção de margem                │
│       ↓                                                                     │
│  [12] Riscos     Identificar e mitigar riscos do negócio                   │
│       ↓                                                                     │
│  [13] Síntese    Este fluxo — visão integrada                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Restrições

A resposta gerada a partir deste protocolo **não deve conter**:
- ❌ Código-fonte ou snippets de implementação
- ❌ Configuração detalhada de ferramentas
- ❌ Documentação técnica aprofundada
- ❌ Decisão fechada de arquitetura
- ❌ Prescrição de ferramenta única (apenas categorias e, no máximo, um exemplo ilustrativo)

A resposta **pode** conter:
- ✅ Categorias de solução com exemplo entre parênteses
- ✅ Tabelas comparativas de abordagens
- ✅ Recomendações justificadas por critério declarado
- ✅ Suposições explicitamente marcadas

## Formato de saída

- Conciso e econômico em tokens.
- Etapas numeradas na ordem acima (0–13).
- Linguagem clara e objetiva.
- Foco no panorama geral — completude na **cobertura**, não no detalhe.
- Suposições declaradas no início (Etapa 0).
- Tabelas para comparações e decisões.

---

## Checklist de aplicação do protocolo

Ao instanciar este protocolo para um projeto específico, verificar:

- [ ] Todas as variáveis da Etapa 0 foram preenchidas ou declaradas como suposição
- [ ] O modelo de receita foi escolhido com justificativa
- [ ] A métrica de valor foi definida e cresce com o valor percebido
- [ ] A estrutura de planos segue Good-Better-Best (máximo 4 níveis)
- [ ] O canal de distribuição é compatível com o formato do produto
- [ ] A decisão Gateway vs. MoR foi tomada com critério de custo × complexidade
- [ ] Os métodos de pagamento cobrem a região-alvo
- [ ] Os documentos jurídicos mínimos estão na lista
- [ ] Os canais de aquisição estão ordenados por custo e velocidade
- [ ] As métricas essenciais estão definidas
- [ ] Os custos de operação foram mapeados
- [ ] Os riscos foram identificados com mitigação
- [ ] Se usa IA: pricing protege a margem contra custos variáveis

---

## Fontes e práticas validadas

### Monetização e pricing
- Maxio — Guide to SaaS pricing models & best practices
- Paddle — How to evaluate a Merchant of Record
- Freemius — Best Merchant of Record for software developers
- OpenView — Usage-based pricing playbook

### Lançamento e GTM
- Built This Week — Product launch checklist
- Product-Led Alliance — PLG onboarding framework
- Aakash Gupta — Growth frameworks for indie developers

### Fiscal e jurídico (Brasil)
- Hotmart — MEI para vender produtos digitais
- eNotas — Nota fiscal para venda de produtos digitais

### Tendências 2025–2026
- Hybrid pricing models (base + usage/credits) como padrão dominante
- AI-native pricing: créditos/uso para proteger margem contra custos de LLM
- Dark social como canal de aquisição para produtos técnicos (52% da descoberta)
- AEO (AI Engine Optimization) como evolução do SEO
- Product-Led Growth como padrão para self-service SaaS

---

> **Nota de versionamento:** este protocolo (v3.0) é uma evolução genérica do PEPMLS v2.0 (originalmente criado para um projeto específico). Deve ser tratado como framework reutilizável, instanciável para qualquer software.
