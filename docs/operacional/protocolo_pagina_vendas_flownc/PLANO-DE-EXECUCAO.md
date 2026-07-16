# PLANO-DE-EXECUCAO — Especializar o protocolo de página de vendas para o FlowNC

status: pronto

## Contexto

Existe um protocolo **genérico** de página de vendas SaaS/B2B em
`docs/site/Guia_landing_page/protocolo_pagina_vendas/` (PROTOCOLO.md + 5 `ref/*`).
Numa sessão anterior o Fable 5 copiou esse protocolo para esta pasta —
`docs/operacional/protocolo_pagina_vendas_flownc/` (movida de `docs/site/Guia_landing_page/`
em 2026-07-16, aprovado pelo Mestre) — e entregou o
`00-MAPEAMENTO-AJUSTES.md`: um mapa com **todas as decisões já tomadas** (7 decisões
vinculantes, índice de 13 itens, detalhamento §A–§K) para transformar a cópia genérica
no protocolo **específico do FlowNC**.

O que falta: **executar a especialização**. Os 7 arquivos desta pasta ainda estão
idênticos ao genérico. Este plano só redige — não decide nada novo, não pesquisa fora das
fontes já listadas no mapeamento. O executor segue o índice item a item.

Por que agora: ter um protocolo próprio evita que qualquer sessão futura que mexa na página
de vendas caia nas 4 premissas falsas do genérico (assume SaaS, coleta inputs do zero,
provas sociais disponíveis, entrega sem gate humano) — todas erradas no FlowNC.

## Regras invioláveis (do mapeamento)

- **Nunca tocar** `../protocolo_pagina_vendas/` (permanece genérico e intacto).
- Formato compacto/imperativo: tabelas > prosa, zero didatismo, PT-BR.
- Respeitar as 7 decisões vinculantes do mapeamento (categoria "Editor CNC"; texto só via
  contrato 01; nunca inventar prova; 2 gates do Mestre; PT-BR fixo; commit de site não bumpa
  versão; uma fonte por assunto).
- Itens da seção "Pendências que dependem do Mestre" **não se executam** — item 13 apenas
  *propõe* (sem aplicar) a atualização do CLAUDE.md e do 00-LEIA-ME.md.
- **Legenda "contratos 01/02/03"** (usada nos itens 2, 6 e na Verificação): sempre os 3 arquivos
  de `docs/marketing/` — `01` = `01-COPY-PAGINA.md` (texto), `02` = `02-DS-PAGINA.md`/`.html`
  (visual), `03` = `03-SPEC-IMAGENS.md` (imagens).

## Trabalho — passos atômicos (agrupados pelo índice de 13 itens do `00-MAPEAMENTO-AJUSTES.md`)

Todos os arquivos ficam nesta pasta
(`docs/operacional/protocolo_pagina_vendas_flownc/`). Cada passo abaixo tem 1 verbo
de ação e 1 critério de conclusão mensurável. **Ao concluir TODOS os passos de um item numerado,
marcar ~~riscado~~ esse item no índice do `00-MAPEAMENTO-AJUSTES.md`** (não marcar por passo
parcial).

### Item 1 — Criar `ref/flownc.md` (§A) `[CRÍTICO]`
> Crítico porque os itens 3, 5.2 e 12.4 dependem deste arquivo existir e estar correto —
> qualquer erro aqui se propaga.
- 1.1 Criar o arquivo `ref/flownc.md`. Critério: o arquivo existe no disco.
- 1.2 Copiar para dentro dele a tabela de 9 linhas de §A (`00-MAPEAMENTO-AJUSTES.md`, colunas
  Campo / Valor FlowNC / Fonte canônica), sem copiar texto de copy dos contratos citados —
  copiar só o resumo da coluna "Valor FlowNC" e o caminho da fonte. Critério: `ref/flownc.md`
  contém uma tabela com exatamente 9 linhas de dados (10 com o cabeçalho).
- 1.3 Adicionar ao final do arquivo a lista "Objeções reais da persona" (as 6 objeções do
  parágrafo final de §A, cada uma com sua resposta: 1. SmartScreen/"Windows bloqueou" → guia
  visual já existe no site; 2. medo de corromper o programa → backup automático + Conferir
  antes de Publicar; 3. "funciona com meu controle/dialeto?" → citar Fanuc etc.; 4. "preciso de
  internet?" → não, app local; 5. "vai ficar pago? e meu beta?" → expira 01/09/2026,
  transparência; 6. "o .exe não abre" → extrair o ZIP antes). Critério: seção com esse título
  existe e lista exatamente 6 pares objeção→resposta.

