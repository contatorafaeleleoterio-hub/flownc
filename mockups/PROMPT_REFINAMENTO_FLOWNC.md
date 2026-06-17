# Prompt para Refinamento — FlowNC Redesign da Tela de Lote

Cole este prompt no Claude Code para dar continuidade ao refinamento do plano de redesign.

---

```
Estou refinando a proposta de redesign da interface do FlowNC — um editor de lotes de código G-code para máquinas CNC (aplicação desktop em PySide6/Qt). Preciso da sua ajuda para refinar o plano antes da implementação do mockup HTML.

## Contexto do Projeto

O FlowNC é um software industrial que permite aos operadores de chão de fábrica editar programas CNC em lote. A interface atual tem 4 views navegáveis por uma barra lateral (rail):
- **Lote** — compositor de regras + lista de programas + lote de edições
- **Editor** — editor de texto com localizar/substituir para arquivos individuais
- **Códigos** — biblioteca de códigos G/M cadastrados
- **Histórico** — registro de publicações anteriores

## Arquivos de Referência (leia todos antes de responder)

1. **Mockup aprovado (referência principal — DESIGN SYSTEM CORRETO):**
   `mockups/painel_final_aprovado.html`
   - Tema claro, paleta "Precisão Laranja", fontes IBM Plex Sans/Mono
   - 4 views completas e funcionais com JavaScript interativo
   - Rail lateral com 4 lugares fixos (84px)
   - Compositor com 3 abas: Trocar Código / Inserir Bloco / Renomear
   - Sistema de conferência real com varredura de ocorrências
   - Design system com tokens em :root (espaçamento, tipografia, cores, componentes)

2. **Mockup de proposta UX (conceito de fluxo — DESIGN ERRADO):**
   `mockups/novo_lote_UX.html`
   - Tema dark (ERRADO — deve ser claro)
   - Removeu o rail lateral (ERRADO — deve manter)
   - Fontes Outfit/Space Grotesk (ERRADO — deve ser IBM Plex)
   - MAS tem boas ideias de UX: stepper guiado, separação Pasta/Lote com splitter, duplo clique

3. **Paleta de cores oficial:**
   `docs/PALETA_PRECISAO_LARANJA.md`

4. **Design system e tokens:**
   `mockups/PROMPT-CLAUDE-DESIGN.md`

5. **Análise UX da sessão anterior:**
   `docs/analise_ux_lote.md`

6. **Handoff da sessão anterior:**
   `HANDOFF.md`

7. **Proposta de redesign (documento a refinar):**
   Está salvo na área de trabalho como `FlowNC_Proposta_Redesign_Lote.md`

## Problema que Estamos Resolvendo

Os usuários ficam perdidos durante a utilização do sistema. A experiência atual não orienta claramente quais ações devem ser executadas nem em qual sequência. O fluxo de trabalho do operador é:

1. Recebe demanda para alterar vários programas CNC
2. Analisa quais alterações são necessárias
3. Configura as edições (trocar código, inserir bloco, renomear)
4. Seleciona os programas que receberão as alterações
5. Revisa as configurações
6. Executa/publica as edições
7. Repete para outros tipos de edição

A interface deve comunicar esse fluxo de forma clara e orientar visualmente o usuário.

## Proposta Atual (resumo das mudanças)

1. **Menu lateral retrátil (drawer)** — o rail de navegação ganha comportamento de gaveta estilo Claude, podendo ser recolhido (56px, só ícones) ou expandido (~240px, overlay sobre o conteúdo)

2. **Layout da view Lote reorganizado:**
   - Coluna esquerda (~45%): Compositor de regras + Receita do Lote
   - Coluna direita (~55%): Pasta de Origem (superior) + Lote Ativo (inferior), divididas por splitter redimensionável

3. **Stepper visual** integrado dentro da view Lote (não no header global)

4. **Tema claro** usando 100% dos tokens do design system aprovado

5. **Todas as funcionalidades do painel aprovado preservadas**

## 5 Perguntas Abertas (preciso de ajuda para decidir)

**Q1 — Comportamento do drawer:**
Quando o menu lateral é recolhido, o conteúdo deve se expandir para ocupar o espaço liberado (push), ou o menu deve abrir como overlay sobre o conteúdo? O Claude usa overlay. O VS Code usa push. Qual é melhor para uma app desktop industrial?

**Q2 — Stepper no header vs. na view:**
(A) No cabeçalho global (visível em todas as views)
(B) Dentro da view Lote como banner abaixo do título
Minha recomendação é (B), mas preciso validar.

**Q3 — Rail recolhido (tamanho):**
(A) 56px — apenas ícones (minimalista)
(B) 84px — ícones + labels curtos (como está hoje)
Minha recomendação é (A) para maximizar área de trabalho.

**Q4 — Painel direito na Etapa 1:**
(A) Empty state grande dizendo "Configure suas edições primeiro"
(B) Já mostra a lista de arquivos para o operador se familiarizar
Minha recomendação é (B).

**Q5 — Escopo do mockup:**
O novo mockup deve implementar apenas a view Lote redesenhada, ou todas as 4 views (Lote + Editor + Códigos + Histórico)? O mockup anterior só tratou do Lote.

## O que Preciso de Você

1. **Leia todos os arquivos de referência** listados acima para entender o estado atual
2. **Analise a proposta** no `FlowNC_Proposta_Redesign_Lote.md`
3. **Responda as 5 perguntas** com justificativa baseada em boas práticas de UX para software industrial/desktop
4. **Proponha melhorias** que eu não tenha considerado
5. **Identifique riscos ou problemas** na proposta
6. **Refine o documento** de proposta com as decisões tomadas

Importante:
- O público-alvo são operadores de chão de fábrica (perfil técnico, não designers)
- A aplicação roda em desktop (Windows), telas de 1280px a 1920px
- O sistema final será implementado em PySide6/Qt (o mockup HTML é protótipo)
- A paleta de cores e design system NÃO podem mudar — são aprovados
- O rail/menu lateral DEVE existir (é requisito)
- O tema DEVE ser claro (sem dark mode neste momento)
```
