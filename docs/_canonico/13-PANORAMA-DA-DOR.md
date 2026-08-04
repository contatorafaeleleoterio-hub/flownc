# 13 — PANORAMA DA DOR (documento canônico)

> **DOCUMENTO CANÔNICO — PROTEGIDO.** Não pode ser alterado sem autorização explícita do Mestre (regra da pasta, `00-LEIA-ME.md`). Canonizado em **03/08/2026**; **refundado em 04/08/2026** por ordem do Mestre, após a sessão de descoberta que derrubou premissas centrais da versão anterior.
>
> **O que é:** o mapa de **onde dói e por quê** — a base do posicionamento de marca e da hierarquia de funções. Toda copy, página de vendas, pitch, roteiro, decisão de produto e nova função deve ser derivada e validada contra este documento.
>
> **Relação com o `14`:** `14-ROTINA-REAL-DO-OPERADOR.md` responde **"o que acontece"** (o processo, os seis caminhos, as ações, os números). Este documento responde **"onde dói"** e deriva dali. **Divergência entre os dois → o `14` vence**, e este é corrigido.
>
> **Quem usa:** qualquer agente, de qualquer natureza (produto, código, design, marketing, monetização). Ao precisar entender "qual problema o sistema resolve", "qual função é a principal" ou "qual narrativa usar", a resposta está aqui — não se reconstrói de histórico, de mockup nem de conhecimento genérico de internet.
>
> **Fonte dos dados:** relato direto de operador CNC em atividade (Rafael, o Mestre — 03 e 04/08/2026), consolidado em `14-ROTINA-REAL-DO-OPERADOR.md`. Dados **primários**, de vivência de chão de fábrica — não pesquisa de mercado. Nenhum agente pode suavizar, "corrigir" ou substituir este relato por conhecimento externo; dúvida se resolve perguntando ao Mestre.
>
> **Regra de leitura:** a **ordem das dores (1→5) é a ordem de relevância**. Ela determina a narrativa principal, qual função é a principal (centro do painel) e como as demais se posicionam. Nenhuma comunicação ou decisão de produto pode inverter essa hierarquia sem autorização do Mestre.

---

## Resumo executivo

A preparação de programas CNC tem cinco dores, e elas **não têm o mesmo peso**. A que mais aparece no discurso do mercado — "editar G-code é chato" — é justamente a mais leve, e a menos frequente do que se imaginava.

A dor real é a **preparação de fila multi-programa com magazine montado**: deixar vários programas prontos para a máquina emendar um no outro sozinha. **Essa é a função principal do FlowNC e o ponto central do painel.**

Três correções essenciais em relação a qualquer material anterior:

1. **Esse trabalho não é o dia a dia.** O workflow padrão do chão de fábrica roda com a ferramenta na posição 1 e troca manual — sem magazine. A fila magazinada só acontece por **designação**, e é evitada justamente porque custa caro (`14` §2.3, §6).
2. **A dor tem uma segunda metade nunca documentada.** Depois de editar os programas no computador, o operador ainda **digita manualmente no painel da máquina** o programa que chama um após o outro, linha por linha (`14` §7).
3. **O que a gestão quer não é produção noturna.** É **máquina não parada, em qualquer horário** (`14` §6.1).

Essa dor tem uma característica que nenhum concorrente endereça: **ela é assimétrica**. O ganho da fila vai para a gestão. O custo vai para quem prepara. Resultado: a gestão cobra, quem prepara evita, e o ganho nunca se realiza.

Resolver a preparação em software não é só economizar tempo. É **remover a razão do atrito**.

---

## 1. Como o trabalho acontece hoje

A preparação parte de uma lista de programas em código genérico, gerado por CAM, que precisa ser adequada à máquina que vai executar a usinagem. O G-code é texto simples, mas segue regras e ordem de comandos que variam conforme o fabricante do comando (Fanuc, Siemens, Haas, Mazak, Heidenhain) — o mesmo programa não roda igual em duas máquinas diferentes.

A ferramenta usada para isso, em praticamente toda a indústria, é o **Bloco de Notas do Windows**, apoiado no **Explorador de Arquivos**.

