# Guia Rápido — Como Executar o Protocolo PDAA

> **PDAA** = **Protocolo de Decisão Adversarial Arbitrada.**
>
> **O que é:** Um debate estruturado entre 3 agentes de IA (Arquiteto, Auditor, Juiz) para tomar decisões estratégicas de alta qualidade. Você atua como Orquestrador — só precisa chamar cada agente na hora certa.

---

## Pré-requisitos

Você precisa de **3 agentes de IA separados, cada um com acesso a arquivo** (ler e escrever), todos apontando para **esta mesma pasta** e cada um com seu System Prompt. Cada agente é uma janela/instância independente — ex.: 3 janelas do **Claude Code**, do **Cursor**, ou de qualquer IDE com IA que edite arquivos locais.

> ⚠️ **Chat web comum não serve.** ChatGPT, Gemini ou claude.ai no navegador **não editam arquivos no seu PC** — e a mecânica deste protocolo (cada agente lê e escreve a Arena e o painel sozinho) depende de acesso a arquivo. Se você só tiver chat web, veja o *Fallback manual* no fim deste guia.

| Agente | Arquivo do Prompt | Papel |
|---|---|---|
| 🏗️ Arquiteto | `02-PROMPT-AGENTE-ARQUITETO.md` | Propõe a solução mais lucrativa |
| 🔴 Auditor | `03-PROMPT-AGENTE-AUDITOR.md` | Ataca e encontra falhas mortais |
| ⚖️ Juiz | `04-PROMPT-AGENTE-JUIZ.md` | Dirige o debate e sintetiza |

**Importante:** Cada agente precisa de acesso de leitura/escrita aos **dois** arquivos: `05-ARENA-DE-DEBATE.md` **e** `06-PAINEL-ACOMPANHAMENTO.html` (ambos nesta pasta) — os prompts mandam atualizar os dois a cada turno.

---

## Passo a Passo

### 1. Preparar a Arena
Abra o arquivo `05-ARENA-DE-DEBATE.md` e preencha a seção `[CONTEXTO DA DECISÃO]` com o seu problema. Os campos obrigatórios são:
- **Produto** — o que é
- **Usuários diretos** — quem usa
- **Decisores econômicos** — quem paga
- **Dor central** — o problema que resolve
- **Objetivo de negócio** — o que "sucesso" significa
- **Restrições conhecidas** — limitações

> 💡 O arquivo já vem pré-preenchido com o contexto do FlowNC. Edite conforme necessário.

---

### 2. Executar o Debate (8 turnos)

Siga esta sequência. Após cada turno, o agente vai editar a Arena e avisar quem chamar a seguir.

```
┌─────────────────────────────────────────────────────┐
│  TURNO   │  QUEM CHAMAR   │   O QUE ACONTECE        │
├─────────────────────────────────────────────────────┤
│    1     │ 🏗️ Arquiteto   │  Escreve a Tese Central  │
│    2     │ 🔴 Auditor     │  Ataca a tese            │
│    3     │ ⚖️ Juiz        │  Julga o ataque          │
│    4     │ 🏗️ Arquiteto   │  Defende a tese          │
│    5     │ ⚖️ Juiz        │  Injeta 3 cenários caos  │
│    6     │ 🏗️ Arquiteto   │  Responde ao caos        │
│    7     │ 🔴 Auditor     │  Responde ao caos        │
│    8     │ ⚖️ Juiz        │  Escreve Dossiê Final    │
└─────────────────────────────────────────────────────┘
```

**O que você diz em cada turno:** Basta ir ao chat do agente indicado e digitar:

```
Sua vez
```

O agente faz todo o resto sozinho (lê a Arena, escreve, atualiza o estado, avisa o próximo).

---

### 3. Ler o Resultado

Quando o Juiz terminar a Fase 5, ele mudará o STATUS da Arena para `FINALIZADA`. Abra `05-ARENA-DE-DEBATE.md` e leia o **Dossiê de Decisão** no final, que contém:

1. **Tese Sobrevivente** — a proposta que resistiu ao debate
2. **Trade-offs** — o que você perde ao adotá-la
3. **Pontos de Ruptura** — onde/quando ela falha
4. **Divergências Residuais** — onde os agentes discordaram
5. **Recomendação Prioritária** — a ação #1 sugerida pelo Juiz

**Você toma a decisão final.**

---

## Mapa Visual do Fluxo

