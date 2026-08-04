# 14 — ROTINA REAL DO OPERADOR (documento canônico)

> **DOCUMENTO CANÔNICO — PROTEGIDO.** Não pode ser alterado sem autorização explícita do Mestre (regra da pasta, `00-LEIA-ME.md`). Criado em **04/08/2026** por ordem do Mestre.
>
> **O que é:** o mapa definitivo de **como o trabalho realmente acontece** — o processo, passo a passo, do momento em que o programa sai do CAM até a máquina rodar. É documento de **processo**, não de dor: descreve o que a pessoa faz, com o quê, quantas vezes e onde erra.
>
> **Relação com o `13`:** este documento responde **"o que acontece"**. O `13-PANORAMA-DA-DOR.md` responde **"onde dói e por quê"** — a narrativa, a hierarquia e o argumento de venda derivam daqui. Divergência entre os dois → **este documento vence**, e o `13` é corrigido.
>
> **Quem usa:** qualquer agente que precise entender a tarefa antes de projetar, especificar ou comunicar. Análise de tarefa, arquitetura de informação, decisão de função e priorização se resolvem aqui.
>
> **Fonte dos dados:** relato direto de operador CNC em atividade (Rafael, o Mestre — sessão de descoberta de 03–04/08/2026). Dados **primários**, de vivência de chão de fábrica. Nenhum agente pode suavizar, "corrigir" ou substituir este relato por conhecimento externo de internet; dúvida se resolve perguntando ao Mestre.
>
> **Regra de leitura obrigatória:** ler a **Etapa 2 antes de qualquer outra**. Ela contém a ramificação do processo — sem ela, todas as demais etapas são lidas como se fossem uma sequência linear obrigatória, que é exatamente o erro que este documento existe para corrigir.

---

## Resumo executivo

O processo **não é linear**. Não existe uma sequência única que todo programa percorre. Existe um **conjunto de seis caminhos possíveis, disparados por evento** — e na maioria dos dias o caminho percorrido é "não há o que fazer".

O trabalho pesado se concentra em um caminho específico (montar a fila magazinada), que **não é o mais frequente, mas é o mais caro** — e é justamente por ser caro que ele é evitado. Esse caminho tem **duas metades**: editar os programas no computador, e depois **digitar manualmente no painel da máquina** o programa que chama um após o outro. A segunda metade nunca havia sido documentada.

A ação central de todo o trabalho é **substituir código**: a mais usada, a que efetivamente transforma o programa, e a **irrevogável** — uma vez gravada, não há registro do que havia antes.

---

## Etapa 0 — O programa nasce genérico, no CAM

Quem programa no CAM cria o programa **de propósito genérico** — não direcionado a uma máquina específica. É escolha racional: programar já adequado a cada máquina custaria muito mais tempo de programação, e o mesmo programa pode ir para máquinas diferentes conforme a fila da fábrica.

O pós-processador gera o G-code e, junto com ele, **injeta comandos próprios** que nem sempre servem para a máquina que vai rodar.

**Consequência:** todo programa que sai do CAM chega "quase pronto". Nunca pronto.

---

## Etapa 1 — Chega a ordem de usinagem

Entra uma lista de programas para uma ordem de produção. Junto vem a **folha de processo**: qual peça, qual fixação, qual sequência de operações, quais ferramentas.

Nesse momento se define quem faz a adequação:

- o **operador/preparador**, quando a função é dele; ou
- o **próprio programador CAM**, quando o operador não tem acesso, não é designado ou não tem computador disponível.

O programador **não** volta ao CAM para adequar: reabrir, reordenar e reprocessar o código lá demora mais do que fazer na mão. Então ele faz manualmente, no Bloco de Notas, exatamente como o operador faria.

> **Convenção deste documento:** onde o texto diz "o operador", leia-se **quem executa a preparação** — operador ou programador CAM, conforme a divisão de funções da fábrica.

---

## Etapa 2 — O ponto onde o processo se ramifica

> **Esta é a etapa mais importante do documento.** Ler qualquer outra sem ela produz entendimento errado.