> **Cuidado obrigatório com o enquadramento.** O Bloco de Notas **não é vivido como sofrimento** pelo operador. É costume estabelecido, e para a edição pontual ele dá conta — ninguém se importa de usá-lo. O que falta não é conforto: é **operação em lote** e **flexibilidade de formato**. Tratar o Bloco de Notas como vilão soa falso para quem é do ramo (`14` §2.5).

### 1.1 O processo não é linear

Não existe uma sequência única que todo programa percorre. Existem **seis caminhos disparados por evento** — A (nada a fazer) · B (correção pontual) · C (conferência dirigida) · D (realinhamento de ferramentas) · E (mudança de máquina) · F (fila magazinada). Detalhamento completo em `14` §2.2.

**Na maioria dos dias o caminho é A: o programa chega pronto e não há o que fazer.** Um editor é útil em cerca de **30 a 40% do tempo**; o resto já está padronizado. Varia de fábrica para fábrica.

Toda comunicação precisa respeitar isso. Prometer que o FlowNC "resolve o dia inteiro" do operador é falso e perde credibilidade.

### 1.2 Quem vive essa rotina — três indivíduos (todos alvo da documentação e do marketing)

**1. O operador/preparador CNC.** Quem está na máquina. Nas fábricas em que a preparação é atribuição dele, é ele quem executa tudo o que este documento descreve.

**2. O programador CAM.** Cria os programas de forma **genérica**, de propósito — programar já direcionado a cada máquina custaria muito mais tempo. Quando uma lista entra na fila de ordens, em muitas fábricas a preparação recai sobre **ele mesmo**: o operador não tem acesso, não é designado ou não tem computador disponível. E ele **não** resolve no CAM — reabrir e reprocessar o código lá demora demais. Resultado: faz a adequação **manualmente, no Bloco de Notas**, exatamente como o operador.

**3. A gestão** (dono, gestor, gerente de produção). Não executa a preparação, mas cobra a fila e colhe o ganho dela — é o lado que compra o software e o centro da Dor 2.

> **Convenção deste documento:** onde o texto diz "o operador", leia-se **quem executa a preparação** — operador ou programador CAM, conforme a divisão de funções da fábrica.

---

## 2. Dor 1 — Fila magazinada montada na mão: a dor que define o produto

**Papel: FUNÇÃO PRINCIPAL. É o centro do painel e o núcleo da oferta. Tudo o mais deriva daqui.**

A máquina com magazine troca de ferramenta e emenda um programa no outro por horas, sem ninguém olhando. Mas isso só acontece se a fila estiver **perfeitamente coerente** — cada programa chamando a ferramenta certa, na posição certa do magazine, com a origem certa, na ordem certa de execução.

**Esse não é o modo padrão de trabalho.** No dia a dia o operador roda com a ferramenta na posição 1 e troca manualmente. Montar a fila magazinada acontece por **designação** — e é exatamente o que ele evita, pelo motivo da Dor 2.

Montar essa coerência hoje significa, para cada programa do lote:

- **alinhar programa e magazine** — fazer os `T`/`H` baterem com a ordem de ferramentas fisicamente montada na máquina;
- **ordenar a sequência de execução** — sem salto e sem repetição;
- **adequar origens e cabeçalhos** — `G54`/`G55` conforme a fixação real das peças;
- **substituir códigos** e inserir blocos em posições específicas (ex.: rotação de programa);
- **remover comandos indesejados** injetados pelo pós-processador;
- **verificar códigos de risco** que possam causar colisão, quebra de ferramenta ou movimento não previsto;
- **padronizar sequências** repetidas, para uniformizar a qualidade da usinagem.

### 2.1 A ação central é substituir — e ela é irrevogável

Entre todas as ações acima, **substituir código é a que faz tudo acontecer**. É a mais usada, de longe, e a que efetivamente transforma o programa. As outras existem ao redor dela.

E ela é **irrevogável**: uma vez gravada, não há como saber que ali havia outra coisa, a não ser abrindo de novo e reconhecendo o erro pelo próprio conhecimento técnico. O Bloco de Notas não guarda o antes.