**Resiliência:** se algum valor de §A parecer desatualizado (ex.: data do beta mudou desde o
mapeamento), NÃO inventar um valor novo — parar, sinalizar o campo suspeito ao Mestre e seguir
com o valor antigo marcado "🔶 confirmar". Verificar sucesso antes de avançar para o item 2:
reabrir `ref/flownc.md` e conferir que os 9 campos + a lista de objeções estão presentes e que
todo caminho da coluna "Fonte canônica" existe no repo.

### Item 2 — `PROTOCOLO.md`: cabeçalho + escopo (§B)
- 2.1 Substituir o título do `PROTOCOLO.md` por um título que cite "FlowNC" explicitamente.
  Critério: a primeira linha (`# ...`) do arquivo contém a palavra "FlowNC".
- 2.2 Inserir, logo após o título, a tabela de despacho de §B com as 6 linhas (situação →
  fluxo correto). Critério: tabela com 6 linhas de dados presente no arquivo.
- 2.3 Inserir logo abaixo da tabela a "Regra de entrada": toda execução começa lendo
  `docs/marketing/00-LEIA-ME.md` + os 3 contratos, escrevendo os 3 nomes de arquivo por extenso
  dentro do próprio `PROTOCOLO.md` (`01-COPY-PAGINA.md`, `02-DS-PAGINA.md`, `03-SPEC-IMAGENS.md`)
  — não escrever "contratos 01/02/03" sem explicar, porque quem lê só o `PROTOCOLO.md` no futuro
  não tem acesso a este `PLANO-DE-EXECUCAO.md` (a legenda do topo deste plano é só para guiar
  quem está executando agora). A partir dessa primeira menção, o resto do `PROTOCOLO.md` pode
  usar o atalho "contrato 01/02/03". Critério: a frase com os 4 caminhos citados está presente,
  e os 3 nomes de arquivo aparecem por extenso pelo menos uma vez no `PROTOCOLO.md`.

**Resiliência:** se algum dos 6 fluxos vizinhos da tabela de despacho não existir mais no repo
(arquivo renomeado/movido), não apagar a linha — sinalizar ao Mestre e manter a linha com nota
"🔶 caminho a confirmar". Verificar sucesso antes de avançar para o item 3: rodar `test -f` nos
6 caminhos da tabela de despacho; todos devem existir ou estar marcados 🔶.

### Item 3 — `PROTOCOLO.md`: FASE 1 (item 3 do índice de `00-MAPEAMENTO-AJUSTES.md`, sem letra de seção própria)
- 3.1 Remover do bloco "FASE 1 — INPUTS" a tabela de 9 campos em branco herdada do genérico.
  Critério: a tabela de 9 campos vazios não existe mais no arquivo.
- 3.2 Escrever no lugar a instrução: "carregar `ref/flownc.md` (já preenchido); perguntar ao
  Mestre, em UMA rodada única, só os campos que mudaram desde a última execução — não repetir a
  coleta do zero". Critério: a FASE 1 contém a frase "carregar `ref/flownc.md`" e não contém
  mais a regra genérica "PERGUNTAR em UMA rodada única; só o que for bloqueador".

**Resiliência:** este item é doc-only (reescreve instrução, não executa a instrução) — não há
cenário de "Mestre não responder" aqui, isso só ocorrerá numa execução futura do protocolo já
especializado. Verificar sucesso antes de avançar para o item 4: reler a FASE 1 e confirmar que
não sobrou nenhuma referência à tabela de 9 campos em branco.

### Item 4 — `PROTOCOLO.md`: FASE 2 (§C)
- 4.1 Substituir o branch "conversão" da FASE 2 pelo valor fixo `download-beta` (CTA de download
  grátis com e-mail antes, sem "Agendar demo"/"Falar com especialista"/"Criar conta"). Critério:
  a FASE 2 contém a string `download-beta` e não contém mais as 3 opções de CTA genéricas como
  branch ativo.
- 4.2 Substituir o branch "ticket" pelo valor fixo `baixo` com a nota de exceção: "no FlowNC o
  comprimento da página é ditado pela desconfiança da persona, não pelo preço". Critério: a
  frase da exceção está presente literalmente na FASE 2.