### 2.1 O processo não é linear

Não existe uma sequência única que todo programa percorre. O que existe é um **conjunto de caminhos possíveis, disparados por evento**. O mesmo lote pode disparar nenhum, um ou vários deles ao mesmo tempo.

Na maioria dos casos, e em muitas fábricas, o processo, a ordem de ferramentas e o programa **já chegam prontos e editados**. O padrão é **não haver o que fazer**. A intervenção é a exceção — porém uma exceção que, quando acontece, custa caro.

**O que isso significa para o desenho:** o operador não entra em um fluxo. Ele entra em um **estado** e escolhe o caminho conforme o que o dia lhe apresentou. Qualquer estrutura que force uma ordem fixa de passos vai brigar com a realidade.

### 2.2 Os seis caminhos

| | Caminho | Disparado por | Alcance |
|---|---|---|---|
| **A** | **Nada a fazer** | Programa chega pronto | — |
| **B** | **Correção pontual** | Programador esqueceu ou errou um parâmetro | 1 programa |
| **C** | **Conferência dirigida** | Uma operação exige que um código específico exista — ou não exista | 2, 4, 6 ou mais |
| **D** | **Realinhamento de ferramentas** | Posições reais divergem da sequência prevista | Vários |
| **E** | **Mudança de máquina** | A peça vai para outra máquina | Lote inteiro |
| **F** | **Montar a fila magazinada** | Designação explícita | Lote inteiro |

**Caminho A — Nada a fazer.** O programa chega pronto, roda. É o caso mais comum.

**Caminho B — Correção pontual.** O programador esqueceu ou errou um parâmetro. O operador abre, corrige aquele ponto, fecha. Normalmente 1 programa. **É raro** — não confundir com a substituição corrente (§3.4).

**Caminho C — Conferência dirigida (não é navegação cega).** O operador precisa rodar uma operação específica, e nessa operação **um determinado código não pode existir em hipótese alguma** — ou, ao contrário, precisa obrigatoriamente existir. Então ele abre para verificar.

O custo aqui não é o "abrir": é o **localizar**. O código pode estar no meio de um programa com muitas linhas, e ele tem que caçar. E raramente é um só arquivo — costuma ser **2, 4, 6 ou mais programas**, cada um com a mesma caçada repetida.

> **Distinção crítica:** ele **não** abre para ver o que tem dentro. Ele abre porque **já sabe o que está procurando** e precisa de certeza sobre aquele ponto específico. Não existe rotina de abrir programa por programa para descobrir do que se trata.

**Caminho D — Realinhamento de ferramentas.** O programador definiu uma sequência de ferramentas e posições; o operador já tem as ferramentas montadas em posições diferentes na máquina. Trocar ferramenta de lugar dá mais trabalho do que alterar o programa — então altera-se o programa. Atinge vários programas com a mesma lógica.

**Caminho E — Mudança de máquina.** A peça sai de uma máquina e vai para outra. Todo o conjunto de edições muda de uma vez. Atinge o lote inteiro.

**Caminho F — Montar a fila magazinada.** O operador é designado a montar a sequência com as ferramentas carregadas no magazine, para a máquina emendar programas sozinha. **É aqui que está o trabalho pesado** — todas as ações da Etapa 3 se aplicam, e depois ainda vem a Etapa 7 inteira.

### 2.3 O workflow padrão não usa magazine montado

No dia a dia, o operador normalmente **não** monta a fila magazinada. Ele vai puxando e rodando os programas com a **ferramenta na posição 1, trocando manualmente** entre um e outro. Nesse modo, quase nada precisa ser editado.

Por isso o Caminho F, embora seja o mais custoso, **não é o mais frequente**. Frequência e custo apontam para lugares diferentes — e essa distinção é a base de qualquer priorização honesta.

### 2.4 Proporção realista

**Um editor seria útil em cerca de 30 a 40% do tempo.** O restante já está padronizado e não exige intervenção. E isso **varia de fábrica para fábrica** — algumas vão precisar bem mais, outras bem menos.

