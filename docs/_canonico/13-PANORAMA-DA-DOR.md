# 13 — PANORAMA DA DOR (documento canônico)

> **DOCUMENTO CANÔNICO — PROTEGIDO.** Não pode ser alterado sem autorização explícita do Mestre (regra da pasta, `00-LEIA-ME.md`). Canonizado em **03/08/2026** por ordem do Mestre (promovido de `docs/marketing/06-PANORAMA-DA-DOR.md`).
>
> **O que é:** o mapa definitivo do problema real que o FlowNC resolve, na voz de quem o vive. É a **base do posicionamento de marca e da hierarquia de funções**: toda copy, página de vendas, pitch, roteiro, decisão de produto e nova função deve ser derivada e validada contra este documento.
>
> **Quem usa:** qualquer agente, de qualquer natureza (produto, código, design, marketing, monetização). Ao precisar entender "qual problema o sistema resolve", "qual função é a principal" ou "qual narrativa usar", a resposta está aqui — não se reconstrói de histórico, de mockup nem de conhecimento genérico de internet.
>
> **Fonte dos dados:** relato direto de operador CNC em atividade (Rafael, o Mestre — 03/08/2026), cruzado com `02-CONTEXTO-FLOWNC.md`. Dados **primários**, de vivência de chão de fábrica — não pesquisa de mercado. Nenhum agente pode suavizar, "corrigir" ou substituir este relato por conhecimento externo; dúvida se resolve perguntando ao Mestre.
>
> **Regra de leitura:** a **ordem das dores (1→4) é a ordem de relevância** e é decisão travada. Ela determina a narrativa principal, o escopo da estrutura, qual função é a principal (centro do painel) e como as demais se posicionam — derivadas ou complementares. Nenhuma comunicação ou decisão de produto pode inverter essa hierarquia.

---

## Resumo executivo

A preparação de programas CNC tem quatro dores, e elas **não têm o mesmo peso**. A que mais aparece no discurso do mercado — "editar G-code é chato" — é justamente a mais leve. A dor real, a que trava produtividade e gera atrito humano dentro da fábrica, é a **preparação de fila multi-programa**: o trabalho de deixar vários programas prontos para a máquina rodar sozinha, em sequência, trocando de ferramenta por horas. **Essa é a função principal do FlowNC e o ponto central do painel; todas as outras funções são derivadas ou complementares dela.**

Essa dor tem uma característica que nenhum concorrente endereça: **ela é assimétrica**. O ganho da fila longa vai para a gestão (hora-máquina, produtividade, dinheiro). O custo vai para quem prepara — o operador ou o programador CAM, conforme a fábrica (§1.1): horas de edição manual, desgaste, responsabilidade pelo erro. Resultado: a gestão cobra, o operador evita, e o ganho nunca se realiza por completo. Não é um problema de má vontade — é um problema de incentivo desalinhado, causado pela ferramenta errada.

Resolver a preparação em software não é só economizar tempo. É **remover a razão do atrito**.

---

## 1. Como o trabalho acontece hoje

A preparação parte de uma lista de programas em código genérico, gerado por CAM, que precisa ser adequada à máquina que vai executar a usinagem. O G-code é texto simples, mas segue regras e ordem de comandos que variam conforme o fabricante do comando (Fanuc, Siemens, Haas, Mazak, Heidenhain) — o mesmo programa não roda igual em duas máquinas diferentes.

A ferramenta usada para isso, em praticamente toda a indústria, é o **Bloco de Notas do Windows**, apoiado no **Explorador de Arquivos** para localizar os programas. Nenhum dos dois foi feito para o setor. Ambos são genéricos, e é dessa lacuna que nascem as quatro dores a seguir — apresentadas em **ordem de relevância** (da que define o produto à que apenas o complementa).

### 1.1 Quem vive essa rotina — três indivíduos (todos alvo da documentação e do marketing)

**1. O operador/preparador CNC.** Quem está na máquina. Nas fábricas em que a preparação é atribuição dele, é ele quem abre programa por programa no Bloco de Notas e executa tudo o que este documento descreve.

**2. O programador CAM.** Cria os programas de forma **genérica**, de propósito — programar já direcionado a cada máquina custaria muito mais tempo. Quando uma lista entra na fila de ordens para a usinagem, em muitas fábricas a preparação recai sobre **ele mesmo**: o operador não tem acesso, não é designado para a função ou não tem computador disponível. E ele **não** resolve isso no CAM — reabrir o software, reordenar e ajustar o código lá é muito mais trabalhoso, por fatores como o **reprocessamento do código**, que em alguns casos demora bastante. Resultado: o programador faz a adequação **manualmente, no Bloco de Notas**, exatamente como o operador.