```
  [HUMANO preenche contexto]
           │
           ▼
  ┌─── FASE 1 ───┐
  │  🏗️ Arquiteto │──── Escreve Tese Central
  └───────────────┘
           │
           ▼
  ┌─── FASE 2 ───┐
  │  🔴 Auditor   │──── Ataca a Tese
  └───────────────┘
           │
           ▼
  ┌── FASE 3a ───┐
  │  ⚖️ Juiz     │──── Julga ataque, intima defesa
  └───────────────┘
           │
           ▼
  ┌── FASE 3b ───┐
  │  🏗️ Arquiteto │──── Defende: [REFUTAR] [CORRIGIR]
  └───────────────┘     [ABSORVER] ou [PIVOTAR]
           │
           ▼
  ┌── FASE 4a ───┐
  │  ⚖️ Juiz     │──── Injeta 3 Cenários de Caos
  └───────────────┘
           │
           ▼
  ┌── FASE 4b ───┐
  │  🏗️ Arquiteto │──── Resposta curta ao caos
  └───────────────┘
           │
           ▼
  ┌── FASE 4c ───┐
  │  🔴 Auditor   │──── Resposta curta ao caos
  └───────────────┘
           │
           ▼
  ┌─── FASE 5 ───┐
  │  ⚖️ Juiz     │──── Dossiê Final + Recomendação
  └───────────────┘
           │
           ▼
  [HUMANO lê e decide]
```

---

## Regras de Segurança (Automáticas)

Estas regras já estão embutidas nos prompts — você não precisa fazer nada:

| Proteção | O que faz |
|---|---|
| **Anti-Deadlock** | Fases decompostas em sub-fases (3a/3b, 4a/4b/4c) — cada turno tem 1 único dono |
| **Anti-Loop** | Máximo 2 idas-e-voltas por fase. Se travar, o Juiz registra impasse e avança |
| **Anti-Alucinação** | Juiz marca dados sem fonte como "⚠️ DADO NÃO VERIFICADO" |
| **Anti-Polidez** | Todos proibidos de elogiar ou concordar superficialmente |
| **Anti-Ceticismo Vazio** | Auditor obrigado a fornecer evidência para cada ataque |
| **Limite de Tamanho** | 800 palavras/turno; teto de ~7.000 palavras na Arena (se aproximar, o Juiz condensa fases antigas em resumos de 3 linhas) |
| **Validação de Integridade** | Agentes verificam cabeçalho antes de escrever |

---

## Dicas Práticas

1. **Primeira vez?** Faça um teste com uma pergunta simples antes de usar para decisões críticas.
2. **Múltiplos debates?** Faça uma cópia do `05-ARENA-DE-DEBATE.md` para cada debate novo.
3. **O agente não agiu?** Verifique se ele tem acesso de leitura/escrita ao arquivo da Arena.
4. **Quer mais rodadas?** O Juiz pode mandar o Arquiteto refazer a defesa (até 2x por fase).
5. **Qual modelo usar?** Um modelo forte **rodando num agente com acesso a arquivo** (ex.: Claude Opus/Sonnet no Claude Code ou Cursor; GPT-4o/Gemini Pro via um agente equivalente que edite arquivos). O que importa é o agente saber ler/escrever arquivo local — a UI web pura desses modelos **não serve**. Modelos menores têm mais chance de quebrar o formato. **Dica de qualidade:** use para o **Juiz um modelo diferente** do Arquiteto/Auditor — reduz o viés do juiz "torcer" pela própria tese (ver `07-VALIDACAO-E-FONTES.md`).

---

## Fallback manual (se você só tiver chat web)

Se não der pra rodar agentes com acesso a arquivo, dá pra fazer no braço — mais frágil e trabalhoso:

1. Você mesmo cola o conteúdo atual de `05-ARENA-DE-DEBATE.md` no chat do agente da vez.
2. O agente devolve o texto do turno **no próprio chat** (ele não edita arquivo).
3. Você cola a resposta de volta na Arena e atualiza o cabeçalho `[ESTADO DO SISTEMA]` e o painel na mão.
4. Repete para o próximo agente.

Neste modo, as proteções anti-alucinação e a atualização do painel dependem inteiramente de você — por isso o modo com acesso a arquivo é o recomendado.

---

## Localização dos Arquivos

```
c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\monetizacao\Planejamento\
├── 00-GUIA-RAPIDO.md                  ← Este guia
├── 01-PROTOCOLO-MULTIAGENTE-V2.md     ← Documentação técnica do protocolo
├── 02-PROMPT-AGENTE-ARQUITETO.md      ← System Prompt do Arquiteto
├── 03-PROMPT-AGENTE-AUDITOR.md        ← System Prompt do Auditor
├── 04-PROMPT-AGENTE-JUIZ.md           ← System Prompt do Juiz
├── 05-ARENA-DE-DEBATE.md              ← A Arena (arquivo central do debate)
└── 06-PAINEL-ACOMPANHAMENTO.html      ← ★ Dashboard visual (abra no navegador)
```