*(A distribuição desses 30–40% entre os caminhos B a F não está estabelecida. Sabe-se que A é o mais comum e F o mais custoso.)*

### 2.5 O Bloco de Notas não é vivido como sofrimento

Ponto relevante e fácil de errar: **ninguém se importa de fazer isso no Bloco de Notas.** É costume estabelecido, e para as edições pontuais ele dá conta. O ganho não vem de "libertar" o operador de uma ferramenta que ele odeia — **ele não odeia**.

O ganho vem de um editor **que se pareça com o Bloco de Notas, mas seja preparado e estruturado para esse fim**. A familiaridade é requisito, não detalhe: o que se substitui é o **esforço**, não o **hábito**.

> **Proibido**, em qualquer material derivado: tratar o Bloco de Notas como vilão, gargalo ou fonte de sofrimento. Ele é a ferramenta errada para uma parte do trabalho — não um algoz.

### 2.6 A consequência que define o requisito

Como os caminhos são distintos entre si, **nenhuma ferramenta única os atende**. Cada um exige uma capacidade diferente:

| Caminho | O que o operador precisa fazer |
|---|---|
| B — Correção pontual | Chegar rápido a um ponto de um programa e alterar |
| C — Conferência dirigida | Ter certeza sobre presença ou ausência de um código, em N programas, sem caçar linha a linha |
| D — Realinhamento de ferramentas | Aplicar a mesma lógica de troca a vários programas |
| E — Mudança de máquina | Refazer um conjunto inteiro de adequações de uma vez |
| F — Fila magazinada | Todas as ações da Etapa 3 sobre o lote, **mais** a montagem de sequência da Etapa 7 |

**O requisito que sai daqui:** o que resolve esse trabalho é um ambiente com **múltiplas ferramentas coexistindo**, acionadas conforme o caminho que o dia impôs — não um procedimento único.

Qualquer solução que atenda bem a um caminho e ignore os outros resolve uma fatia e deixa o operador de volta no Bloco de Notas para o resto. E o custo de voltar é alto: **se ele precisa sair da ferramenta em parte dos casos, ela deixa de ser o lugar padrão de trabalho.**

---

## Etapa 3 — O trabalho, quando um caminho dispara

Esta etapa **não descreve o dia comum**. Descreve o que acontece quando um dos caminhos da §2.2 é acionado. O Caminho F aciona todas as ações abaixo; os demais acionam algumas.

> **Distinção que importa:** "um arquivo de cada vez" é **limite da ferramenta atual, não da tarefa**. O trabalho é naturalmente de lote — a mesma decisão vale para vários programas. É o Bloco de Notas que obriga a fatiar isso em aberturas individuais.

### 3.1 Alinhar programa e magazine *(caminhos D, F)*

Fazer os `T`/`H` do código baterem com a ordem das ferramentas fisicamente montada no magazine. Se o programa chama `T5` e a ferramenta está na posição 8, ou muda o código ou muda a máquina — normalmente muda o código.

### 3.2 Adequar origens e cabeçalhos *(caminhos E, F)*

`G54`, `G55` e demais referências, conforme como a peça está realmente fixada na mesa naquele setup.

### 3.3 Ordenar a sequência de execução *(caminho F)*

Garantir que a fila entre na ordem prevista pela folha de processo — sem salto, sem repetição, sem programa fora de lugar.

### 3.4 Substituir código — **a ação central de todo o trabalho**

Trocar um código por outro (`T1`→`T2`, `G54`→`G55`, `M8`→`M9`). Feito com o localizar-e-substituir do Bloco de Notas, ou na mão mesmo.

Três características a separam das outras seis:

- **É a mais usada, de longe.** Não é uma ação entre outras — é a que aparece o tempo todo, em qualquer contexto de edição.
- **É a que faz tudo acontecer.** As demais ações existem em função dela ou ao redor dela; a substituição é o que efetivamente transforma o programa.
- **É irrevogável.** Uma vez gravada, não há como saber que ali havia outra coisa — a não ser abrindo de novo e reconhecendo o erro pelo próprio conhecimento técnico. O Bloco de Notas não guarda o antes.

