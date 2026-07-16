# Plano — Protocolo de Criação de Página de Vendas (SaaS/B2B) para Agentes

## Contexto

Rafael tem um material extenso sobre landing pages (guia de 16 seções, manual mestre de 92 capítulos, capítulo 1, validação crítica e prompt inicial), mas todo escrito **para humanos lerem** e **amarrado a "SaaS industrial"**. Ele quer o oposto: um **protocolo de execução** que ele entrega a um agente e diz "faz uma página de vendas", e o agente lê, segue os passos, pergunta só o necessário e produz a página — de forma fluida e reaproveitável em vários projetos SaaS/B2B.

Requisitos definidos com ele:
- **Entrega deste trabalho:** apenas o *protocolo* (documento). Não gerar página agora.
- **Abrangência:** SaaS/B2B generalizado (remover a amarração "industrial"; servir qualquer SaaS/B2B).
- **Formato:** modular — núcleo pequeno + arquivos de referência carregados sob demanda.
- **Otimizado para tokens e para leitura por agente**, não por humano (sem prosa didática, sem "o que é isso" para leigo).

O padrão modular escolhido é o mesmo usado em skills de agente maduras (núcleo curto + *progressive disclosure* de referências), que minimiza tokens em runtime: o agente só carrega a referência quando a etapa exige.

## Decisões de arquitetura

**Idioma:** PT-BR (mesmo dos projetos do Rafael).
**Local:** nova pasta `protocolo_pagina_vendas/` dentro de `C:\Users\USUARIO\Desktop\Guia_landing_page\`.
**Fonte de verdade:** os 5 documentos existentes são *matéria-prima*; o conteúdo será generalizado (industrial → SaaS/B2B) e recomprimido em formato imperativo. Os originais permanecem intactos.

### Árvore de arquivos

```
protocolo_pagina_vendas/
  PROTOCOLO.md          # NÚCLEO — único arquivo que o agente lê primeiro
  ref/
    secoes.md           # Biblioteca de seções (blocos da página)
    copywriting.md      # Frameworks de copy, padrões de headline/CTA, tom
    psicologia.md       # Gatilhos/princípios + quando NÃO usar
    ux.md               # Estrutura visual, mobile, formulário, performance
    qualidade.md        # Regras de qualidade + checklist de auditoria final