**3. A gestão** (dono, gestor, gerente de produção). Não executa a preparação, mas cobra a fila longa e colhe o ganho dela — é o lado que compra o software e o centro da Dor 2.

> **Convenção deste documento:** onde o texto diz "o operador", leia-se **quem executa a preparação** — operador ou programador CAM, conforme a divisão de funções da fábrica. As dores 1, 3 e 4 valem igualmente para os dois; a Dor 2 descreve a relação de ambos com a gestão.

---

## 2. Dor 1 — Fila montada na mão: a dor que define o produto

**Papel: FUNÇÃO PRINCIPAL. É o centro do painel e o núcleo da oferta. Tudo o mais deriva daqui.**

A máquina moderna tem magazine: ela troca de ferramenta e emenda um programa no outro por horas, inclusive fora do turno, sem ninguém olhando. Mas isso só acontece se a fila estiver **perfeitamente coerente** — cada programa chamando a ferramenta certa, na posição certa do magazine, com a origem certa, na ordem certa de execução.

Montar essa coerência hoje significa: abrir programa por programa, no Bloco de Notas, e em cada um deles:

- **alinhar programa e magazine** — fazer os T/H baterem com a ordem de ferramentas fisicamente montada na máquina;
- **ordenar a sequência de execução** — garantir que a fila entre na ordem prevista pela folha de processo, sem salto e sem repetição;
- **adequar origens e cabeçalhos** — G54/G55 e demais referências conforme a fixação real das peças;
- **substituir códigos pontuais** e inserir blocos em posições específicas (ex.: rotação de programa);
- **remover comandos indesejados** injetados pelo pós-processador;
- **verificar códigos de risco** que possam causar colisão, quebra de ferramenta ou movimento não previsto;
- **padronizar sequências** repetidas, para ganhar tempo e uniformizar a qualidade da usinagem.

### 2.1 Tempo e risco de referência (números canônicos — fixados pelo Mestre em 03/08/2026)

| Edição de ~10 programas | Tempo | Risco de erro |
|---|---|---|
| Manual (Bloco de Notas) | **5 a 10 minutos, ou mais** | **Constante e inerente à tarefa.** O erro humano ocasional é estatisticamente inevitável na repetição manual — não é falha de atenção, é fator inegável de estatística. |
| Com o FlowNC | **2 a 4 minutos** | A automação elimina o erro de digitação repetitiva; a validação e a conferência ficam no processo. |

Estes são os números oficiais de **edição** para qualquer copy, pitch ou cálculo. E o ganho não é estático: o **uso contínuo do FlowNC torna a automação cada vez mais ágil** (bibliotecas, modelos e perfis acumulados), enquanto no manual o risco e o esforço se repetem inteiros a cada lote. Nenhum outro número de tempo pode ser usado sem atualizar este documento e o `02-CONTEXTO-FLOWNC.md` §8 juntos.

E, diferente da edição pontual, esse trabalho é **repetitivo, cansativo e sem margem de erro** — a mesma operação mental refeita dezenas de vezes, em arquivos quase idênticos, exatamente a condição em que o cérebro humano mais falha.

### 2.2 Dois desgastes que se somam — e a edição pesa mais

**Editar é a parte mais desgastante.** Exige ação prática e contínua: digitar, raciocinar sobre o efeito de cada alteração, decidir caso a caso e sustentar concentração alta do primeiro ao último arquivo. É trabalho ativo, e a repetição não o torna mais leve — torna mais perigoso, porque a atenção cai justamente onde o erro custa caro.

**Conferir é um desgaste diferente, predominantemente visual** — varrer o programa procurando um código, comparar com a folha de processo, confirmar que nada ficou fora do lugar. Cansa menos por unidade, mas se multiplica: cada programa preparado precisa ser revisto, e o operador ainda revisa o conjunto inteiro antes de liberar a fila.

O ponto é que **os dois se somam, e o segundo só existe porque o primeiro foi manual**. Para deixar a máquina rodando horas sem ninguém por perto, o operador precisa de **confiança absoluta** de que não passou nada. Como a edição foi feita à mão, essa confiança não vem do processo — vem de revisar de novo. Abrir tudo outra vez, reler os T/H, reconferir as origens.

A verificação extra não é excesso de zelo: é o único jeito de compensar uma ferramenta que **não valida nada**. O Bloco de Notas não compara antes/depois, não avisa conflito, não confere sequência. Cada erro só aparece na máquina — quando já custou ferramenta, peça ou tempo de fuso parado.

Na prática, sobram duas opções ruins: **gastar mais tempo ainda conferindo**, ou **aceitar o risco** e deixar a máquina rodar com dúvida. E é daí que nasce a terceira escolha, a mais comum de todas — descrita na Dor 2.