> **Não confundir** com "correção pontual de parâmetro" (Caminho B), que é rara e específica. Substituir é a **operação corrente do trabalho**, não o conserto de uma exceção.

### 3.5 Inserir blocos *(caminhos E, F)*

Adicionar trechos de uma ou mais linhas em posição específica — rotação de programa (`G68`), por exemplo. Tem que achar o lugar certo e colar sem quebrar a linha vizinha.

### 3.6 Remover comandos do pós-processador *(caminhos E, F)*

Apagar o que o CAM injetou e não serve para aquela máquina. Às vezes é um código fixo; às vezes é uma palavra com valor variável (todo `S` seguido de qualquer número) — o que o localizar-e-substituir não faz direito.

### 3.7 Verificar presença ou ausência de um código *(caminhos C, F)*

Duas necessidades diferentes moram aqui, e não devem ser tratadas como uma só:

- **Códigos de risco** — varrer procurando o que pode causar colisão, quebra de ferramenta ou movimento não previsto. Busca ampla, exploratória.
- **Exigência da operação** — um código específico que **não pode existir** naquela operação, ou que **precisa existir**. Busca dirigida: o operador já sabe o alvo.

Nos dois casos é leitura, não digitação. E o custo está em **localizar** dentro de programa longo, repetido em 2, 4, 6 ou mais arquivos.

### 3.8 Padronizar sequências repetidas

Uniformizar a qualidade da usinagem entre programas. Na mão praticamente não acontece, porque não sobra fôlego.

---

## Etapa 4 — Fechar, abrir o próximo, repetir

**Escopo:** esta etapa só existe nos caminhos que atingem vários programas — **D**, **E** e **F**. Nos caminhos B e C, que tocam um ou poucos arquivos, a repetição não chega a se formar.

A mesma operação mental refeita dezenas de vezes, em arquivos quase idênticos. É a condição em que o cérebro humano mais falha: repetição alta, diferença pequena, consequência grande.

### 4.1 A repetição multiplica uma ação irrevogável

O ponto não é o cansaço em si. É que a ação repetida é justamente a **substituição** (§3.4) — a ação irrevogável. Cada arquivo é uma nova chance de gravar por cima da coisa certa, e o Bloco de Notas não guarda o antes de nenhum deles.

Um erro de digitação num texto qualquer se percebe relendo. Aqui, o erro só se percebe quem **conhece o código** e olha exatamente para o lugar certo.

### 4.2 Dois desgastes que se somam, e não são iguais

- **Editar** é o desgaste pesado. Ação prática e contínua: digitar, raciocinar sobre o efeito de cada alteração, decidir caso a caso, sustentar concentração do primeiro ao último arquivo. A repetição não deixa mais leve — deixa mais perigosa, porque a atenção cai justamente onde o erro custa caro.
- **Conferir** é desgaste visual. Varrer o programa procurando um código, comparar com a folha de processo, confirmar que nada ficou fora do lugar. Cansa menos por unidade, mas se multiplica por todos os programas.

### 4.3 Tamanho real do lote (número canônico)

**De 6 a 10 programas, na média.**

**Esse número dobra quando a máquina usina duas peças ao mesmo tempo** — uma em `G54`, outra em `G55`. O lote vai para **12 a 20 programas**, porque o mesmo conjunto existe duas vezes, cada um referenciando uma origem diferente.

> Vale reter: o caso de duas peças não é um lote maior por acaso. É **o mesmo trabalho feito duas vezes, com uma única diferença sistemática entre as metades** — a origem.

### 4.4 Tempo de referência (número canônico)

| Edição de um lote de ~10 programas | Tempo |
|---|---|
| Manual (Bloco de Notas) | **5 a 10 minutos, ou mais** |
| Com o FlowNC | **2 a 4 minutos** |

Números do **cenário de lote** (caminhos D/E/F), não do dia comum. No caso de duas peças, o volume dobra.