- 4.3 Substituir o branch "canal" pelo valor fixo `orgânico/direto`. Critério: a FASE 2 contém
  a string `orgânico`.
- 4.4 Mover as opções `pago` e `outbound-ABM` para um bloco separado de no máximo 3 linhas,
  rotulado "apêndice dormente (reativar quando houver anúncio pago)". Critério: existe um bloco
  com esse rótulo e ele tem 3 linhas ou menos.

**Resiliência:** os 3 valores (`download-beta`/`baixo`/`orgânico`) já são decisão fechada do
Mestre em §C — se surgir dúvida sobre qual usar, NÃO decidir de novo nem abrir uma variação;
reler §C literalmente. Verificar sucesso antes de avançar para o item 5: `grep -c` na FASE 2
por `download-beta`, `orgânico` e `baixo` retorna ≥1 cada, e o bloco "apêndice dormente" existe
com ≤3 linhas.

### Item 5 — `PROTOCOLO.md`: FASE 3 (§D.1)
- 5.1 Substituir a ordem de seções genérica da FASE 3 pela ordem FlowNC de 11 seções na ordem
  exata de §D.1: Hero → Demo/Animação → Problema → Solução → Benefícios → Segurança do arquivo
  → Como instalar + SmartScreen → Aviso Beta/expiração → FAQ → CTA final + gate de e-mail →
  Rodapé. Critério: a FASE 3 lista essas 11 seções nessa ordem exata.
- 5.2 Atualizar a seção "Mapa de carregamento" (linha `### Mapa de carregamento` do arquivo)
  para incluir `ref/flownc.md` na lista de refs carregados. Critério: a seção "Mapa de
  carregamento" cita `ref/flownc.md`.

**Resiliência:** se a ordem de 11 seções de §D.1 conflitar com a ordem real da página em
produção (`docs/site/index.html`, hoje a página promovida a partir do antigo `v3/d.html`), a
página real vence (regra explícita de §D.1) — ajustar a ordem escrita aqui para bater com o que
está publicado, e sinalizar a divergência ao Mestre antes de fechar o item. Verificar
sucesso antes de avançar para o item 6: as 11 seções aparecem na FASE 3 na ordem exata e a seção
"Mapa de carregamento" lista os 6 arquivos de `ref/` (os 5 originais + `ref/flownc.md`).

### Item 6 — `PROTOCOLO.md`: FASES 4–5 (§E) `[CRÍTICO]`
> Crítico: esta é a peça que implementa os 2 gates de aprovação do Mestre — decisão vinculante
> #4 do mapeamento. Um erro aqui remove a trava humana do protocolo inteiro.
- 6.1 Reescrever a FASE 5 (contrato de saída) com os 3 estágios de §E: Estágio 1 Blueprint
  (salvo em `docs/marketing/BLUEPRINT-PAGINA-<nome>-<data>.md`) → **GATE** aprovação do Mestre
  → Estágio 2 Contratos (🔶 em 01/02/03) → **GATE** aprovação do Mestre em cada contrato →
  Estágio 3 HTML em `docs/site/`. Critério: a FASE 5 nomeia os 3 estágios e contém a palavra
  "GATE" exatamente 2 vezes.
- 6.2 Apagar da FASE 5 a frase "Não gerar código, salvo se o projeto exigir explicitamente."
  Critério: essa frase não existe mais no arquivo.
- 6.3 Apagar da FASE 5 a frase "Idioma do output = idioma do público-alvo." e não substituir por
  nada (PT-BR já é regra fixa no topo do arquivo, item das Regras invioláveis deste plano).
  Critério: essa frase não existe mais no arquivo.

**Resiliência:** se ao reescrever a FASE 5 a contagem de "GATE" não fechar em exatamente 2 (por
esquecimento de um dos dois), NÃO seguir para o item 7 — corrigir e rodar `grep -c "GATE"` de
novo antes de avançar. Se necessário reverter, usar `git diff`/`git checkout` no arquivo (nunca
apagar manualmente e recomeçar do zero, para não perder as reescritas dos itens 2–5). Verificar
sucesso antes de avançar para o item 7: `grep -c "GATE" PROTOCOLO.md` = 2 e as 2 frases
genéricas do item 6.2/6.3 confirmadas ausentes.