**O que destrava:** preparar a fila inteira de uma vez, com validação automática, comparação antes/depois e relatório do que mudou. A confiança passa a vir do processo, não da revisão manual. O tempo cai conforme a tabela §2.1.

---

## 3. Dor 2 — A assimetria: quem ganha com a fila longa não é quem paga por ela

**Papel: ARGUMENTO DECISOR. É a camada crítica que nasce da Dor 1 — o motivo econômico e humano que fecha a venda com quem paga. Não é uma função do painel; é a consequência que a função principal elimina.**

Esta é a camada que ninguém documenta, e é a mais valiosa deste material.

**Do lado da gestão**, a fila longa é excelente e obviamente desejável. Mais horas-máquina por turno, produção fora do horário, melhor aproveitamento de um ativo que custou centenas de milhares de reais. Gestores, coordenadores e líderes sabem disso — e por isso **incentivam e cobram** o operador, de forma recorrente, para que prepare filas maiores.

**Do lado de quem prepara** — o operador ou o programador CAM (§1.1) —, a mesma prática significa: mais programas para abrir um a um, mais edição manual, mais conferência, mais desgaste — e mais responsabilidade pessoal se algo passar batido durante a noite. No caso do programador, ainda soma outro custo: a preparação manual consome o tempo que deveria estar indo para **programar** — a função pela qual ele responde. O ganho de produtividade vai para o resultado da empresa; o custo do esforço vai para uma pessoa só.

**O resultado previsível:** o operador evita a preparação longa. Não por preguiça ou má vontade, mas porque a conta, para ele, não fecha. A cobrança se repete, a resistência se repete, e instala-se um **clima de não cooperação** entre chão de fábrica e gestão — em que os dois lados estão certos dentro da própria lógica.

E o prejuízo é duplo:

1. **A produtividade prometida não se realiza.** A máquina que poderia virar o turno rodando fica parada esperando alguém liberar o próximo programa.
2. **A relação se desgasta.** Um ponto recorrente de atrito, revisitado a cada lote, sobre algo que ninguém consegue resolver conversando — porque não é um problema de pessoas.

> **É um problema de ferramenta.** A prática certa está sendo cobrada com o instrumento errado. Enquanto preparar uma fila custar horas de trabalho manual desgastante, nenhuma cobrança, meta ou treinamento vai fazer o operador querer fazer isso todo dia.

### 3.1 Por que isso é o argumento comercial mais forte

Quem compra o software é o dono, o gestor ou o gerente de produção. Quem usa é o operador ou o programador CAM (ver §1.1 e `02-CONTEXTO-FLOWNC.md` §5). A assimetria da Dor 2 é a **única narrativa que fala com todos ao mesmo tempo, sem trair nenhum deles**:

| | O que o FlowNC entrega | O que muda de verdade |
|---|---|---|
| **Operador** | Fila preparada em minutos, com validação e conferência automática | Sai o desgaste, sai o medo de errar, sai a revisão dupla. O pedido do gestor deixa de ser um fardo. |
| **Programador CAM** | A adequação sai do Bloco de Notas — sem reabrir o CAM nem reprocessar código | O programa genérico continua valendo; a preparação deixa de roubar o tempo de programação. |
| **Gestor** | A fila longa passa a ser executada de fato, não só cobrada | Ganha as horas-máquina que já queria, sem precisar pressionar ninguém. |
| **Empresa** | Padronização, rastreabilidade e menos erro na máquina | Menos quebra de ferramenta, menos retrabalho, menos fuso parado. |

**A frase que resume a proposta de valor:** *o gestor não precisa cobrar mais. Precisa tornar possível.*

Repare que isso posiciona o produto como **resolvedor de um conflito interno**, não como mais uma ferramenta de produtividade. É um território de comunicação que nenhum concorrente ocupa — porque exige ter estado dos dois lados do chão de fábrica para enxergar.

---

## 4. Dor 3 — Lista cega: o conteúdo só aparece depois de abrir

**Papel: FUNÇÃO DERIVADA. Sustenta a função principal — é a camada de decisão que antecede a preparação da fila. No painel, serve à Dor 1; na comunicação, é a abertura de reconhecimento imediato.**

Antes de decidir qualquer coisa, o operador precisa saber *o que tem dentro* de cada programa. E não tem como saber sem abrir.

O Explorador do Windows lista nome, data de modificação, tamanho e tipo — **metadados de arquivo**. Nenhum deles informa o que importa na preparação: qual origem o programa usa (G54/G55), quais ferramentas chama (T/H), se tem rotação ativa, se contém código de risco, qual o número do programa ou o comentário de cabeçalho — **metadados de processo**.