O ganho não é estático: o uso contínuo torna a automação cada vez mais ágil (bibliotecas, modelos e perfis acumulados), enquanto no manual o esforço se repete inteiro a cada lote.

> Qualquer alteração destes números exige atualizar `13-PANORAMA-DA-DOR.md` e `02-CONTEXTO-FLOWNC.md` no mesmo movimento.

---

## Etapa 5 — Revisar tudo de novo, antes de liberar

Esta etapa parece redundante e não é. Mas ela **não acontece sempre** — o que a dispara não é a edição, é a **ausência de supervisão** durante a execução.

### 5.1 O que determina o rigor da revisão é quem está olhando

**No workflow padrão** (§2.3), o operador roda os programas com a ferramenta na posição 1 e troca manualmente. Ele está **presente, na máquina, entre um programa e outro**. Um erro aparece na hora, com ele ali — e o custo fica contido. A revisão prévia, nesse modo, é leve ou não existe.

**No Caminho F**, a máquina emenda programas sozinha por horas. Ninguém entre um programa e o próximo. É aqui que a revisão total nasce.

> **A conclusão que importa:** o que exige revisão exaustiva **não é o volume de edições**. É o fato de **ninguém estar olhando quando o código executa**.

### 5.2 Por que a confiança não pode vir do processo

Para deixar a máquina rodando sem ninguém por perto, o preparador precisa de **confiança absoluta** de que não passou nada. Como a edição foi feita à mão, essa confiança não pode vir do processo — o Bloco de Notas não compara antes/depois, não avisa conflito, não confere sequência, não valida nada. Então ela só pode vir de **revisar outra vez**: abrir tudo de novo, reler os `T`/`H`, reconferir as origens.

Não é excesso de zelo. É o único jeito de compensar uma ferramenta que não verifica nada — e é consequência direta de a substituição (§3.4) ser irrevogável e não deixar rastro.

Cada erro que escapa só aparece na máquina, quando já custou ferramenta, peça ou fuso parado.

### 5.3 Nos caminhos D e E não existe revisão prévia

Nesses dois casos **a conferência acontece na própria máquina, na hora de rodar**. Não há etapa separada de revisão no computador.

Isso confirma a regra do §5.1: onde o operador está presente, **a máquina é o verificador**.

### 5.4 As duas saídas ruins

Na prática sobram duas: **gastar ainda mais tempo conferindo**, ou **aceitar o risco** e deixar rodar com dúvida. É desse impasse que nasce a terceira saída da Etapa 6.

---

## Etapa 6 — A terceira escolha, e por que ela é o estado padrão

Diante do impasse da Etapa 5, existe uma terceira saída: **não montar a fila magazinada.**

E aqui está o ponto que amarra o documento: **essa terceira saída não é uma decisão excepcional — é o workflow padrão do §2.3.** Rodar com a ferramenta na posição 1, trocando manualmente, é exatamente "não montar a fila". O Caminho F só acontece quando alguém é **designado** a fazê-lo.

O estado natural do chão de fábrica já é o de menor esforço e menor risco pessoal. Sair dele exige uma ordem — e é aí que a conta começa a não fechar.

### 6.1 O que a gestão quer não é o turno da noite — é a máquina não parada

Ponto fácil de errar, e proibido repetir errado: o objetivo da gestão **não** é produzir fora do horário. É **manter o ativo em uso, em qualquer horário**.

O gestor prefere ver o **operador parado observando a máquina rodando** do que ver a **máquina parada** consecutivamente. O inimigo é a máquina parada, não o relógio. A fila magazinada interessa porque reduz as paradas entre programas — o ganho existe às dez da manhã tanto quanto às duas da madrugada.

> **Proibido**, em qualquer material derivado: "produção fora do turno", "rodar a noite inteira", "produção fora do expediente", "erro noturno" como justificativa do valor.

### 6.2 A assimetria