### Item 7 — `ref/secoes.md` (§D.2, §D.3, §F) `[CRÍTICO]`
> Crítico no passo 7.3: "nunca inventar prova" é a decisão vinculante #3 do mapeamento, e é a
> mais fácil de violar por engano (um número ou depoimento de exemplo "só ilustrativo").
- 7.1 Nos blocos de seção já existentes no arquivo, substituir cada exemplo de copy em
  vocabulário SaaS por um exemplo equivalente em vocabulário CNC (G54/G55, T01, programa,
  offset). Critério: rodar `grep -nEi "SaaS|B2B|plataforma" ref/secoes.md` retorna 0 ocorrências
  fora de um bloco explicitamente rotulado "contra-exemplo".
- 7.2 Adicionar ao arquivo as 5 seções novas de §D.2 (Demo/Animação do produto; Guia
  SmartScreen/instalação; Aviso de Beta + expiração; Gate de e-mail; Segurança do arquivo),
  cada uma usando os mesmos 6 rótulos dos blocos existentes (objetivo · responde · elementos ·
  copy · erros · converte-porque). Critério: existem 5 novos headings com esses nomes, cada um
  contendo as 6 sub-labels.
- 7.3 Reescrever o bloco "Prova social" seguindo a lógica de §F (estado padrão = zero provas;
  não montar seção de logos/depoimentos nem com placeholder; citar demo real, garantia técnica
  e honestidade do beta como substitutos). Critério: o bloco "Prova social" contém a frase
  "zero provas reais" e não contém a palavra "placeholder" nem um espaço reservado para
  logo/depoimento.
- 7.4 Rebaixar os blocos "ROI/Resultados" e "Cases" para dormentes, cada um com a nota "sem
  dado real hoje — reativar quando existir prova coletada". Critério: os 2 blocos têm essa nota
  literal.

**Resiliência:** se ao escrever qualquer exemplo (novo ou reescrito) surgir a tentação de usar
um número/depoimento "só de exemplo" — PARAR, não escrever, usar `[lacuna: sem prova real]` no
lugar. Não seguir para o item 8 sem antes reler manualmente, linha a linha, o bloco "Prova
social" inteiro procurando por qualquer nome de cliente, depoimento citado ou número/percentual
apresentado como real (não basta um grep automático — a checagem tem que ser por leitura).
Verificar sucesso
antes de avançar para o item 8: as 5 seções novas têm as 6 sub-labels cada, o bloco "Prova
social" contém "zero provas reais", e ROI/Cases estão com a nota de dormente.

### Item 8 — `ref/copywriting.md` (§G)
- 8.1 Inserir a tabela glossário proibido→permitido de §G (6 linhas) no arquivo. Critério:
  tabela com 6 linhas de dados presente.
- 8.2 Reescrever os exemplos de headline dos 5 moldes genéricos usando ângulos de
  `04-PESQUISA-PAGINA-VENDAS.md` e frases de `05-BANCO-DE-COPY v2.md` (não inventar ângulo
  novo). Critério: os 5 exemplos citam vocabulário CNC (programa/G-code/CNC/oficina) e nenhum
  cita "SaaS"/"plataforma".
- 8.3 Adicionar a nota "o H1 vigente está congelado — headlines novas valem para
  páginas/variantes futuras, não para trocar o H1 sem proposta 🔶". Critério: essa frase existe
  no arquivo.

**Resiliência:** se nenhum ângulo do `04-PESQUISA-PAGINA-VENDAS.md`/`05-BANCO-DE-COPY v2.md`
encaixar num dos 5 moldes, NÃO inventar ângulo novo — deixar o exemplo desse molde em branco com
a nota `[lacuna: sem ângulo mapeado]` e seguir. Verificar sucesso antes de avançar para o item 9:
tabela glossário com 6 linhas presente; cada exemplo de headline preenchido é rastreável a uma
linha do banco/pesquisa (ou está marcado como lacuna).

### Item 9 — `ref/psicologia.md` (§H)
- 9.1 Para cada um dos 8 princípios já listados no arquivo (prova social, autoridade, escassez,
  reciprocidade, loss aversion, ancoragem, compromisso/consistência, fluência/information
  gap/halo/redução de incerteza), adicionar uma nota "status FlowNC" com o valor de §H (ex.:
  prova social = indisponível; escassez = só a expiração real 01/09/2026). Critério: os 8
  princípios têm, cada um, uma nota "status FlowNC" ao lado.