> Isso desloca a fronteira do risco. O dano não se forma quando a máquina executa — se forma **na gravação**, quando a informação anterior desaparece sem registro (`14` Consolidação B).

### 2.2 Tempo e risco de referência (números canônicos — fixados em 03/08/2026, tamanho de lote corrigido em 04/08/2026)

**Tamanho real do lote: 6 a 10 programas.** Dobra para **12 a 20** quando a máquina usina duas peças ao mesmo tempo (uma em `G54`, outra em `G55`) — o mesmo conjunto existe duas vezes, com uma única diferença sistemática entre as metades.

| Edição de um lote de ~10 programas | Tempo | Risco de erro |
|---|---|---|
| Manual (Bloco de Notas) | **5 a 10 minutos, ou mais** | **Constante e inerente à tarefa.** O erro humano ocasional é estatisticamente inevitável na repetição manual — não é falha de atenção. |
| Com o FlowNC | **2 a 4 minutos** | A automação elimina o erro de digitação repetitiva; a validação e a conferência ficam no processo. |

O ganho não é estático: o **uso contínuo torna a automação cada vez mais ágil** (bibliotecas, modelos e perfis acumulados), enquanto no manual o esforço se repete inteiro a cada lote.

> Nenhum outro número de tempo ou de tamanho de lote pode ser usado sem atualizar este documento, o `14` §4.3–4.4 e o `02-CONTEXTO-FLOWNC.md` §8 **juntos**.

### 2.3 Dois desgastes que se somam — e a edição pesa mais

**Editar é a parte mais desgastante.** Exige ação prática e contínua: digitar, raciocinar sobre o efeito de cada alteração, decidir caso a caso e sustentar concentração alta do primeiro ao último arquivo. A repetição não torna mais leve — torna mais perigoso, porque a atenção cai justamente onde o erro custa caro.

**Conferir é um desgaste diferente, predominantemente visual** — varrer o programa procurando um código, comparar com a folha de processo, confirmar que nada ficou fora do lugar. Cansa menos por unidade, mas se multiplica.

O ponto é que **os dois se somam, e o segundo só existe porque o primeiro foi manual**.

### 2.4 A revisão total nasce da ausência de supervisão, não do volume

Correção importante em relação a qualquer material anterior: **o que dispara a revisão exaustiva não é a quantidade de edições. É o fato de ninguém estar olhando quando o código executa.**

No workflow padrão, o operador está presente entre um programa e o próximo — um erro aparece na hora, e o custo fica contido. Nos caminhos D e E, a conferência acontece **na própria máquina, na hora de rodar**; não há revisão separada no computador.

É só na fila magazinada, com a máquina emendando programas sozinha, que ele precisa de **confiança absoluta**. E como a edição foi feita à mão e a gravação não deixou rastro, essa confiança não pode vir do processo — só de revisar tudo outra vez.

Na prática, sobram duas opções ruins: **gastar mais tempo ainda conferindo**, ou **aceitar o risco**. E daí nasce a terceira escolha, descrita na Dor 2.

**O que destrava:** preparar a fila inteira de uma vez, com validação automática, comparação antes/depois e registro do que mudou. A confiança passa a vir do processo, não da revisão manual.

---

## 3. Dor 2 — A assimetria: quem ganha com a fila não é quem paga por ela

**Papel: ARGUMENTO DECISOR. É a camada crítica que nasce da Dor 1 — o motivo econômico e humano que fecha a venda com quem paga. Não é uma função do painel; é a consequência que a função principal elimina.**

Esta é a camada que ninguém documenta, e é a mais valiosa deste material.

### 3.1 O que a gestão quer é máquina não parada — em qualquer horário

**Correção obrigatória de enquadramento.** O objetivo da gestão **não** é produzir fora do expediente. É **manter o ativo em uso, a qualquer hora**.

O gestor prefere ver o **operador parado observando a máquina rodando** do que ver a **máquina parada** consecutivamente. O inimigo é a máquina parada, não o relógio. A fila magazinada interessa porque reduz as paradas entre programas — o ganho existe às dez da manhã tanto quanto às duas da madrugada.