O ganho da fila magazinada (mais hora-máquina, menos parada entre programas) vai para a **gestão**. O custo — horas de edição, desgaste, responsabilidade pessoal se algo der errado numa execução desacompanhada — recai sobre **quem prepara**. No caso do programador CAM soma-se outro custo: a preparação manual consome o tempo que deveria ir para programar, a função pela qual ele responde.

Então a gestão cobra fila maior, e quem prepara evita — **racionalmente**, porque a conta pessoal não fecha. Instala-se um atrito crônico em que os dois lados estão certos dentro da própria lógica.

Isso não é problema de pessoas. É problema de ferramenta: **a prática certa está sendo cobrada com o instrumento errado.**

### 6.3 A origem: o Caminho F é o centro, e os demais vieram depois

Registro da intenção original do produto, na voz do Mestre:

A ideia nasceu do incômodo com **exatamente o Caminho F** — preparar a máquina com magazine em sequência. Um processo chato, repetitivo, desgastante e nada produtivo. Somado ao incômodo de **estar travado no Bloco de Notas sabendo que existe tecnologia de fácil alcance para resolver aquilo**.

O que se idealizou primeiro foi modesto e preciso: **um Bloco de Notas melhorado, desenhado exclusivamente para o setor, capaz de executar uma função simples — substituir em múltiplos programas de uma vez.** Pouco esforço de construção, resultado muito acima do que um Bloco de Notas comum entrega.

As demais soluções vieram **depois e por decorrência** — como apoio e suporte àquele núcleo, agregando valor em volta dele.

**O que isso fixa:**

1. O Caminho F é o **centro** do conjunto, não um caminho entre outros.
2. A **substituição em múltiplos programas** é o núcleo funcional — o resto orbita.
3. A ambição original é deliberadamente contida: **um Bloco de Notas do setor**, não uma plataforma. Conversa direto com o §2.5.

### 6.4 O que isso define para o desenho

O Caminho F não é o mais frequente, mas é **o único que a ferramenta pode converter de exceção em rotina**. Os demais caminhos ganham **conveniência**; o F ganha **viabilidade**.

Baixar o custo do F é o que faz a fila magazinada deixar de ser algo que se evita e passar a ser algo que se faz — sem que ninguém precise ser convencido.

---

## Etapa 7 — Montar a sequência digitando no painel da máquina

> **Este é o segundo trabalho manual do Caminho F, e nunca havia sido documentado.** Todo o esforço das etapas anteriores acontece no computador. Este acontece no painel da máquina, depois — e tem a mesma natureza: digitação repetitiva que exige atenção alta.

### 7.1 Quando acontece

Depois de editar os múltiplos programas e conferir, com toda a ordem já confirmada. É a hora de "programar na máquina".

### 7.2 O que o operador faz

No menu de programas da máquina, ele cria um **programa simples** — cabeçalho enxuto, poucos comandos, só o necessário para iniciar a execução. Dentro dele, digita **manualmente, linha por linha**, a chamada de cada programa da sequência:

```
M198 P2001;
M198 P2002;
M198 P2003;
...
```

- `M198` — chamar outro programa (subprograma).
- `P` — o prefixo do número do programa. No Fanuc o programa é `O2001`; na chamada, o `P` toma o lugar do `O`.

A ordem das linhas é a ordem de execução da fila.

### 7.3 Como a máquina executa

Ela se posiciona, chega na linha `M198 P2001`, roda o programa `O2001` inteiro, termina, **volta para o programa de sequência**, avança para a linha seguinte `M198 P2002`, e segue. Um programa abaixo do outro, na ordem digitada.

### 7.4 A conferência da sequência

Depois de digitar, o operador repassa — de duas formas:

- **visualmente**, relendo a lista de chamadas; ou
- **simulando na prática**: com a ferramenta acima do ponto zero, roda no vazio e chama **um programa por vez**, para ter certeza de que a sequência está correta.

### 7.5 Por que isso pesa

É digitação manual, linha por linha, código por código, **no painel da máquina** — um teclado que não é feito para digitar texto. Exige atenção, é repetitivo e é improdutivo.