**Resiliência:** se o fato real para algum princípio for incerto (ex.: "autoridade" depende de o
Mestre aprovar a linha "feito por quem programa CNC" — ver §H), marcar "status FlowNC:
pendente aprovação do Mestre" em vez de afirmar como fato. Verificar sucesso antes de avançar
para o item 10: os 8 princípios têm nota "status FlowNC" (afirmativa ou "pendente"), nenhum sem
nota.

### Item 10 — `ref/ux.md` (§I)
- 10.1 Substituir a regra genérica de formulário ("idealmente <5 campos") pela regra fixa
  "gate de e-mail: exatamente 1 campo (e-mail) antes do download". Critério: a frase "idealmente
  <5 campos" não existe mais; a frase "exatamente 1 campo" existe.
- 10.2 Adicionar a nota "desktop e mobile são a mesma página responsiva — não existe
  `mobile.html` separado para editar". Critério: essa frase existe no arquivo.
- 10.3 Adicionar a nota "deploy: Cloudflare Pages, publicado a partir de `docs/site/`".
  Critério: essa frase existe no arquivo.
- 10.4 Adicionar a nota "tokens visuais (cor/fonte/espaçamento) vêm de `02-DS-PAGINA.md` — este
  arquivo não redefine visual". Critério: essa frase existe no arquivo.

**Resiliência:** se ao revisar `mobile.html` no repo ele aparecer como página com conteúdo
próprio (não um simples redirect), NÃO escrever a nota 10.2 como está — parar e sinalizar a
contradição ao Mestre antes de fechar o item (pode ser drift desde o mapeamento). Verificar
sucesso antes de avançar para o item 11: as 4 notas (10.1–10.4) presentes no arquivo.

### Item 11 — `ref/qualidade.md` (§J)
- 11.1 Adicionar ao checklist existente (sem remover nenhum item genérico) os 8 itens de §J
  (categoria "Editor CNC"; zero vocabulário SaaS; texto só via contrato 01; zero prova social
  sem prova real; objeções SmartScreen+backup respondidas; beta com expiração real + gate de
  e-mail com link para `privacidade.html`; página única responsiva; blueprint aprovado antes do
  contrato). Critério: o checklist tem os itens genéricos originais + esses 8 itens novos (total
  de itens = original + 8).

**Resiliência:** se não for possível confirmar a contagem exata de itens genéricos originais
(arquivo mudou desde o mapeamento), contar antes de editar e registrar o número na tabela de
critério, em vez de assumir. Verificar sucesso antes de avançar para o item 12: contagem final
= contagem original registrada + 8.

### Item 12 — Varredura final (§K) `[CRÍTICO]`
> Crítico: é o gate de qualidade antes de considerar a especialização pronta — nenhum item
> anterior "conta" como concluído de verdade se a varredura falhar.
- 12.1 Rodar `grep -nEi "SaaS|B2B|plataforma|Agendar demo|Falar com especialista|Criar conta|comitê|checkout|assinar"`
  nos 7 arquivos da pasta. Critério: comando executado; toda ocorrência retornada está dentro de
  um bloco marcado como contra-exemplo ou apêndice dormente (nenhuma ocorrência solta).
- 12.2 Rodar `grep -nEi "editor em lote|editor de G-code em lote|Editor CNC em lote"` nos 7
  arquivos. Critério: 0 ocorrências fora do bloco de glossário/decisão do item 8.
- 12.3 Para cada caminho de arquivo citado nos 7 arquivos (incluindo `docs/site/`,
  `docs/marketing/*`, `docs/site/wrangler.toml`, planos em `docs/PLANEJAMENTO/`), confirmar que
  o arquivo existe no repo (`test -f <caminho>` ou equivalente). Critério: todos os caminhos
  citados retornam "existe".
- 12.4 Conferir que a seção "Mapa de carregamento" do `PROTOCOLO.md` cita os 6 arquivos de
  `ref/` (os 5 originais — `secoes.md`, `copywriting.md`, `psicologia.md`, `ux.md`,
  `qualidade.md` — mais o novo `ref/flownc.md`). Critério: os 6 nomes de arquivo aparecem na
  seção.