Daí nasce uma rotina invisível e cara: o operador abre o programa, procura um código, confirma um valor e fecha — **sem alterar nada**, programa a programa, lote a lote. Uma verificação que deveria custar um relance de olho na lista custa um ciclo completo de abrir, ler, rolar e fechar.

Ninguém trata isso como problema porque ninguém percebeu que é um: o Explorer sempre foi assim, e o setor se acostumou a pagar o pedágio. Mas a informação já está dentro do arquivo — só não está exposta onde a decisão é tomada.

**O que destrava:** exibir o conteúdo técnico direto na lista, em colunas, sem abrir nada. O operador bate o olho e decide: este precisa de ajuste, este não. Abrir vira exceção, não rotina.

---

## 5. Dor 4 — Edição pontual: frequente, mas leve (e é importante dizer isso)

**Papel: FUNÇÃO COMPLEMENTAR. Hábito diário que mantém o software aberto — conquista o uso, não fecha a venda. Nunca aparece como promessa central.**

É o uso mais comum do dia a dia: trocar um código, corrigir um valor, ajustar uma linha. Acontece o tempo todo — inclusive para consertar erro de digitação vindo do CAM, quando reprocessar o programa inteiro custa mais caro do que abrir e corrigir na mão.

**Essa não é a dor grave, e o material de vendas não deve tratá-la como se fosse.** Editar um programa é tarefa simples, rápida e que o operador domina. Vender "edição de G-code mais fácil" ataca o sintoma mais leve e soa como conversa de quem nunca trabalhou na máquina — perde credibilidade justamente com quem entende do assunto.

O valor aqui é de **conveniência e volume**: fazer bem, com segurança e sem fricção, aquilo que o operador já faz dezenas de vezes por dia. É a porta de entrada do produto, o hábito diário que mantém o software aberto — não o argumento de compra.

**O que destrava:** ser o editor do dia a dia — construído para chão de fábrica, não um editor de texto genérico adaptado. Conquista o uso; não fecha a venda.

---

## 6. Hierarquia de relevância (decisão travada — referência para produto e copy)

| # | Dor | Papel no produto | Papel na venda |
|---|---|---|---|
| 1 | **Fila montada na mão** | **Função principal — centro do painel** | O núcleo da oferta. Onde está o tempo, o risco e o desgaste. |
| 2 | **A assimetria** | Consequência que a função principal elimina | O argumento que fecha a venda com quem paga. Território exclusivo. |
| 3 | **Lista cega** | Função derivada — sustenta a Dor 1 | Dor "aha!" — ninguém percebeu, todo mundo reconhece na hora. Ótima abertura. |
| 4 | **Edição pontual** | Função complementar — hábito diário | Sustenta o uso; **não** é argumento de compra. |

**Regra de uso na comunicação:** abrir pela Dor 3 (reconhecimento imediato), aprofundar na Dor 1 (o trabalho pesado — a função principal), fechar na Dor 2 (o motivo econômico e humano). A Dor 4 aparece como recurso, nunca como promessa central. Toda peça fala com os **três indivíduos do §1.1** — operador, programador CAM e gestão — sem trair nenhum deles.

**Regra de uso no produto:** toda nova função ou melhoria se posiciona nesta hierarquia antes de ser especificada — serve à Dor 1 diretamente, deriva dela (Dor 3) ou a complementa (Dor 4). Função que não se encaixa em nenhum papel precisa de justificativa própria aprovada pelo Mestre.

---

## 7. O que não dizer

- ❌ **"Editar G-code ficou mais fácil"** — ataca a dor mais leve e soa amador para quem é do ramo.
- ❌ **Culpar o operador** por não montar filas longas ("falta de organização", "resistência a mudança"). O relato mostra o contrário: a escolha dele é racional diante da ferramenta que tem. Copy que soe como cobrança perde o usuário.
- ❌ **Prometer eliminar a conferência.** O que muda é *de onde vem a confiança* — do processo, não da revisão manual. Operador não compra promessa de "confie e não olhe".
- ❌ **Descrever o produto como "editor em lote"** — a categoria oficial é **Editor CNC**; edição em lote é diferencial/feature (`08-DECISOES.md` #16).

---

## 8. Ganchos de copy derivados (matéria-prima, não texto final)

- *"O magazine roda sozinho. A preparação, não."*
- *"O gargalo nunca foi a sua máquina. Era o Bloco de Notas."*
- *"Seu operador não está resistindo. Está protegendo o próprio turno."*
- *"Você não precisa cobrar fila maior. Precisa torná-la possível."*
- *"Abrir programa só para conferir um código é trabalho que não vira peça."*
- *"A máquina podia virar o turno rodando. Ela está esperando texto."*