E é **cumulativo**: o operador já gastou a atenção toda editando os programas no computador (Etapas 3 a 5), e agora precisa gastar de novo, no mesmo lote, para montar a chamada. **São dois trabalhos manuais em série, sobre a mesma informação, em dois lugares diferentes.**

### 7.6 A oportunidade — montagem de sequência

O operador seleciona os programas **em ordem** — 1º, 2º, 3º… — e a ferramenta entrega o programa de chamada **já formatado, organizado e com os códigos preenchidos**. Restaria apenas enviar para a máquina e executar.

**Nenhuma ferramenta atual faz isso.**

É a **única oportunidade deste documento que não é "fazer mais rápido o que já se faz"** — é eliminar uma tarefa inteira. As outras aceleram; esta apaga.

### 7.7 O formato precisa ser editável — e isso não é conveniência, é viabilidade

> **Atenção ao ler o §7.2:** `M198 P2001` é um exemplo **do comando Fanuc**.

Cada fabricante e cada linguagem tem a sua própria forma de um programa chamar outro. Um código e sua função **não são os mesmos** de um fabricante para outro.

A consequência é dura: uma ferramenta que gere a sequência num **formato fixo fica inutilizável para todo usuário cujo comando use outro formato**. Não é uma limitação menor — é um **impeditivo total**, para um grupo inteiro de usuários.

**Por isso a opção de editar o formato final é o que torna a função viável.** Ela resolve o problema da diversidade de linguagens de máquina sem exigir que a ferramenta conheça previamente todos os comandos do mercado.

**Requisito geral que sai daqui:** a ferramenta precisa ser **flexível e agnóstica de fabricante**, não presumir um padrão único. Onde houver diferença entre fabricantes, a saída tem que ser **ajustável pelo usuário** — senão a ferramenta trava justamente quem tem uma máquina diferente da que serviu de referência.

**Isso vale além da montagem de sequência: é princípio geral para qualquer função que gere ou interprete código.**

*Pesquisa técnica pendente (não é pergunta ao Mestre): levantar nos manuais a forma de chamada de subprograma por comando (Fanuc, Siemens, Haas, Mazak, Heidenhain) e usar isso como base dos formatos prontos. Ponto específico dentro do Fanuc: `M198` e `M98` não são a mesma chamada — a diferença está em onde o programa chamado reside (memória do comando ou dispositivo externo/DNC).*

### 7.8 Como os arquivos chegam à máquina

**Na maioria dos casos, por rede interna.** O pendrive aparece nas máquinas antigas ou com defeito — é a exceção, não o padrão.

### 7.9 A ordem entre preparar a máquina e preparar os programas é indiferente

**Não existe ordem obrigatória.** O operador pode preparar a máquina primeiro e os programas depois, ou o contrário. O objetivo final é o mesmo: colocar a máquina para rodar.

O que define a ordem é o operador e as ferramentas disponíveis no momento. A lógica natural seria preparar os programas primeiro, mas às vezes é preciso inverter.

> **Mais uma confirmação do §2.1:** o processo não tem sequência fixa nem dentro do computador, nem entre o computador e a máquina.

---

## Consolidação A — Onde o erro acontece, e quem o detecta hoje

| Onde | Caminhos | O que dá errado | Quem detecta hoje |
|---|---|---|---|
| §3.1 — `T`/`H` × magazine | D, F | Ferramenta chamada não é a que está na posição | **A máquina**, na troca |
| §3.2 — Origens | E, F | `G54`/`G55` não correspondem à fixação real | **A máquina**, no primeiro movimento |
| §3.3 — Ordem da fila | F | Programa fora de sequência, salto ou repetição | **Ninguém** — só se manifesta rodando |
| §3.4 — Substituição | todos | Troca a menos, a mais, ou no lugar errado | **Ninguém.** Não deixa rastro (§4.1) |
| §3.6 — Comandos do pós | E, F | Sobrou comando que não serve para aquela máquina | **A máquina** |
| §3.7 — Presença/ausência | C, F | Código proibido passou, ou o obrigatório faltou | **O olho**, se achar no meio do programa |
| §4 — Repetição | D, E, F | Digitação errada em arquivo quase idêntico | **Ninguém** |
| §7.2 — Painel da máquina | F | `P` errado, linha faltando, ordem trocada na chamada | **A simulação em vazio** (§7.4) — se ele fizer |