Gestores, coordenadores e líderes sabem disso — e por isso **incentivam e cobram** o operador, de forma recorrente, para que prepare filas maiores.

### 3.2 O custo cai todo do outro lado

**Para quem prepara** — o operador ou o programador CAM (§1.2) —, a mesma prática significa: mais programas para abrir, mais edição manual, mais conferência, mais desgaste — e mais responsabilidade pessoal se algo passar batido numa execução desacompanhada. E ainda a **segunda metade do trabalho**, a digitação da sequência no painel (Dor 3).

No caso do programador, soma-se outro custo: a preparação manual consome o tempo que deveria estar indo para **programar** — a função pela qual ele responde.

O ganho de produtividade vai para o resultado da empresa; o custo do esforço vai para uma pessoa só.

### 3.3 O resultado previsível

O operador evita a preparação magazinada. Não por preguiça, mas porque a conta, para ele, não fecha. E aqui está o ponto que amarra tudo: **evitar não é um ato excepcional — é o workflow padrão.** Rodar com a ferramenta na posição 1 já é "não montar a fila". O estado natural do chão de fábrica é o de menor esforço e menor risco pessoal; sair dele exige uma ordem.

A cobrança se repete, a resistência se repete, e instala-se um **clima de não cooperação** entre chão de fábrica e gestão — em que os dois lados estão certos dentro da própria lógica.

O prejuízo é duplo:

1. **A produtividade prometida não se realiza.** A máquina que poderia estar rodando fica parada esperando alguém liberar o próximo programa.
2. **A relação se desgasta.** Um ponto recorrente de atrito, revisitado a cada lote, sobre algo que ninguém consegue resolver conversando.

> **É um problema de ferramenta.** A prática certa está sendo cobrada com o instrumento errado. Enquanto preparar uma fila custar horas de trabalho manual desgastante, nenhuma cobrança, meta ou treinamento vai fazer o operador querer fazer isso.

### 3.4 Por que isso é o argumento comercial mais forte

Quem compra é o dono, o gestor ou o gerente de produção. Quem usa é o operador ou o programador CAM. A assimetria é a **única narrativa que fala com todos ao mesmo tempo, sem trair nenhum deles**:

| | O que o FlowNC entrega | O que muda de verdade |
|---|---|---|
| **Operador** | Fila preparada em minutos, com validação e registro do que mudou | Sai o desgaste, sai o medo de errar, sai a revisão dupla. O pedido do gestor deixa de ser um fardo. |
| **Programador CAM** | A adequação sai do Bloco de Notas — sem reabrir o CAM nem reprocessar código | O programa genérico continua valendo; a preparação deixa de roubar o tempo de programação. |
| **Gestor** | A fila passa a ser executada de fato, não só cobrada | Ganha as horas-máquina que já queria, sem precisar pressionar ninguém. |
| **Empresa** | Padronização, rastreabilidade e menos erro na máquina | Menos quebra de ferramenta, menos retrabalho, menos fuso parado. |

**A frase que resume a proposta de valor:** *o gestor não precisa cobrar mais. Precisa tornar possível.*

Isso posiciona o produto como **resolvedor de um conflito interno**, não como mais uma ferramenta de produtividade. É um território que nenhum concorrente ocupa — porque exige ter estado dos dois lados do chão de fábrica para enxergar.

---

## 4. Dor 3 — A sequência digitada à mão no painel da máquina

**Papel: FUNÇÃO NOVA, derivada da Dor 1. É a segunda metade do trabalho pesado, e a única dor deste documento que se elimina por completo em vez de acelerar.**

Dor descoberta em 04/08/2026 e ausente de todo material anterior.

Depois de editar os programas e conferir tudo, o trabalho **não acabou**. Falta programar a sequência **na máquina** — e isso é feito digitando, linha por linha, no painel.

No menu de programas do comando, o operador cria um programa simples e digita manualmente a chamada de cada programa da fila:

```
M198 P2001;
M198 P2002;
M198 P2003;
```

A máquina roda o primeiro, volta, avança para a linha seguinte, roda o próximo — na ordem digitada. Depois, o operador ainda repassa a sequência, visualmente ou **rodando em vazio com a ferramenta acima do ponto zero, chamando um programa por vez**.