```

O agente **sempre** lê `PROTOCOLO.md`. Os `ref/*` são carregados condicionalmente conforme o mapa de carregamento definido no núcleo.

## Etapas de execução

1. Criar pasta e esqueleto — criar `protocolo_pagina_vendas/` e `ref/` — **Modelo pequeno**
2. Escrever `PROTOCOLO.md` (núcleo/orquestrador) — fluxo, coleta de inputs, lógica de decisão, mapa de carregamento, contrato de saída, checklist curto — **Modelo avançado**
3. Escrever `ref/secoes.md` — biblioteca de seções generalizada — **Modelo intermediário**
4. Escrever `ref/copywriting.md` — frameworks + padrões de headline/CTA + tom — **Modelo intermediário**
5. Escrever `ref/psicologia.md` — gatilhos com "quando usar / quando NÃO usar" — **Modelo intermediário**
6. Escrever `ref/ux.md` — regras de UX/estrutura/mobile/form/performance — **Modelo pequeno**
7. Escrever `ref/qualidade.md` — regras de qualidade + checklist de auditoria — **Modelo pequeno**
8. Revisão de consistência — conferir que núcleo referencia todos os `ref`, sem industrial, sem prosa humana, sem números inventados — **Modelo intermediário**

## Conteúdo de cada arquivo

### `PROTOCOLO.md` (núcleo)
Seções, todas em modo imperativo e compacto:
- **Objetivo (1 linha):** transformar visitante qualificado em ação-alvo com mínimo atrito.
- **Fluxo de execução (fases):** `Coletar inputs → Selecionar branches e refs → Montar blueprint seção a seção → Auditar → Entregar`.
- **Inputs obrigatórios (tabela):** produto/categoria; proposta de valor/diferencial; oferta + ação-alvo (macroconversão) + microconversões; ICP/persona primária e secundárias (cargo, dores, objeções, linguagem); **provas reais disponíveis** (logos, depoimentos, cases, números, certificações); tom/marca/restrições; canal de tráfego.
- **Regras de coleta:** inferir o máximo dos arquivos/contexto do projeto; perguntar em **uma rodada única** só o que for bloqueador e não-inferível; **nunca inventar prova, número ou estatística** (se não houver prova, usar faixa/hipótese rotulada ou omitir).
- **Lógica de decisão (branches):**
  - *Tipo de conversão:* geração de lead (demo/contato) · trial/beta/waitlist · venda direta/checkout → define CTA e ordem.
  - *Ticket/complexidade:* alto (comitê, ciclo longo → mais prova + objeções + ROI) · baixo (mais direto, menos seções).
  - *Canal:* pago · orgânico · outbound/ABM (ajusta hero e nível de contexto).
- **Mapa de carregamento (quando ler cada ref):** ex. "ao montar blocos → `ref/secoes.md`"; "ao escrever textos → `ref/copywriting.md`"; "ao aplicar gatilho → `ref/psicologia.md`"; "ao definir layout/form → `ref/ux.md`"; "antes de entregar → `ref/qualidade.md`".
- **Contrato de saída (o que o agente entrega):** *blueprint da página* seção a seção com copy final (headline, subheadline, bullets, microcopy, texto de CTA) + especificação de cada elemento (imagem/vídeo/prova/ícone) + hierarquia/ordem; ao final, wireframe textual e checklist de qualidade preenchido. Sem código (a menos que o projeto peça).
- **Checklist curto de saída** (versão resumida; a completa vive em `ref/qualidade.md`).

### `ref/secoes.md`
Biblioteca dos blocos, cada um em bloco estruturado curto: `objetivo · perguntas que responde · elementos obrigatórios · regra de copy · erros comuns · por que converte (1 tag)`. Blocos: Hero, Headline, Subheadline, CTA principal, Benefícios, Prova social, Funcionalidades/Demo, Problema, Solução, ROI/Resultados, Cases, FAQ, Objeções, CTA final, Rodapé. Generalizado (sem "chão de fábrica/OEE"); exemplos neutros de SaaS/B2B.

### `ref/copywriting.md`
Frameworks (AIDA, PAS, Before-After-Bridge, JTBD, Feature→Benefit→Outcome, Value Proposition), tabela "quando usar cada um", padrões de headline que funcionam vs que falham, padrões de CTA por tipo de conversão, diretrizes de tom consultivo B2B. Sem as 50 headlines industriais (substituídas por ~8 padrões-molde reutilizáveis).

### `ref/psicologia.md`
Princípios (prova social, autoridade, escassez, reciprocidade, loss aversion, ancoragem, compromisso/consistência, fluência cognitiva, information gap, efeito halo, redução progressiva de incerteza). Cada um: `aplicação prática · quando NÃO usar`. Curto.

### `ref/ux.md`
Regras: hierarquia visual, mobile-first, contraste/CTA, comprimento de página por ticket, formulário mínimo, performance, sticky CTA, attention ratio 1:1. Bullets imperativos.

### `ref/qualidade.md`
Regras de qualidade (separar fato de hipótese; não inventar dado; cada problema mapeia um benefício; remover redundância; uma conversão só) + checklist de auditoria pós-geração (perguntas de revisão que o agente roda antes de entregar).

## Princípios de formatação (aplicados a todos os arquivos)

- Voz imperativa, 2ª pessoa ("Colete…", "Se X então carregue Y"). Zero motivação/enchimento.
- Tabelas e fragmentos > frases completas. Um "por que converte" por seção, em 1 tag curta (não parágrafo).
- Condicionais explícitas e determinísticas para carregamento de refs e escolha de branch.
- Nada de conteúdo "para humano entender o conceito"; o agente já sabe executar.
- Sem números/estatísticas inventados em nenhum lugar do protocolo (a validação crítica do Rafael aponta isso como falha central do material original).

## Verificação

- Abrir `PROTOCOLO.md` e confirmar que é auto-suficiente para iniciar (um agente consegue começar a coletar inputs só com ele) e que todo `ref/*` é referenciado no mapa de carregamento.
- `grep` por termos industriais ("industrial", "chão de fábrica", "OEE", "fábrica", "produção") no conjunto → deve retornar vazio (prova de generalização).
- `grep` por percentuais/estatísticas soltas ("%", "R$") → revisar cada ocorrência; nenhuma pode ser um número fabricado apresentado como fato.
- Teste de mesa (dry-run): simular o pedido "faz uma página de vendas" e percorrer o fluxo do núcleo verificando que cada fase tem instrução acionável e cada branch leva a uma saída definida.
- Conferir contagem aproximada de tokens do núcleo (deve ser o menor arquivo; refs carregam sob demanda).