### As três conclusões

**1. Nenhum erro é detectado por software.** Os verificadores existentes são apenas dois: o olho humano e a própria máquina. Um é caro em tempo e falível; o outro é caro em dinheiro e chega tarde.

**2. Os erros mais perigosos são os que ninguém detecta.** Substituição errada, repetição e ordem da fila não têm verificador nenhum — atravessam a conferência e só aparecem executando.

**3. O único erro com verificador dedicado é o do painel (§7.2), e o verificador é rodar a máquina em vazio.** Ou seja: hoje se gasta **tempo de máquina** para conferir **digitação** — exatamente o recurso que a fila magazinada deveria estar economizando.

---

## Consolidação B — Reversível, irreversível, e a camada do meio

A leitura simples ("é texto, dá para desfazer") está errada. São três camadas, e a do meio é a que explica quase todas as dores.

### Camada 1 — Reversível

A edição **enquanto está aberta**, antes de salvar. `Ctrl+Z` funciona, o arquivo original ainda está no disco. É a única reversibilidade real, e ela dura poucos segundos.

### Camada 2 — Irreversível na prática (mesmo antes de rodar)

**A substituição gravada.** Depois de salvar, o arquivo foi sobrescrito e o Bloco de Notas não guarda o antes. Não há como saber que ali havia outra coisa, a não ser abrindo e reconhecendo o erro pelo próprio conhecimento técnico.

Tecnicamente daria para gerar de novo no CAM — mas isso custa reprocessamento demorado **e apaga junto todas as outras edições já feitas naquele lote.** Na prática, ninguém volta: corrige-se por cima, o que exige **saber que houve erro**.

> **Esta é a camada que explica a Etapa 5.** A revisão exaustiva não existe porque a máquina é perigosa — existe porque **a gravação não deixa rastro**.

### Camada 3 — Irreversível de fato

**O que a máquina executou.** Colisão, ferramenta quebrada, peça perdida, fuso parado. Não voltam atrás em nenhuma hipótese.

### A fronteira que importa

A leitura óbvia coloca a fronteira crítica na **liberação da execução**. Mas o dano já está formado antes disso: no momento da **gravação**, quando a informação anterior desaparece sem registro.

**Consequência para o produto:** proteger só a execução chega tarde. É a **gravação** que precisa deixar rastro — e é daí que sai a diferença entre confiar no processo e ter que revisar tudo de novo.

---

## Apêndice — O que este documento proíbe afirmar

Lista de fechamento para qualquer agente que derive material daqui.

| ❌ Não dizer | ✅ O que é verdade |
|---|---|
| "O operador abre programa por programa só para conferir" | A conferência é **dirigida**: ele já sabe o código; o custo é **localizar** |
| "Produção fora do turno / rodar a noite inteira" | **Máquina não parada, em qualquer horário** (§6.1) |
| "O Bloco de Notas é o gargalo / o vilão" | É **costume**, e ninguém se importa. O que falta é operação em lote e flexibilidade (§2.5) |
| "Edição pontual acontece dezenas de vezes por dia" | É **rara**. O que acontece o tempo todo é **substituir código** (§3.4) |
| "O operador segue este fluxo: 1, 2, 3, 4…" | **Seis caminhos disparados por evento**, sem ordem fixa (§2.1) |
| "Montar fila magazinada é o dia a dia" | O padrão é **ferramenta na posição 1, troca manual** (§2.3) |
| "MVP só Fanuc" como posição de produto | **Agnóstico de fabricante com saída editável** — o contrário trava usuários (§7.7) |
| "O processo termina quando os arquivos vão para a máquina" | Falta a **Etapa 7 inteira** — digitar a sequência no painel |