**Por que isso pesa:** é digitação manual, código por código, num teclado que não foi feito para digitar texto. E é **cumulativo** — o operador já gastou toda a atenção editando no computador, e agora gasta de novo, no mesmo lote, em outro lugar. **São dois trabalhos manuais em série sobre a mesma informação.**

**O que destrava:** o operador seleciona os programas em ordem e a ferramenta entrega o programa de chamada **já formatado e preenchido** — restando apenas enviar e executar. **Nenhuma ferramenta do mercado faz isso.**

> **Requisito inegociável dessa função:** o formato final precisa ser **editável pelo usuário**. `M198 P____` é sintaxe **Fanuc**; cada fabricante chama subprograma à sua maneira. Formato fixo torna a função **inútil** para todo usuário de outro comando — não é limitação menor, é impeditivo total. Ver `14` §7.7.

---

## 5. Dor 4 — Conferência dirigida: sei o código, não sei onde ele está

**Papel: FUNÇÃO DERIVADA. Sustenta a Dor 1 e resolve o Caminho C — o segundo caminho mais custoso depois do F.**

> **Esta dor substitui a antiga "Lista cega".** A formulação anterior — "o operador abre programa por programa só para conferir e fecha sem alterar nada" — foi **negada pelo operador** e não pode ser reutilizada em nenhum material.

O que realmente acontece: o operador precisa rodar uma operação específica, e nessa operação **um determinado código não pode existir em hipótese alguma** — ou, ao contrário, precisa obrigatoriamente existir. Então ele abre o programa para verificar.

**A distinção é decisiva.** Ele **não** abre para descobrir o que tem dentro. Ele **já sabe** o que está procurando. O custo não está no "abrir" — está no **localizar**:

- o código pode estar no meio de um programa com muitas linhas, e ele tem que caçar;
- raramente é um arquivo só — costuma ser **2, 4, 6 ou mais programas**, cada um com a mesma caçada repetida.

**O que destrava:** responder com certeza, sobre o lote inteiro, se um código existe ou não existe — **e onde**. Presença/ausência sem posição resolve metade do problema: o operador ainda precisa ir até lá.

---

## 6. Dor 5 — Edição pontual: leve e menos frequente do que parece

**Papel: FUNÇÃO COMPLEMENTAR. Conquista o uso, não fecha a venda. Nunca aparece como promessa central.**

Trocar um código, corrigir um valor, ajustar uma linha porque o programador esqueceu ou errou um parâmetro. Acontece — inclusive para consertar erro vindo do CAM, quando reprocessar o programa inteiro custa mais caro do que abrir e corrigir na mão.

> **Correção em relação a material anterior:** esta dor **não** acontece "dezenas de vezes por dia" e **não** é o uso mais comum do produto. É **rara e específica** (`14` §2.2, Caminho B). Não confundir com **substituir código** (§2.1), que é a operação corrente do trabalho — coisas diferentes.

**Essa não é a dor grave, e o material de vendas não deve tratá-la como se fosse.** Editar um programa é tarefa simples, rápida e que o operador domina. Vender "edição de G-code mais fácil" ataca o sintoma mais leve e soa como conversa de quem nunca trabalhou na máquina.

**O que destrava:** ser o editor do dia a dia — familiar como o Bloco de Notas, porém construído para o setor. Conquista o uso; não fecha a venda.

---

## 7. Hierarquia de relevância (referência para produto e copy)

| # | Dor | Papel no produto | Papel na venda |
|---|---|---|---|
| 1 | **Fila magazinada montada na mão** | **Função principal — centro do painel** | O núcleo da oferta. Onde está o tempo, o risco e o desgaste. |
| 2 | **A assimetria** | Consequência que a função principal elimina | O argumento que fecha a venda com quem paga. Território exclusivo. |
| 3 | **Sequência digitada no painel** | Função nova — montagem de sequência | A única tarefa que **desaparece** em vez de acelerar. Prova de que ninguém mais olhou para o problema inteiro. |
| 4 | **Conferência dirigida** | Função derivada — sustenta a Dor 1 | Reconhecimento imediato de quem é do ramo: "achar aquele código em seis arquivos". |
| 5 | **Edição pontual** | Função complementar — hábito | Sustenta o uso; **não** é argumento de compra. |