- 12.5 Simular o teste de mesa "criar página para o recurso Editor 2D" percorrendo as 5 fases
  do `PROTOCOLO.md` do início ao fim. Critério: as 5 fases foram percorridas sem exigir
  informação que não estivesse em `ref/flownc.md` ou nos contratos, e os 2 gates da FASE 5
  apareceram no percurso.

**Resiliência:** se qualquer um dos 5 sub-passos (12.1–12.5) falhar, **parada segura**: não
marcar o item 12 como concluído, não seguir para o item 13, voltar ao item numerado
correspondente ao problema encontrado (ex.: achou "SaaS" solto em `ref/copywriting.md` → volta
ao item 8), corrigir, e **rodar a varredura completa de novo do zero** (não só o sub-passo que
falhou — uma correção pode reintroduzir o que outro grep já tinha limpo). Se o problema for um
caminho de arquivo citado que não existe mais no repo, não apagar a citação por conta própria —
sinalizar ao Mestre se não for óbvio qual é o caminho certo. Verificar sucesso antes de avançar
para o item 13: os 5 sub-passos (12.1–12.5) passam todos na MESMA rodada, sem precisar reabrir
nenhum item anterior.

### Item 13 — Nota de encaixe institucional `[CRÍTICO]`
> Crítico: o risco aqui é inverso ao normal — o erro fácil é **aplicar** a mudança em vez de só
> propor, violando a regra "CLAUDE.md só muda com aprovação do Mestre".
- 13.1 Adicionar, ao final do `PROTOCOLO.md`, uma seção que *propõe* (sem aplicar) a atualização
  do gatilho no `CLAUDE.md` do projeto e do `docs/marketing/00-LEIA-ME.md`. Critério: a seção
  existe, contém a palavra "proposta" (ou "🔶") e os arquivos `CLAUDE.md`/`00-LEIA-ME.md` do
  projeto continuam byte-a-byte iguais aos do início da execução deste plano.

**Resiliência:** se em algum passo anterior deste plano (qualquer item 1–12) o `CLAUDE.md` ou o
`00-LEIA-ME.md` do projeto tiverem sido tocados por engano, **parada segura imediata**: rodar
`git diff` nesses 2 arquivos e reverter com `git checkout -- <arquivo>` antes de prosseguir —
nunca commitar com esses 2 arquivos alterados sem aprovação explícita do Mestre. Verificar
sucesso (conclusão do plano inteiro): `git diff --stat` mostra `CLAUDE.md` e `00-LEIA-ME.md`
ausentes da lista de arquivos modificados; `git status` mostra só os arquivos listados em
"Arquivos tocados" abaixo.

## Arquivos tocados

- Criar: `ref/flownc.md`
- Reescrever: `PROTOCOLO.md` + `ref/secoes.md` + `ref/copywriting.md` + `ref/psicologia.md` +
  `ref/ux.md` + `ref/qualidade.md`
- Atualizar (só os riscados): `00-MAPEAMENTO-AJUSTES.md`
- **Não tocar:** `../protocolo_pagina_vendas/` (genérico) nem CLAUDE.md / 00-LEIA-ME.md
  (só propostos no item 13).

## Verificação (§K do mapeamento)

1. `grep -nEi "SaaS|B2B|plataforma|Agendar demo|Falar com especialista|Criar conta|comitê|checkout|assinar"`
   nos 7 arquivos → só podem sobrar ocorrências marcadas como contra-exemplo/apêndice dormente.
2. `grep -nEi "editor em lote|editor de G-code em lote|Editor CNC em lote"` → 0 fora do
   glossário/decisão.
3. Conferir que todo caminho citado existe (`docs/site/`, `docs/marketing/`, contratos 01/02/03,
   `wrangler.toml`, planos em `docs/PLANEJAMENTO/`).
4. Confirmar que o mapa de carregamento do `PROTOCOLO.md` referencia todos os refs, incluindo
   `ref/flownc.md`.
5. Teste de mesa: percorrer as 5 fases simulando "criar página para o recurso Editor 2D" — cada
   fase acionável e os 2 gates do Mestre presentes.

## Nota sobre o `/opsx:propose`

O comando foi disparado como `/opsx:propose`, mas o `00-MAPEAMENTO-AJUSTES.md` já é a proposta +
design + tarefas desta mudança (é documentação, não código com specs). Portanto **não** foi
criado um change OpenSpec paralelo — executa-se direto o mapeamento existente, que é a fonte única.