**Regra de uso na comunicação:** abrir pela Dor 4 (reconhecimento imediato), aprofundar na Dor 1 (o trabalho pesado — a função principal), mostrar a Dor 3 como prova de profundidade, fechar na Dor 2 (o motivo econômico e humano). A Dor 5 aparece como recurso, nunca como promessa central. Toda peça fala com os **três indivíduos do §1.2** sem trair nenhum deles.

**Regra de uso no produto:** toda nova função ou melhoria se posiciona nesta hierarquia antes de ser especificada. Função que não se encaixa em nenhum papel precisa de justificativa própria aprovada pelo Mestre.

**Regra transversal (vale para toda função que gere ou interprete código):** a ferramenta é **agnóstica de fabricante**. Onde a sintaxe variar entre comandos, a saída precisa ser **ajustável pelo usuário**. Presumir um padrão único trava usuários inteiros (`14` §7.7).

---

## 8. O que não dizer

- ❌ **"O operador abre programa por programa só para conferir."** Negado pelo operador. A conferência é **dirigida** — ele já sabe o código; o custo é localizar (§5).
- ❌ **"Produção fora do turno" / "a máquina roda a noite inteira" / "erro noturno".** O objetivo é **máquina não parada, em qualquer horário** (§3.1).
- ❌ **"O Bloco de Notas é o gargalo / o vilão."** É costume, e ninguém se importa de usá-lo. O que falta é operação em lote e flexibilidade (§1).
- ❌ **"Editar G-code ficou mais fácil"** como promessa central — ataca a dor mais leve e soa amador.
- ❌ **"Edição pontual acontece o tempo todo."** É rara. O que acontece o tempo todo é **substituir código** (§6).
- ❌ **Apresentar o trabalho como fluxo linear** ("passo 1, 2, 3, 4"). São **seis caminhos disparados por evento** (§1.1).
- ❌ **Tratar a fila magazinada como o dia a dia.** O padrão é ferramenta na posição 1 com troca manual (§2).
- ❌ **Culpar o operador** por não montar filas ("falta de organização", "resistência a mudança"). A escolha dele é racional (§3.3).
- ❌ **Prometer eliminar a conferência.** O que muda é *de onde vem a confiança* — do processo, não da revisão manual.
- ❌ **Posicionar o produto como "só Fanuc"** ou com formato fixo de saída — é impeditivo total para outros comandos (§7).
- ❌ **Descrever o produto como "editor em lote"** — a categoria oficial é **Editor CNC**; edição em lote é diferencial/feature (`08-DECISOES.md` `#16`).

### 8.1 Advertência de produto — irrevogabilidade sem rastro

A ação mais usada do produto (**substituir código**) é **irreversível e não deixa registro do que havia antes**. Isso não é detalhe técnico: é a razão pela qual a revisão manual existe (§2.4).

Qualquer decisão de arquitetura que mantenha a gravação sem rastro precisa ser tomada **sabendo disso** — e qualquer comunicação que prometa segurança precisa ser honesta sobre o que é e o que não é reversível.

---

## 9. Ganchos de copy derivados (matéria-prima, não texto final)

Todos verificados contra o `14`. Os ganchos da versão anterior que se apoiavam em premissas derrubadas foram removidos.

- *"O magazine emenda os programas sozinho. Quem monta a fila, não."*
- *"Seu operador não está resistindo. A conta, para ele, não fecha."*
- *"Você não precisa cobrar fila maior. Precisa torná-la possível."*
- *"O ganho é da fábrica. O custo é de uma pessoa só."*
- *"Máquina parada não tem hora ruim."*
- *"Você sabe qual código procura. Só não sabe em qual dos seis arquivos ele está."*
- *"Terminou de editar. Agora digita tudo de novo, no painel."*
- *"Salvou por cima. E agora, como você sabe o que tinha ali antes?"*
