# CONTEXTO-FLOWNC — Fonte de verdade única (ler isto primeiro)
> **FONTE ÚNICA DA VERDADE — PAINEL.** O contrato visual é `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (refinado aprovado 24/06/2026). Os tokens/componentes vêm de `docs/_canonico/03-DESIGN-SYSTEM.html`, alinhado a esse mockup. Qualquer divergência (app, doc ou outro HTML) é dívida a quitar contra este par. Material anterior vive em `_descarte/` e **não deve ser consultado nem implementado**.

> **★ REGRA DE FIDELIDADE VISUAL (inegociável — qualquer nova implementação, a qualquer momento):** todo código da parte visual e toda edição de design devem ser **fiéis ao contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e às regras do Design System `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04-DESIGN-SYSTEM.md`)**. **Proibido "port aproximado":** se o código divergir do contrato/DS em layout, espaçamento, cor, tipografia, componente, estado ou comportamento, é **defeito a corrigir contra o contrato/DS** — não variação aceitável. Antes de fechar qualquer tarefa visual, conferir **item a item**. Mudou o contrato? Re-sincronizar o app na mesma leva.

> **Para a IA/agente:** este é o **único documento de contexto** do projeto (fonte da verdade). Ao iniciar uma sessão, leia **apenas** este arquivo + `HANDOFF.md` (e o `CLAUDE.md`, que é automático). Não varra o projeto. Só abra outros arquivos quando a tarefa exigir — o §18 diz qual doc abrir para cada assunto. Este documento concentra **o problema, o produto, a experiência desejada e o estado do projeto** — sem detalhes técnicos de código, sem histórico e sem versionamento.
> - **Detalhes técnicos** (estrutura de pastas, caminhos, módulos): `docs/_canonico/07-ARQUITETURA.md`.
> - **Comandos de teste / como rodar:** `CONTRIBUTING.md` (raiz).
> - **Histórico de versões / changelog:** `docs/operacional/HISTORICO-VERSOES.md` (só abrir em tarefa de versionamento).
> - **Contrato visual:** o painel-contrato é **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`** (refinado aprovado 24/06/2026); os tokens/componentes vêm do **design system** `docs/_canonico/03-DESIGN-SYSTEM.html` (HTML = fonte dos tokens) e `docs/_canonico/04-DESIGN-SYSTEM.md`, já alinhado ao mockup. Material anterior em `_descarte/` não serve de base.
> - **Organização da documentação:** contratos protegidos em `docs/_canonico/` (não mudar sem autorização do Mestre — ver `docs/_canonico/00-LEIA-ME.md`); vivos em `docs/operacional/` e na raiz (`PLAN.md`, `HANDOFF.md`, `CONTRIBUTING.md`); índice em `docs/README.md`.

> **★ COMO O TRABALHO REALMENTE ACONTECE (atualizado 04/08/2026):** a rotina do operador está mapeada em **`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md`** (o processo: seis caminhos, as ações, os números, os pontos de erro) e a dor derivada em **`13-PANORAMA-DA-DOR.md`** (a narrativa e a hierarquia). **Divergência entre este documento e o `14` → o `14` vence.** Antes de especificar qualquer função ou tela, ler o `14` §2 — sem isso, o trabalho é lido como fluxo linear, que é o erro que essa atualização corrigiu em todo o projeto.
>
> ⚠ **A seção de histórico (final deste arquivo) NÃO foi corrigida** — é registro do que aconteceu, não afirmação de verdade atual. Entradas anteriores a 04/08/2026 podem citar premissas hoje derrubadas ("fora do turno", "abrir arquivo por arquivo para conferir", "30 programas"). Não usar o histórico como fonte; usar o `14` e o `13`.

---

## 1. O que é o FlowNC

O **FlowNC** é, **inicialmente**, um **Editor CNC** especializado em **verificação, estabilização e edição em lote de programas** _(categoria = "Editor CNC"; "edição em lote" é o **diferencial**, nunca a categoria — nunca chamar de "editor em lote". Ver § Posicionamento Oficial de Mercado e `08-DECISOES.md` `#16`)_. Ele analisa **múltiplos programas ao mesmo tempo**, faz **alterações em massa**, executa **substituições pontuais** de códigos e garante que os programas fiquem **consistentes e prontos** para envio às máquinas CNC. É um aplicativo **desktop Windows**, **offline**, com gravação segura (atômica + conferência dupla SHA-256, sem backup no app — a fonte de verdade é o PC dos programadores). Faz de uma vez, sobre o lote inteiro, o que hoje só se consegue abrindo arquivo por arquivo no Bloco de Notas.

> **Enquadramento obrigatório** (`13-PANORAMA-DA-DOR.md` §1, `14-ROTINA-REAL-DO-OPERADOR.md` §2.5): o Bloco de Notas **não é vilão nem gargalo**. É costume estabelecido, e para edição pontual dá conta — ninguém se importa de usá-lo. O que falta nele é **operação em lote** e **flexibilidade de formato**. A familiaridade é requisito do produto: o que se substitui é o **esforço**, não o **hábito**.

**Essa é a primeira solução a ser entregue e o foco atual do desenvolvimento** — a base do sistema e o ponto de partida para validar o produto.

**Slogan oficial da marca** (decisão vinculante `08-DECISOES.md` `#17`, 19/07/2026): **"Edição de múltiplos programas, sem medo de errar."** — frase-assinatura em qualquer peça, sempre acompanhando (nunca substituindo) a categoria "Editor CNC". Supera a tagline "Edite múltiplos programas em poucos cliques." (15/07).

### 1.1 Propósito e hierarquia de uso

> Não é regra nem decisão travada. É contexto de origem do produto e uma **abordagem disponível** para quem for escrever a próxima página, roteiro ou campanha. Não obriga nada e não reescreve nada do que está no ar.

**Propósito do FlowNC, em ordem de importância:**

**1º — Preparar a fila magazinada para rodar.** Deixar um conjunto de programas pronto pra entrar em sequência — com os T/H, origens e cabeçalhos batendo com a ordem de ferramentas montada na máquina — de uma vez, em vez de programa por programa. É a finalidade que originou o produto; todo o resto serve a ela. Ancora a prioridade nº 1 de §7 e o foco descrito em §8.

> **Atenção ao dimensionar isto:** montar a fila magazinada **não é o dia a dia** do operador. O workflow padrão roda com a ferramenta na posição 1 e troca manual — sem magazine. A fila magazinada acontece por **designação**, e é justamente o que se evita, porque custa caro (`14` §2.3 e §6). É a dor mais **cara**, não a mais **frequente** — e é a única que a ferramenta converte de exceção em rotina. Quem monta o magazine físico é o operador; o FlowNC prepara os programas dessa montagem e **gera a sequência de chamada** que hoje ele digita à mão no painel (`14` §7).

**2º — Ser o editor do setor no dia a dia.** Editor construído para chão de fábrica — fresador, operador, programador — com as funções essenciais de edição, gestão e padronização de programa. **Familiar como o Bloco de Notas, porém do setor**; não é editor de texto genérico adaptado, e também não se apresenta como substituto de uma ferramenta que o operador rejeitaria (ele não rejeita). Dimensionar com honestidade: um editor é útil em cerca de **30 a 40% do tempo** — o resto do trabalho já está padronizado (`14` §2.4).

**3º — Centralizar o que hoje está espalhado** *(visão de longo prazo — §2 e §4, não escopo atual)*. Códigos, dados e referências que o operador procura em pasta, papel ou memória, a serem reunidos numa interface simples: agilidade, segurança, clareza na decisão e automação do repetitivo.

**Usuário no dia a dia:** operador/preparador/programador de CNC em oficinas e usinagens (chão de fábrica), geralmente **não-técnico em informática**. Idioma: **português do Brasil**.

---

## 2. Visão de longo prazo

O FlowNC **não se limita** à edição em lote. A visão é evoluir para uma **plataforma centralizadora de ferramentas** para operadores, preparadores e programadores CNC — reunindo, num único ambiente, os recursos mais usados no dia a dia da usinagem, para **reduzir perdas de tempo, aumentar a clareza operacional, acelerar decisões** e evitar que o usuário precise recorrer a vários softwares, planilhas, calculadoras ou consultas externas.

O operador deve conseguir **manter o sistema aberto durante o trabalho** e acessar as informações e ferramentas necessárias **com poucos cliques**.

> Em uma frase: *o FlowNC pretende se tornar uma plataforma de produtividade para preparação CNC, centralizando edição, validação, cálculos técnicos e consulta operacional.*

---

## 3. Escopo atual (primeira entrega)
Foco da primeira versão:
- Verificação de programas CNC.
- Edição em lote de múltiplos programas simultaneamente.
- Substituição automática de códigos e trechos de programação.
- Inserção e remoção de comandos padronizados.
- Estabilização e padronização dos programas antes do envio às máquinas.
- Redução de erros operacionais e de programação.
- Aumento da produtividade na preparação de programas.

**Registrado como lacuna conhecida do escopo atual:** a **montagem da sequência de chamada** — o programa que chama um subprograma após o outro (`M198 P____` no Fanuc), hoje **digitado à mão no painel da máquina**, linha por linha. É a segunda metade do trabalho da fila magazinada e a única tarefa do processo que se **elimina** por completo em vez de acelerar. Não está na primeira entrega, mas **não é função futura especulativa**: é etapa real e comprovada da rotina (`14` §7, `13` §4). Ver `docs/PLANEJAMENTO/IDEIA-SEQUENCIADOR-DE-PRODUCAO.md`.

---

## 4. Evolução do produto (funções futuras)

Depois de consolidar a solução inicial, o sistema deve incorporar **gradualmente** novas ferramentas de apoio. Elas ficam **registradas no contexto**, mas com **prioridade secundária** até a conclusão da primeira entrega. **Não devem ser detalhadas, especificadas nem implementadas agora.**

Funções futuras previstas:
- Calculadora de parâmetros de ferramentas.
- Calculadora visual de trigonometria (uso rápido no chão de fábrica).
- Biblioteca de tabelas ISO padronizadas, de fácil acesso.
- Ferramentas auxiliares para programação CNC.
- Ferramentas de apoio à preparação de máquinas.
- Recursos de consulta técnica rápida.
- Centralização de informações usadas no dia a dia da usinagem.
- Outras ferramentas que aumentem produtividade, velocidade e clareza operacional.

**Regra de UI acordada (só isto):** cada função futura **já aparece no menu** como item **visível porém desabilitado / opaco**; ao clicar, mostra **apenas a mensagem "disponível em breve"**. Sem tela, sem lógica, sem parâmetros, sem regra de implementação. No menu, ficam **organizadas por categorias temáticas** (ex.: *Ferramentas* para calculadoras/auxiliares; *Referência* para ISO/consulta técnica/central de informações). A forma final do menu é **decisão do design** — aqui só fica registrado que essas funções existirão e em que tema se encaixam.

> **Objetivo final:** transformar o FlowNC em uma solução completa de suporte ao operador, preparador e programador CNC.

---

## 5. Público-alvo

**Usuários diretos do sistema:** operadores CNC · preparadores de máquinas CNC · programadores CNC.

**Público-alvo principal de aquisição (quem compra):** donos de empresas de usinagem · gestores industriais · gerentes de produção · administradores de fábricas. São eles que sofrem o **impacto financeiro** de: perda de tempo operacional, erros de programação, quebra de ferramentas, colisões de máquina, retrabalho, baixa produtividade e falta de padronização.

> **O critério real de quem compra** (`14` §6.1, `13` §3.1): o objetivo da gestão é **máquina não parada, em qualquer horário** — não produção fora do expediente. O gestor prefere ver o **operador parado observando a máquina rodando** do que a **máquina parada** consecutivamente. O inimigo é a máquina parada, não o relógio. **Proibido** usar "produção fora do turno", "rodar a noite inteira" ou "erro noturno" como justificativa de valor.

> **Direcionamento comercial:** a comunicação de venda, a validação de dores e a estratégia comercial devem mirar principalmente os **responsáveis pela gestão da operação** (não só o operador que usa).

---

## 6. Ambiente e problema operacional (contexto do chão de fábrica)

### 6.1 Contexto geral
O ambiente CNC exige **preparação, validação, consulta e decisão** constantes antes da execução. Os programas vêm do CAM, mas adequá-los às **condições reais de produção** ainda é trabalho manual; e as informações técnicas costumam estar **dispersas**, dificultando consultas rápidas e aumentando a dependência da experiência individual. Resultado: processos **repetitivos**, **retrabalho**, **perda de produtividade** e **risco de erro humano** — tudo consumindo tempo **antes** de a usinagem começar.

### 6.2 O trabalho real não é um fluxo — são seis caminhos

> **Correção estrutural de 04/08/2026.** A versão anterior desta seção descrevia um "fluxo real do operador" em 7 passos lineares. **Isso estava errado** e induziu decisões de produto e de UI ao longo do projeto. Mapa completo em `14-ROTINA-REAL-DO-OPERADOR.md` §2 — leitura obrigatória antes de qualquer especificação.

**Não existe uma sequência única que todo programa percorre.** Existe um conjunto de caminhos disparados por evento. O mesmo lote pode disparar nenhum, um ou vários. E **na maioria dos dias não há o que fazer**: o processo, a ordem de ferramentas e o programa já chegam prontos.

| | Caminho | Disparado por | Alcance |
|---|---|---|---|
| **A** | **Nada a fazer** | Programa chega pronto | — |
| **B** | **Correção pontual** | Programador esqueceu ou errou um parâmetro | 1 programa |
| **C** | **Conferência dirigida** | Uma operação exige que um código exista — ou não exista | 2, 4, 6 ou mais |
| **D** | **Realinhamento de ferramentas** | Posições reais divergem da sequência prevista | Vários |
| **E** | **Mudança de máquina** | A peça vai para outra máquina | Lote inteiro |
| **F** | **Montar a fila magazinada** | Designação explícita | Lote inteiro + painel |

**Consequências que valem como regra de projeto:**

- **O operador não entra em um fluxo, entra em um estado.** Ele escolhe o caminho conforme o que o dia lhe apresentou. Qualquer estrutura que force ordem fixa de passos briga com a realidade.
- **O workflow padrão não usa magazine.** Roda com a ferramenta na posição 1, trocando manualmente. Nesse modo quase nada precisa ser editado.
- **A ordem entre preparar a máquina e preparar os programas é indiferente.** Depende do operador e das ferramentas disponíveis (`14` §7.9).
- **Nenhuma ferramenta única atende todos os caminhos.** O que resolve é um ambiente com **múltiplas ferramentas coexistindo**, acionadas conforme o caminho (`14` §2.6).

**O caso G54/G55 (duas peças na máquina)** continua sendo o exemplo mais ilustrativo, mas é **um** cenário, não *o* fluxo: o lote **dobra** de tamanho (6–10 vira 12–20), porque o mesmo conjunto existe duas vezes com uma **única diferença sistemática** entre as metades — a origem.

**Retomada de usinagem** *(contexto — não coberto hoje)*: se a usinagem parou no meio, montar um programa que reinicia só com os movimentos restantes, reorganizando o cabeçalho com segurança.

### 6.3 A ação central: substituir código

Entre todas as ações de edição, **substituir código é a que faz tudo acontecer**: a mais usada de longe, e a que efetivamente transforma o programa. As outras existem ao redor dela.

E ela é **irrevogável**: uma vez gravada, não há registro do que havia antes — só se descobre o erro abrindo de novo e reconhecendo pelo conhecimento técnico.

> **Isso desloca a fronteira do risco.** O dano não se forma quando a máquina executa; forma-se **na gravação**. Proteger só a execução chega tarde (`14` Consolidação B, `13` §8.1).

**Não confundir** substituir código (operação corrente) com **correção pontual de parâmetro** (Caminho B), que é **rara e específica**.

### 6.4 Os desafios

- **Desafio 1 — Preparação/adequação de programas** *(coberto)*: ajustar ferramentas (T/H), origem (G54/G55/G56), substituir códigos, inserir blocos, remover comandos, conferir padrões — hoje feito manualmente, arquivo por arquivo, quando um dos caminhos D/E/F dispara.
- **Desafio 2 — Conferência dirigida** *(parcialmente coberto)*: garantir que comandos existam ou não existam, inclusive por **prefixo com valor variável** (`S1000`, `S2500`…), em todos os programas do lote. **O que falta:** hoje o operador já sabe qual código procura — o custo dele é **localizar** dentro de programa longo, repetido em 2/4/6+ arquivos. Presença/ausência sem **posição** resolve metade do problema.
- **Desafio 3 — Montagem da sequência de chamada** *(não coberto — lacuna real, ver §3)*: gerar o programa que chama um subprograma após o outro, hoje digitado à mão no painel da máquina.
- **Desafio 4 — Parâmetros e apoio técnico** *(futuro)*: parâmetros de corte (material, ferramenta, raio, altura, refrigeração, tipo de operação, Vc) e trigonometria de usinagem.
- **Desafio 5 — Informações técnicas centralizadas** *(futuro)*: roscas, ISO, tolerâncias, dados de máquinas, manuais, alarmes — hoje dispersos.

### 6.5 Requisito transversal — agnóstico de fabricante

Um código e sua função **não são os mesmos** de um fabricante para outro (Fanuc, Siemens, Haas, Mazak, Heidenhain). Toda função que **gere ou interprete** código precisa permitir que a saída seja **ajustável pelo usuário**.

Presumir um padrão único não é limitação menor: é **impeditivo total** para todo usuário de outro comando (`14` §7.7).

### 6.4 Impacto operacional
Todos consomem tempo produtivo antes da usinagem: maior preparação, retrabalho, desgaste mental, dependência de pessoas específicas, erro, menor produtividade das máquinas, mais setup.

---

## 7. Prioridade dos problemas
Os desafios **não têm peso igual**. Esta ordem orienta qualquer decisão de produto:

| Prioridade | Problema |
|------------|----------|
| 1 | Preparação de programas |
| 2 | Verificação |
| 3 | Apoio técnico (parâmetros/cálculos) |
| 4 | Central técnica (consulta/ISO/manuais) |

A primeira entrega resolve **1 e 2**. **3 e 4** são evolução (§4).

---

## 8. Métricas de sucesso e Proposta de Valor Real
Como saber que o produto está funcionando e entregando o valor correto:
- **Confiança que vem do processo, não da revisão (Foco Principal):** o indicador de sucesso é o operador **conseguir liberar uma fila magazinada sem precisar revisar tudo de novo**. Hoje ele revisa porque a gravação não deixa rastro e nada valida nada — a confiança é comprada com tempo e atenção (`14` §5, `13` §2.4). Reduzir a fadiga de repetição é consequência disso, **não** a promessa: o operador não rejeita o Bloco de Notas nem descreve o trabalho como sofrimento (`14` §2.5). A interface deve reduzir fricção de raciocínio e dar segurança operacional — sem prometer eliminar a conferência.
- **Eficiência e Velocidade (Consequência de Valor):** um lote real tem **6 a 10 programas**, e **dobra para 12 a 20** quando a máquina usina duas peças (`G54` + `G55`). O tempo de edição manual no Bloco de Notas, para ~10 programas, varia entre **5 a 10 minutos, ou mais**. Com o FlowNC (reutilizando snippets salvos e perfis de máquina), cai para **2 a 4 minutos** — e o uso contínuo torna a automação cada vez mais ágil. *(Números canônicos: tempos fixados em 03/08/2026, tamanho de lote corrigido em 04/08/2026 — fonte `13-PANORAMA-DA-DOR.md` §2.2 e `14` §4.3–4.4; qualquer alteração atualiza os três juntos.)*
- **Dimensionamento honesto:** um editor é útil em cerca de **30 a 40% do tempo**; o restante do trabalho já está padronizado e não exige intervenção. Varia de fábrica para fábrica. Prometer que o produto "resolve o dia inteiro" é falso e perde credibilidade com quem é do ramo.
- **Reduzir erros de programação:** diminuir o risco de colisões ou quebra de ferramentas eliminando o erro humano da digitação manual repetitiva de códigos quase idênticos — erro que hoje **nenhuma ferramenta detecta** (só o olho, na revisão, ou a máquina, na execução — ver `14` Consolidação A).
- **Aumentar a padronização** dos programas enviados às máquinas.

---

## 9. Bibliotecas de códigos (duas, distintas)

O sistema tem **duas bibliotecas separadas**, com propósitos diferentes:

**Biblioteca 1 — Consulta** (referência técnica): biblioteca **completa** de códigos CNC para consultar e conferir. Ajuda iniciantes, dá consulta rápida aos experientes e serve de material de referência. Características: grande quantidade de comandos, **organização por categorias**, voltada a consulta e aprendizado. **Não** é usada pelo sistema para edições automáticas.

**Biblioteca 2 — Operacional** (motor de edição): a que o **sistema usa** para as edições automáticas nos programas. Características gerais: estrutura **enxuta**, só o que é realmente usado nas operações (evita poluição visual), **expansão gradual** conforme a necessidade, e o operador pode **adicionar/editar** itens.

> **Regra importante:** a biblioteca Operacional **não é uma base única** — ela tem **bases de dados separadas por função**, porque cada função usa um tipo de item diferente. São, no mínimo:
> - **Base de códigos para substituir** — usada pela função *Substituir código*. Lista de códigos isolados (ex.: `T1`, `T2`, `H1`, `H2`, `G54`, `G55`, `M7`, `M8`, `M9`, `G68`). Pode receber atualizações/edições do operador.
> - **Base de blocos para inserir** — usada pela função *Inserir bloco*. Guarda **trechos de uma ou mais linhas** que vão numa posição específica do programa. Aqui o operador **salva uma configuração que usa direto** (um bloco montado) e a reacessa depois pela própria biblioteca, sem remontar.
>
> Cada função futura/edição que precise de itens próprios ganha sua **própria base** dentro da Operacional, no mesmo princípio (separadas por função, reutilizáveis, editáveis). A biblioteca de **Consulta** (Biblioteca 1) segue independente de todas elas.

---

## 10. Princípios de design (a "constituição" do produto)
1. **Uma verdade por número** — nenhum contador estimado; números só após varredura real (a conferência simula o mesmo encadeamento da publicação: número conferido = número gravado).
2. **Um caminho, uma lista** — a edição montada cai direto no lote; sem estágios intermediários nem botões duplicados.
3. **Nome do botão = efeito do botão** — "Conferir" só confere; "Publicar" grava.
4. **Lugares, não modos** — funcionalidades em áreas claras e previsíveis, em vez de modos/janelas que se sobrepõem. (A forma visual — telas, quantidade, layout — é decisão do design; ver §12.)
5. **Gravação segura, sem backup no app** — atômica + SHA-256; no editor, "Desfazer" imediato após salvar.
6. **Seleção não comanda alteração** — a coleção de alterações de cada programa **independe da seleção**; marcar/desmarcar nunca cria, apaga ou reordena alteração. Remover alteração é sempre **explícito** (✕ do chip ou remover a leva). A ordem de cadastro é a ordem de execução. *(ITEM-10/11; decisão do Mestre 02/07/2026.)*

---

## 11. Diretrizes de experiência — 5 pilares
As necessidades de UX organizadas em 5 pilares (cada um agrupa diretrizes específicas). Toda decisão de interface deve ser validada contra eles.

**Pilar 1 — CLAREZA** *(descoberta, etapas, consequências)*
- Elementos comunicam sua finalidade no primeiro contato; o estado inicial orienta por onde começar; mudanças de estado são perceptíveis e previsíveis.
- Separar visualmente seleção, configuração, confirmação e execução — deixar claro o que foi só configurado e o que entrou numa execução futura.
- Evidenciar em que etapa o usuário está (estados vazios/incompletos identificáveis; ações refletem o estágio).
- Comunicar **o que será afetado** por uma ação antes de executar; informação crítica visível no momento certo.

**Pilar 2 — EFICIÊNCIA** *(seleção, navegação, proximidade)*
- Com muitas opções, facilitar achar o relevante; minimizar esforço para itens recorrentes (poucos itens são usados com frequência).
- Em grandes conjuntos (centenas/milhares de arquivos): busca imediata, filtragem, atalhos, menos cliques — a velocidade de acesso vale tanto quanto a função principal. *(A **pasta** pode ter milhares de arquivos; o **lote de trabalho** são 6–10, dobrando para 12–20. Dimensionar a navegação pela pasta e a operação pelo lote — são escalas diferentes.)*
- Funções complementares perto do momento de uso; executar tarefas relacionadas sem quebrar o fluxo principal.
- Áreas de informação adaptam-se ao volume real; evitar espaço reservado a conteúdo inexistente.

**Pilar 3 — CONSISTÊNCIA** *(padrões e linguagem)*
- Elementos equivalentes têm aparência e comportamento iguais; ações importantes reconhecíveis; padrões mantidos em todo o app.
- Terminologia do chão de fábrica; nomes de funções comunicam o propósito; nomenclatura segue o modelo mental do usuário.

**Pilar 4 — SEGURANÇA / CONFIANÇA** *(feedback, transparência, reversibilidade)*
- Toda ação relevante dá retorno perceptível (aceito / armazenado / processado).
- Processos longos comunicam estado continuamente (iniciou / em andamento / concluiu) com progresso claro.
- Valorizar rastreabilidade, reversibilidade, preservação dos originais e previsibilidade. *(No FlowNC: conferência prévia, gravação atômica + SHA-256, "Desfazer" no editor, Histórico — sem backup por decisão de produto.)*

**Pilar 5 — PRODUTIVIDADE** *(volume, reúso, operações em massa)*
- O usuário entende quais arquivos/programas entram na execução; operações em massa minimizam participação involuntária.
- Suportar operações estruturais (inserir trechos, conjuntos reutilizáveis de instruções, múltiplas linhas, inserção por referência interna) — alto potencial de automação.
- Reaproveitar configurações frequentes; conhecimento acumulado gera ganho progressivo.
- Listas extensas legíveis e comparáveis; quantitativos associados ao contexto útil.
- **Objetivo geral:** menos interações, mais previsibilidade, melhor percepção de estado, e permitir que **experientes** façam operações complexas com máxima eficiência **sem** comprometer a compreensão dos **iniciantes**.

> **Síntese:** o desafio não é só **executar alterações**, mas fazer o usuário entender rápido **o que pode fazer**, **o que já configurou**, **o que será executado** e **qual o resultado esperado** — mantendo **alta velocidade** em grande volume e alta repetição.

---

## 12. Contrato visual — mockup + design system

O **contrato visual e comportamental do painel** é o mockup **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`** (refinado e aprovado pelo Mestre em 24/06/2026). Ele é a **fonte única** de layout, estrutura e comportamento: onde qualquer doc, DS ou o app divergir dele, **o mockup vence** — a divergência é dívida de sincronia a quitar.

Os **tokens e componentes** (cor, tipografia, estados, peças de UI) vêm do design system **`docs/_canonico/03-DESIGN-SYSTEM.html`** (o HTML é a verdade dos tokens, **alinhado ao mockup** — não é uma fonte concorrente); sua referência escrita é **`docs/_canonico/04-DESIGN-SYSTEM.md`** e o mapa de elementos **`docs/_canonico/05-MAPA-ELEMENTOS.md`** (derivado do HTML).

> **Importante:** **não existe painel, tela ou protótipo anterior que sirva de base.** Tudo que precede o mockup aprovado é material descartado (`_descarte/`) e **não se consulta nem implementa**.

- **Paleta:** par **azul = estrutura ↔ laranja = ação**. Ação = laranja da marca (`#E85D04` claro / `#F26511` escuro) com texto/ícone escuro `--on-accent #21130A` (≥4.9:1); branco sobre laranja descartado. Neutros = cinza-ardósia frio. Foco = anel azul. Semânticos distintos: verde, dourado (atenção), vermelho (erro), azul (info).
- **Regra:** o mockup `01-PAINEL-CONTRATO-VISUAL.html` e o HTML `03-DESIGN-SYSTEM.html` **não mudam sem ordem do Mestre**; `04-DESIGN-SYSTEM.md` e `05-MAPA-ELEMENTOS.md` são derivados.
- **Dívida de sincronia:** o app (`flownc/`) ainda não reflete o mockup 1:1 — portar é a frente de trabalho atual, sempre no sentido **mockup/DS → app**, reconstruindo componentes Qt que espelhem o mockup e **verificando lado a lado** (testes verdes ≠ fidelidade visual; ver `LESSONS.md`).
- **Botões = catálogo do DS (2026-06-28):** o painel `01-PAINEL-CONTRATO-VISUAL.html` usa **exclusivamente** as classes de botão do design system (`.btn` + `.cta`/`.cta.md`/`.ghost`/`.ghost.xs`/`.iconly`/`.iconly.sm`/`.segb`/`.btn-rowedit`/`.btn-rowdel`/`.btn-act`/`.ed-save`); foram eliminadas as ~14 classes próprias antigas (`.btn-add`, `.btn-cta`, `.btn-exec`, `.btn-confirm`, `.btn-sm`, etc.). **Regra permanente:** toda mudança/novo botão nasce **primeiro no DS** (`03`/`04`) e só depois vai ao painel — porte 44px laranja = `.cta.md`, 56px terminal "Executar" = `.cta`, contorno = `.ghost`. Mapeamento completo em `04-DESIGN-SYSTEM.md` (v2.3.0, §4.7).

**Princípio do painel (mockup aprovado):** **foco no programa, não na alteração** — as edições viram **chips na linha de cada programa** (não há lista separada); editor de lote no **topo central** (abas Substituir/Inserir/Renomear/Remover); direita = **editor individual** do G-code; edições são **planejadas até "Executar"**; verificação = **tela própria**. A logo oficial (`logo_flownc.png`) aparece só na gaveta lateral (`.sbnav`) — proibido texto puro ou marca recriada.

---

## 13. Decisões de produto (firmes — independem do desenho)
- **Web UI embarcada (2026-06-26):** o contrato HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` **é a superfície visual real e executável do app** (não uma referência a copiar): carregado in PySide6 via `QWebEngineView` e ligado ao backend Python por `QtWebChannel` (bridge `flownc/ui/web_bridge.py`, shell `flownc/ui/web_shell.py`). **É o caminho oficial e PADRÃO** (a partir de 2026-06-26 o `main.py` abre a Web UI por padrão). A UI antiga em QWidgets/QSS é **fallback temporário**, acessível só com `FLOWNC_WEB_UI=0`, e será removida no Gate 7 após a conferência geral. Não criar novo port visual manual nem ajustar `flownc/ui/style.qss` para copiar o contrato. Toda mudança visual nasce primeiro no contrato HTML; trava visual: `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` (processo manual vigente — `tools/visual_check.py` foi arquivado em `_arquivo/2026-07-05/`, caminhos quebrados e abordagem de screenshot já sabida como frágil, ver `LESSONS.md` 2026-06-27). Telas migradas: Lote (completa), Verificador (data-driven) e Editor 2D (completo interativo com coreografia deslizante); Painel/Biblioteca/Histórico são stubs/inexistentes neste contrato. Contrato técnico da ponte (estado JSON + métodos `@Slot`): `docs/_canonico/07-ARQUITETURA.md`. Ajustes recentes já no app (2026-06-27): importar pela **gaveta** com seleção (`importPrograms`) e **excluir programa** da área sem apagar do disco (`removeProgram`).
- **Renomear programa:** muda o **nome do arquivo no disco** (extensão preservada; conteúdo intocado); 1 por vez; prefixo + nº que **incrementa sozinho**; nomes repetidos **bloqueiam** a publicação.
- **Editor:** manter a vigia de alteração externa (avisar quando o arquivo muda fora do app + recarregar); implementar **realce de sintaxe (Syntax Highlighting)** de G-code por famílias de código baseadas nas cores semânticas do design system para facilitar a leitura operacional; suporte a **Pesquisa Rápida de Arquivos** na lista e funcionalidade de **Ir para Linha** com atalho `Ctrl+G` e brilho destacado temporário.
- **Verificação = capacidade dedicada:** varrer os programas marcados conferindo se códigos saíram/não existem (relatório código × programa); reusa o motor do core.
- **Salvar edição = reutilizável + multi-tipo:** blocos/renomear viram itens reutilizáveis e a configuração salva serializa troca + bloco + renomear.
- **Design-primeiro / MOCKUP-PRIMEIRO:** toda mudança de interface nasce **no mockup** (`01-PAINEL-CONTRATO-VISUAL.html`) / design system **antes** de ir ao app.
- **Painel aprovado:** a direção do painel está **fechada** no mockup `01-PAINEL-CONTRATO-VISUAL.html` (foco no programa, edições como chips na linha, editor de lote no topo, editor individual à direita, verificação como tela própria). O app é sincronizado a esse contrato.
- **Editor 2D (2026-06-28):** integrado ao contrato `01` como **gaveta dentro do Lote** (caneta ✎ abre; coreografia compositor↑/lista estreita/editor entra/laranja do menu desliza). Paleta segue **copiar→escolher local→confirmar** (clicar não insere; token=substituir, linha=inserir); G/M = códigos individuais; "Meus snippets" salva código editável. Ergonomia: Salvar/Desfazer no topo-esquerda, **Salvar acende** quando há edição, lista vira navegador no modo editor. Componentes catalogados no DS (`03`/`04`). **Regra firmada: DS ↔ painel são espelhos** — todo componente/alteração visual nasce no DS e o painel usa as mesmas classes.
- **Seletor de máquina / perfil isolado (implementado 29/06/2026):** o topo do painel possui um seletor de máquina ativo. Cada máquina é um perfil fisicamente isolado (diretório `data/maquinas/<slug>/`) que armazena sua própria biblioteca (`library.json`), modelos/presets e preferências. A bridge Python recusa a troca de máquina caso haja lote/programas em edição pendente. O CRUD de snippets executado na paleta operacional do front-end é persistido de forma real via bridge no `library.json` da máquina ativa corrente, refletindo a atualização imediatamente em todos os dropdowns autocomplete do app. Na inicialização do app, dados legados globais na raiz de `data/` são migrados de forma segura e idempotente para a pasta da máquina padrão `torno-nardini`.

---

## 14. Marca e padrões gerais
- Paleta: **azul = marca**, **laranja `#E85D04` = ação**. Tipografia: **IBM Plex Sans** (interface) + **IBM Plex Mono** (códigos/nomes/números), embutidas, offline.
- **Decisão fechada (04/07/2026, revisão REDESIGN-GERAL):** a proposta de trocar para fonte **Inter** + paleta HSL de 6 cores (`#3B82F6`/`#F97316`/`#0F172A`) foi **descartada** — IBM Plex e a paleta atual (`#2E6BE6`/`#E85D04`) são identidade da marca e valem para app, DS, site e criativos. Não repropor.
- Componentes, estados e padrões de interação (botões, campos, modais, toasts, estados vazios, dropdowns, etc.) **vêm do design system** (§12) — não duplicar nem prescrever layout aqui.
- **Logomarca = ativo oficial fiel (NUNCA recriar):** a logo aprovada é a arte `docs/logo/logo FlowNC.jpeg`, derivada **pixel-a-pixel** para `docs/logo/` (`logo_flownc.png` master transparente · `.svg` · `.b64.txt` · `flownc.ico` · `marca_velocidade.png` = **3 barras**). **Antes de exibir a logo em qualquer tela/doc/landing, copie o ativo de `docs/logo/`** (arquivo ou o `data:` de `logo_flownc.b64.txt`). **Proibido recriar/redesenhar/vetorizar/aproximar a marca** por IA ou em HTML/CSS — toda reprodução deriva desse ativo. Regerar só via `flownc/tools/gera_brand.py`. Detalhe, tokens e proibições: `docs/logo/README.md`.
- Cores **da logomarca** (medidas da arte, distintas da paleta de UI): "Flow" azul `#1B4DC0→#57B3FC`, "NC" laranja `#C15511→#FA943A`, barras `#194AB5→#56B4F9`.
- **Versão, marca registrada e direitos (no contrato `01`, 29/06/2026):** no cabeçalho, ao lado da logo, **FlowNC®** (símbolo `®` em sobrescrito discreto) + selo **`v4.0`** + etiqueta **`Trial`** (azul da marca `--brand-blue`, **nunca** o laranja de ação). Rodapé do menu lateral (`.sbnav__foot`): linha discreta **© 2026 Rafael Eleotério · Todos os direitos reservados** (oculta no menu recolhido). Clique no selo abre o modal **"Sobre"** (versão + Trial + copyright). Tudo com tokens do DS. **Decisões do Mestre:** versão = `v4.0`, símbolo = `®`. **`v4.0` é hardcoded no HTML** (não há constante de versão no código; o `2.2.0` do `HISTORICO-VERSOES` é a versão do *doc de contexto*, não do produto) — trocar a versão = editar o contrato + regerar EXE. **Alerta legal registrado:** `®` só é correto se a marca FlowNC estiver **registrada/concedida no INPI**; até lá o juridicamente seguro seria `™`. Mantido `®` por escolha explícita do Mestre (providenciar o registro).

---

## 15. Comportamentos a manter (não regredir)
- Gravação **atômica + dupla SHA-256, sem backup** no app.
- **Números honestos:** contagem real só no **Conferir** (varredura em cadeia, mesma ordem da publicação).
- **Borda CNC** no matcher (`M8` não casa em `M80`/`T1.0`).
- **Edições rodam em cadeia, na ordem do lote** — e a conferência conta nessa ordem.
- **Remover = trocar por vazio**, sempre por escolha explícita; linhas que ficarem vazias são apagadas.
- Vigia de alteração externa no Editor; "Desfazer" no toast logo após salvar.

---

## 16. O que NÃO fazer
- Não alterar o **conteúdo** do programa ao renomear (só o nome do arquivo).
- Não criar backup no app.
- Não sobrescrever arquivo existente ao renomear (bloquear/avisar).
- Não tocar `_descarte/` nem changes **arquivadas**; não mencionar versões antigas.
- Não criar UI no app sem que o desenho correspondente exista antes **no design system / proposta de design**.
- Não usar nenhum painel/tela/protótipo anterior como base — o desenho é feito do zero (§12).
- **Não detalhar, especificar nem implementar as funções futuras da §4** — só listá-las no menu (desabilitadas / "em breve").
  - **Exceção aprovada (bloco H do plano UX/Explorer):** a **Biblioteca de Consulta** (§9, Biblioteca 1 — referência técnica) **sai do estado "em breve" e entra no v4** como superfície **read-only** com o manual Fanuc (fonte: `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md`), com navegação por seções e busca simples, **separada** da biblioteca Operacional de snippets. As demais funções futuras da §4 continuam "em breve".
  - **Exceção aprovada (bloco I do plano UX/Explorer — Fase 13, contrato fechado 06/07/2026):** o **Report de bugs** também sai do "em breve" e entra no v4, no padrão **offline-first store-and-forward**:
    - **Fila local:** JSON em `base_dir()/data/bug_reports_queue.json` (mesma raiz de dados do `beta_guard`). Lista de itens `{id (uuid4), criado_em (ISO), descricao, contexto: {versao, maquina_ativa, tela}, tentativas (int), status ("pending"|"sent")}`. Escrita atômica (`tmp` + `os.replace`, mesmo padrão de `_write_meta`). O modal grava o item como `pending` e fecha imediatamente — nunca espera a rede.
    - **Gatilhos de retry (silenciosos, nunca bloqueiam o app):** (1) no boot, logo após `beta_guard.check()`; (2) quando o JS detectar `window.ononline` (volta de conectividade) e chamar a bridge; (3) tentativa periódica em background a cada 10 minutos enquanto houver item `pending` na fila. Cada tentativa incrementa `tentativas`; sem limite de tentativas (o item só sai da fila quando enviado com sucesso).
    - **Payload enviado:** POST JSON para `https://flownc-site.pages.dev/api/bug-report` (nova Pages Function, mesmo pipeline Cloudflare Worker/D1 dos leads — ver `docs/site/functions/api/lead.js` como referência de padrão) com `{descricao, versao, maquina_ativa, tela, criado_em, origem: "desktop"}`. Resposta 200 remove o item da fila; qualquer falha (rede/erro 5xx) mantém `pending` e tenta de novo no próximo gatilho — nunca perde o reporte aceito pelo modal.
    - **Modal:** reaproveita a moldura de modal existente do DS; campos = descrição (obrigatória) + contexto automático (versão/máquina ativa/tela, somente leitura, sem input do usuário).

---

## 17. Sincronia, aprendizados e distribuição

### 17.1 Mockup/Design system ↔ app
O **mockup (`01-PAINEL-CONTRATO-VISUAL.html`)** + o **design system (`03-DESIGN-SYSTEM.html`)** são o contrato visual. Quando o app divergir deles (ex.: paleta antiga em `theme.py`), isso é **dívida de sincronia** a quitar — sempre no sentido **mockup/design system → app**.

### 17.2 Aprendizados (não repetir)
- **A UI real é HTML-como-UI (não a Qt nativa).** O `main.py` carrega por padrão `flownc/ui/web_shell.py`, que abre o **próprio contrato `01-PAINEL-CONTRATO-VISUAL.html`** dentro de um QWebEngineView, com a lógica em JS e o backend em `flownc/ui/web_bridge.py` (`flowNCBridge`). A UI Qt em `ui/screens/` é fallback só com `FLOWNC_WEB_UI=0`. **Consequência:** corrigir bug de interação/visual = **editar o contrato canônico** (alteração de contrato consciente). Rodar: `& "flownc\.venv\Scripts\pythonw.exe" main.py` no cwd `flownc/` (PYTHONPATH=flownc).
- **Animações somem se o Windows estiver com "menos movimento".** A regra `@media(prefers-reduced-motion:reduce){*{animation/transition:none}}` no HTML respeita a config do SO; com `HKCU\Control Panel\Desktop\WindowMetrics\MinAnimate=0` o Chromium do QWebEngine apaga tudo. Para app desktop próprio: ligar no Windows e/ou neutralizar a regra no HTML.
- **Padrão de gaveta (IMPLEMENTADO 27/06/2026):** painel direito = gavetas que **sobrepõem sem scrim** (scrim ficou só p/ modais), com **trilho de abas recolhidas na borda direita** (`.drawer-rail`/`.drawer-tab`, 46px; `.app-body` ganha `padding-right:46px` p/ reservar o trilho); gaveta de edição = 2 colunas (lista `#edit-list` esq. + editor dir.) com troca sem fechar via `openEditor`; "Importar" = aba própria reaproveitando `openImporter`. Animação token `--t`+cubic-bezier(.4,0,.2,1).
- **Diálogos nativos do Chromium (prompt/alert/confirm) são proibidos na UI** — quebram o DS. Usar modal próprio (`.modal-overlay`/`.modal-box`, ex.: `#modal-savemodel`). E `b.publish()` (bridge) é síncrono: p/ a barra de progresso aparecer, animar width 0→100% por ~700ms e só fechar o modal após o tempo decorrido (calcular o restante com `performance.now()`).
- Colunas com `auto` **amontoam** → usar larguras fixas.
- Renomear em lote deve ser **tudo-ou-nada** — validar o lote inteiro (nome inválido/repetido/colisão) ANTES de mover qualquer arquivo.
- **Compositor de abas**: A aba Inserir e a aba Remover devem ser implementadas exatamente de acordo com o mockup. Inserir mapeia 'início' (linha 0) e 'fim' (linha 999999) no motor. Remover emite swap com destino vazio e remover=True, eliminando a dependência de opções complexas no dropdown de destino.
- Achados da auditoria já verificados (não re-verificar): a verificação tem motor pronto no core; a configuração salva hoje serializa os 3 tipos (swap + bloco + renomear); **o histórico é persistido localmente e carregado na inicialização**.
- **Gavetas inline e chips interativos**: A reestruturação da tela de Lote consolidou a exibição de edições via chips interativos por linha de arquivo. Clicar em um chip expande a gaveta vertical inline `_DetailPanel` correspondente diretamente sob a linha do arquivo afetado, provendo as ações rápidas de Editar e Excluir. O clique do chip consome o evento (`event.accept()`), evitando alternar a marcação (checkbox) da linha de programas.
- **Assets do HTML usam caminho relativo à pasta do contrato (`docs/_canonico/`):** fontes = `../../flownc/assets/fonts/`, logo = `../logo/`. O `../flownc/...` estava errado (apontava `docs/flownc`, inexistente) → a IBM Plex caía no fallback do sistema; corrigido 28/06. **Empacotamento (EXE):** `web_shell.py` localiza o HTML por `sys._MEIPASS` quando congelado (senão raiz do repo); o `FlowNC.spec` e o script `build_exe.ps1` usam caminhos 100% relativos para portabilidade do build em qualquer máquina, empacotando `01-…html` + `flownc/assets/fonts` + `docs/logo`. **Atalhos de teclado** ficam no `keydown` global do HTML (Ctrl+B, Ctrl+1/2/3/0, Ctrl+F/S no editor, Esc fecha dropdown→modal→gaveta). Contrato da ponte (estado JSON + `@Slot`) documentado em `07-ARQUITETURA.md`.
- **Ergonomia do Editor 2D (implementada 28/06/2026):** No modo editor (`.editing`), a lista lateral funciona como um navegador de arquivos limpo, ocultando visualmente as checkboxes (`.chk`) e sel-count (`#sel-count`). O clique na linha do programa (`rowEdit`) alterna o arquivo aberto no editor, resetando estados temporários de snippets (`pendingCode`/`pendingAction`). O status de modificação não-salva (dirty) é exibido via bolinha laranja `.edit-dot` na linha do arquivo e no botão de salvar (`#saveBtn`) que se acende dinamicamente, ambos reativos à edição e gravação.
- **Biblioteca editável perdida no port HTML (regressão a restaurar — 29/06/2026):** o app antigo tinha a tela "Códigos" (`ui/screens/codigos_screen.py`, CRUD via `_AddCodeDialog`) que adicionava/editava/excluía códigos+blocos salvando em `library.json`. No redesign para HTML ela **não foi re-implementada** — virou "Biblioteca ISO — Em breve" (contrato linhas ~988-990) e a paleta de snippets ficou **só-leitura**. O motor (`core/library_store.py` + `test_library_store.py`) **continua intacto**. Restaurar como **gerenciar códigos por família na paleta** (engrenagem no `.toolrail`, editar/excluir + "+ adicionar"), escopado por máquina. **Não é feature nova — é dívida do port.**
- **Processo DS-PRIMEIRO reforçado + avaliação de qualidade UI/UX (29/06/2026):** antes de tocar o contrato, **auditar cada item de UI contra o DS** (`03`+`04`): achar o componente, documentar inconsistência ou **necessidade de criar**, e ajustar o DS — só então ir ao contrato (ordem: DS → contrato → backend). Na **etapa final**, rodar uma skill de design review (recomendada: `claude-design-auditor-skill` — audita HTML/CSS em 19 categorias e devolve relatório pontuado com severidade e diffs) sobre o painel + DS, salvar o relatório em `docs/operacional/` e triar com aprovação do Mestre (🚫/🔴 obrigatórios; 🟡/🟢 backlog).
- **Validação de plano e criação do protocolo de loop (29/06/2026):** O plano externo das correções UI + seletor de máquina foi revisado e aprimorado. Foi criado o protocolo oficial `docs/operacional/PROTOCOLO-EXECUCAO-LOOP.md` e o arquivo de controle `docs/_canonico/loop-state.json`, integrando o `visual_check.py baseline` e as tratativas do interpretador virtual Python de QA no Windows, deixando o sistema totalmente pronto para ser executado.
- **Organização para os 9 itens (30/06/2026):** o **único plano vivo** é a Refatoração do Painel (9 itens) em `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/`. Foram **arquivados** (não apagados) em `_arquivo/2026-06-30/` com `MANIFESTO.md`: o plano anterior do Seletor de Máquina (`PLANO-REFAT-VISUAL.md` + relatórios/protocolo de loop + `loop-state.json` + change OpenSpec `seletor-maquina-backend`, superados pelos ITEM-07/08), o Editor 2D (já integrado ao contrato `01`), o `PLANO-EXECUCAO-HTML-COMO-UI-REAL.md` e a pasta `pesquisa-mercado/`. OpenSpec ficou **sem changes ativas**. **"HTML como UI real" = arquitetura adotada, não plano pendente** (Gates 0–6 feitos; falta só Gate 7 = remover o Qt legado) — status fixado em `07-ARQUITETURA.md`. O loop de refatoração visual (29/06) foi **abandonado** em favor dos 9 itens.
- **Protocolo de revisão/refinamento de plano (30/06/2026):** criado `docs/operacional/PROTOCOLO-DE-REVISAO-DE-PLANO.md` (gatilho "revisar/refinar o plano do item N", no `CLAUDE.md`). Pega um `ITEM-0N-*.md` e o reescreve completo e pronto para execução, **otimizado para tokens**: lê só os *Arquivos-chave* do item (≤6 leituras, `Grep -C`/`Read` por range — nunca arquivo inteiro), **não** gera relatório/auditoria à parte (as 4 lentes ficam dentro do plano) e **não** pede feedback (o Mestre abre e confere). Regras-chave: toda afirmação ancorada em `arquivo:linha`; **reordenar passos por risco/custo** (barato/seguro antes; alternativa pesada vira passo condicional atrás de gate de medição) — foi a melhoria que mais agregou na revisão do ITEM-01.
- **Protocolo de revisão de plano — Modo B (25/07/2026):** o mesmo `PROTOCOLO-DE-REVISAO-DE-PLANO.md` ganhou um segundo modo para **planos que constroem algo que ainda não existe** (mockup, HTML, documento): a âncora deixa de ser `arquivo:linha` e passa a ser a seção do doc de decisões (ex.: `03 §11.5`), a coleta é fixa em 3 leituras (plano + intenção + decisões) e entram 8 lentes próprias — **regra irmã não propagada** (a cautela que o doc aplica a um caso e o plano não estende aos irmãos), resíduo de poda, cobertura etapa↔verificação 1-a-1, verificação só do caminho feliz, dependência em toda etapa, ambiguidade de tamanho/critério subjetivo, alvo indefinido e ordem de fechamento. Leis de edição: numeração nunca muda, item novo só como `N.1` ou no fim, linha autossuficiente, caminho fixo sem "ex.:". Estreado no refino do plano do MVP Explorer (16 achados).
- **Protocolo de ciclo de melhorias de UX (02/07/2026):** evoluído e renomeado o antigo protocolo de diagnóstico para `docs/operacional/PROTOCOLO-DE-MELHORIAS.md`. Agora, em vez de se limitar à análise em somente leitura, ele descreve o fluxo completo de ciclo de vida (Análise ➔ Implementação Ordenada de UI/Core ➔ Verificação/Testes) de forma genérica para 1 ou N sugestões de melhorias.
- **Fase 1 das 13 melhorias de UX (02/07/2026) — planejada, NÃO implementada:** análise item a item em `docs/PLANEJAMENTO/ANALISE-MELHORIAS-UX-2026-07-02/` (`00-MAPA-DEPENDENCIAS.md` + `ITEM-01`…`ITEM-13`), ancorada em `arquivo:linha`. Sequência por dependência: P0 fundação **13→11→10**, P1 **1→3→5→6**, P2 **12→2→4→7**, P3 **8→9**. **Decisões travadas do Mestre:** (4) clique na linha marca o programa **mantendo o checkbox**; (8) adotar **CodeMirror 6** no editor (grátis/MIT/offline, gravação do core intacta, entra em P3); (13) modelo de **5 situações** por alteração — `pendente/aplicada/nao_encontrada/conflito/orfa` (mapeia os 4 de `07-ARQUITETURA.md` + acrescenta aplicada/nao_encontrada; "rascunho" descartado). **Achado:** a seleção já vive separada do domínio (`web_bridge.py:78,144`) — a regressão "selecionado dentro do Programa" que a spec teme não existe; P0 vira formalizar+testar. **Divergência a resolver na Fase 2:** hoje clique na linha abre o editor (`01-…html:2280`), item 4 inverte isso; item 3 hoje não separa chip×aviso (usa `.chip.warn`). **Ordem de execução formalizada (02/07):** criado `00-ORDEM-DE-EXECUCAO.md` (LER PRIMEIRO) — o número do `ITEM-NN` é só etiqueta, **não** a ordem de fazer; começar sempre pela fundação (13→11→10). Aprendizado registrado após o Mestre supor que os itens estavam numerados na ordem de execução. **ITEM-01 fechado:** ✎ (lápis) mora no chip e **corrige os dados da alteração** (≠ Editor 2D/ITEM-08, que é o editor de código); **manter a gaveta de detalhe** (resumo→detalhe sob demanda; ✕/✎ no chip com `stopPropagation`, corpo abre a gaveta).
- **Fase 1 das 13 melhorias de UX (02/07/2026) — CONCLUÍDAS:** ITEM-13 (modelo de 5 situações da alteração), ITEM-11 (dimensões de estado), ITEM-10 (acúmulo de alterações), ITEM-01 (chips de alteração), ITEM-03 (exclusão chip/aviso), ITEM-05 (badge por programa), ITEM-06 (reset seleção/undo), ITEM-12 (F-pattern e só-ícone), ITEM-02 (ResizeObserver + popover e compactação de layout), ITEM-04 (fluxo de seleção por clique na linha), ITEM-07 (reposicionar botão Limpar na work-toolbar com confirmação), ITEM-08 (editor CodeMirror 6) e ITEM-09 (botão Reverter com popover e Ctrl+Z). Todos os 13 itens concluídos e validados. 250 testes pytest 100% verdes.
- **Pós-Fase 1 — correções e abertura (02–03/07/2026):** (a) **Cores do CodeMirror restauradas** (regressão do ITEM-08): tokens viram tags customizadas via `tokenTable` + `HighlightStyle` com as classes `.cm-g-code-*`; bundle regerado exportando `HighlightStyle/syntaxHighlighting/tags/Tag` (fonte: `tools/build_codemirror/index.js`; rebuild: `npx esbuild --bundle --minify`). DS v2.14.0. (b) **Banner de sincronia Lote→Editor 2D** (`.stale-banner` + `staleGC`): após Executar, programa com cache no editor mostra "versão nova no disco"; recarrega sozinho ao abrir se não houver edição não salva. (c) **Abertura do EXE:** splash instantâneo do bootloader (`assets/logo/splash.png`, gerado por `flownc/tools/gera_splash.py`; `Splash` nel spec; fechado em `main.py`) + trava de instância única (mutex Windows em `main.py`) — valem do próximo build. (d) **Frente de LANÇAMENTO aberta** em `docs/PLANEJAMENTO/`: `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` (fonte única da página; 3 versões A/B/C de teste; inventário de 22 imagens; ângulo ★ "máquina rodando sem parar"), `PLANO-BETA-TESTADORES.md` (beta expira **01/09/2026**; e-mail antes do download via Cloudflare D1; CNPJ fora por ora), `PLANO-PAINEL-ADMIN.md` (painel de leads/downloads, casca do dashboard do Mestre), `IDEIA-SEQUENCIADOR-DE-PRODUCAO.md` (ideação, não implementar) e `PLANO-OTIMIZACAO-PROCESSOS.md` (9 melhorias de processo, aguarda priorização).
- **Política de CTA e escassez (10/07/2026):** CTA primário = **"Experimentar grátis"** (padrão SaaS B2B). Proibido "grátis até [data]" em títulos/botões/destaque — escassez implícita via "beta" + fine-print "Teste gratuito durante o beta · Sem cartão · Sem compromisso". Data de expiração só em Termos/FAQ/rodapé mínimo. Decisão do Mestre; propagada em `01-COPY`, BANCO, etapas 04/06/07/08/09/10/12 e previews S2/S3.
- **Realidade do Fresador e Bancada no Chão de Fábrica (10/07/2026):** Em imagens de atmosfera (Cena 2) ou descrições da bancada do jeito manual, **estritamente proibido retratar monitores de tubo (CRT)** ou setups obsoletos/sucateados, pois isso ofende o profissional e distorce a realidade. O operador de chão de fábrica é o **fresador** (técnico higiênico e mediano que veste **guarda-pó industrial** e calças). Sua bancada metálica ao lado da máquina CNC possui **monitor LCD/LED plano (≈17")**, G-code puro aberto no **Bloco de Notas (Notepad)**, **óculos de proteção de policarbonato** sobre a mesa e **ficha de processo em folha A4 na horizontal (paisagem)** com grade de operações e checkboxes [ ] conferidos à caneta. Todas as imagens e referências visuais estão centralizadas em `site/assets/img/_acervo_todas_imagens/` para curadoria.
- **Marketing canônico (04/07/2026):** criada **`docs/marketing/`** — a verdade do MARKETING, espelho do papel do `_canonico/` para o produto: `01-COPY-PAGINA.md` ★ (contrato da copy — todo texto no ar em `site/`; **proibido editar texto direto no HTML**: propor no contrato → Mestre aprova → aplicar em desktop E mobile → changelog), `02-DS-PAGINA.md` (contrato visual do site), `03-SPEC-IMAGENS.md` (contrato das imagens), `04-PESQUISA-PAGINA-VENDAS.md` (estratégia, movida de PLANEJAMENTO), `05-BANCO-DE-COPY.md` (repositório de headlines/dores/CTAs ✅em uso/🟢livres). Regras de copy invioláveis: honestidade absoluta (**proibido depoimento/prova social inventada** — regressão corrigida em 03/07), ângulo ★ "máquina rodando sem parar", vocabulário "fábrica" (não "oficina"), urgência só real (fim do beta + condição de fundador). Gatilho de sessão no CLAUDE.md ("página de vendas/copy/marketing" → ler só `docs/marketing/`).
- **Imagens de Marketing por IA (05/07/2026):** O pipeline de geração de imagens atmosféricas por IA foi concluído. Salvos no site `bg-transicao-spindle`, `bg-fechamento-usinagem` e `fundo-hero-industrial` (refeito com 50% menos máquinas). Criados novos criativos de anúncio (1:1 e 16:9) focados no **caos digital real** (monitor exibindo janelas sobrepostas do Bloco de Notas/Notepad do Windows com G-code bruto para edição manual, descartando criativos antigos com papéis impressos). Confirmada a regra física: morsa de precisão azul é perpendicular (eixo Y) aos rasgos da mesa, com manivela em Y-. Screenshots do app e fotos de pessoas sob restrição absoluta de IA (pendência de captura real). Detalhes em `docs/marketing/SESSION-HANDOFF-IMAGES.md`.
- **Refatoração de UX do Lote e do Editor 2D (03/07/2026):** Ocultação de chips individuais na lista lateral durante a edição para evitar quebra de layout em colunas estreitas. As edições e avisos planejados passam a ser visíveis por hover nos badges (.edited-mark / .warn-badge) e expansíveis em detalhes em uma gaveta vertical para baixo sob a linha do arquivo ("clique-e-recolhe"). Simplificação do cabeçalho do Editor 2D (.ed-top) com remoção do status plano e botão de fechar redundante (retorno apenas pelo botão "Voltar"), e agrupamento em destaque premium (bento-badge `.ed-active-info`) do dialeto da máquina ("Comando: Fanuc ▾") e arquivo ativo ("Arquivo: O2500.cnc").
- **Correções do cabeçalho do Editor 2D e carregamento de pasta (09/07/2026):** O cabeçalho do Editor 2D (`.ed-top`) foi dividido em duas sub-linhas flexíveis para caber sem quebras em larguras estreitas (como a gaveta de 35vw), compactando os badges e substituindo o botão de pasta por um botão de ícone (`.tb-ic`). O botão de lápis na Área de Trabalho foi substituído pelo texto "Editor2D" (`.btn-rowedit.lbl`). O carregamento de pastas foi transformado em assíncrono (via Thread secundária na bridge) com um overlay de progresso visual de Splash para evitar travamento da UI ao ler diretórios com muitos arquivos.
- **Planejamento do Redesign Geral (04/07/2026):** consolidada a frente de planejamento em `docs/PLANEJAMENTO/REDESIGN-GERAL/` (5 planos atômicos: Visão Geral, P1 Manual da Marca, P2 Site v2, P3 Imagens e P4 Painel). O antigo `PLANO-MELHORIAS-PAGINA-VENDAS.md` (M1–M8) foi absorvido e substituído por P2; o `02-DS-PAGINA.html` será fundido em P1 e arquivado. Ordem inegociável: P1 (Manual) ➔ P3 (Imagens, em paralelo) ➔ P2 (Site v2 em sandbox) ➔ P4 (Painel). Regra: cada sessão requer gate "pode seguir" e nada vai ao ar/app sem aprovação.
- **Plano-unificado-ux-explorer FECHADO (06/07/2026) — 28/28 etapas do roteiro granular (G0→Z1):** últimos blocos concluídos nesta sessão:
  - **I (Report de bugs, Fase 13):** fila local offline-first (`flownc/core/bug_report.py`, `app_paths.bug_queue_path()`), envio em background (thread, retry no boot + volta de conectividade + periódico 10min) para `POST https://flownc-site.pages.dev/api/bug-report` (novo `site/functions/api/bug-report.js`, tabela `bug_reports` já aplicada no D1 remoto `flownc_leads`). Botão "Relatar bug" da topbar habilitado; modal `#modal-bugreport` com leitor de contexto (`#bugreport-context`: máquina + tela).
  - **J (Modo guiado, Fase 8):** tutorial de 4 etapas fixas ancoradas em elementos reais (`#tab-imp`→`#lote-editor`→`#resumo-bar`→`#btn-exec`), dim `.guide-scrim` + balão `.guide-tip`, máquina de estados `idle→running→done|skipped` persistida em `localStorage`. Inicia sozinho ao fechar o modal de primeira execução; botão "Ajuda" sempre reinicia do zero.
  - **K1 (Microinterações):** catálogo das 10 superfícies animadas do contrato em `04-DESIGN-SYSTEM.md` §4.7 — todas já ligadas a evento/estado real e cobertas pela regra global `prefers-reduced-motion`; nenhuma mudança de código necessária.
  - **Z1 (Fechamento):** 276 testes pytest verdes, ruff/mypy sem regressão (baseline mantido), `qa_agent_test.py` 17/17 PASS.
  - Doc `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md` (+ o plano-base `PLANO-UNIFICADO-UX-EXPLORER.md`) pode ser arquivado no próximo ciclo de limpeza — está 100% executado, não é mais fonte de tarefas pendentes.
- **`GC` decide os avisos do contrato em modo sem ponte, não `DEMO_STATE.chips[].conflict` (14/07/2026):** no modo "preview no navegador" (sem `window.qt`), `addEdit()` (`01-PAINEL-CONTRATO-VISUAL.html:3128-3146`) calcula a cor do chip (vermelho vs. aviso âmbar "não encontrado") checando, no clique, se o texto de `GC[id_do_programa]` (const `GC`, linha 1989, G-code de amostra só com 6 programas `O2500`–`O2505`) contém o código digitado — **não** existe campo `conflict` para setar direto numa fixture de estado. Achado durante o refino de `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md`: qualquer simulação/demo que rode sobre o contrato sem a ponte Python e precise de avisos "código não encontrado" corretos tem que também substituir/estender o `GC`, não só o `DEMO_STATE`.
- **Demo Animada (`site/v3/demo-anim.html`, 15/07/2026):** Piloto automático (`#auto-player` JS) integrado ao espelho de `01-PAINEL-CONTRATO-VISUAL.html`. Para calibração de ritmo em capturas de vídeo/GIF, o ritmo de toda a simulação é controlado pela constante global `const SPEED = 1.0;` no topo do script (afeta `wait()`, transições do cursor e digitação). O loop conta com fade suave de retorno para o overlay de abertura (`#demo-intro-overlay`), isenção no `@media (prefers-reduced-motion: reduce)` para não congelar o cursor na captura em máquinas com redução de movimento, e tratamento de robustez que emite `console.warn` e pula o passo caso um seletor não seja encontrado no DOM.




### 17.3 Estado atual de distribuição (provisório)
Hoje o projeto é distribuído e testado em **formato EXE**, rodando direto no PC e facilitando testes de campo (pen drive, instalação rápida). **Esse formato é provisório** para a fase atual de desenvolvimento/validação. Depois de estabilizar o produto e concluir as funções principais, será avaliada a **melhor forma de distribuição desktop**, priorizando desempenho, facilidade de instalação e atualização, estabilidade e melhor experiência do usuário final. O formato definitivo ainda **não está decidido** — o desenvolvimento segue em EXE até o sistema amadurecer.

**Build do EXE validado (29/06/2026):** `flownc/build_exe.ps1` (PyInstaller via `FlowNC.spec`, PySide6 6.x com QtWebEngine) gera `flownc/dist/FlowNC/` (onedir, ≈559 MB) com exit 0 — sem hook/coleta extra. Copiar a **pasta inteira** para o pendrive (o `.exe` depende da subpasta `_internal/` ao lado); a subpasta `data/` (perfis/biblioteca) fica editável ao lado do exe. O contrato atualizado foi validado no app real antes do build via `qa_agent_test.py` (17/17 fluxos) + 225 testes pytest. O "Logging error" que o PyInstaller imprime no meio do log é **benigno** (aviso cosmético de plugin QML opcional ausente) — confirmar pelo `Build complete!`/exit 0. Protocolo em `docs/operacional/PROTOCOLO-BUILD-EXE.md`.

---

**Editor 2D — medição obrigatória do CodeMirror (03/07/2026):** o agendador interno de medição do CodeMirror **não dispara** no nosso bundle; sem `view.measure()` explícito o gutter fica com alturas estimadas (14px vs 26px reais) e a numeração desalinha progressivamente. O contrato `01` tem `medirEditor2D()` (2 ciclos: alturas + compensação do padding), chamada no `renderEditor2D` e 360ms depois. Qualquer novo uso do CodeMirror deve repetir esse padrão. Duplo clique no editor seleciona o código CNC inteiro (handler `onEditorDblClick`).

**Favoritos (03/07/2026):** snippets (`.snip-favbtn`/`.sp-favhead`) e CodeCombo (`.cc-favbtn`/`.cc-grp-fav`) têm estrela SVG (padrão funcional do DS) e bloco "★ Favoritos" fixo no topo; persistência em `localStorage` (`flownc.favSnips` código+conteúdo · `flownc.favCodes` código). A seta do CodeCombo abre **sempre a lista completa** (filtro só ao digitar). DS v2.16.x.

**Boot do EXE à prova de falhas (03/07/2026):** `main.py` testa gravação na pasta do exe logo no início (ZIP não extraído/pasta protegida → aviso "extraia o ZIP" em vez de morte silenciosa) e envolve todo o boot em try/except com MessageBox nativo (ctypes). Regra: nenhuma falha de inicialização pode ser silenciosa — o excepthook do Qt só existe tarde demais.

**SmartScreen — estratégia (03–04/07/2026):** beta sem assinatura digital → seção de download do site tem guia visual redesenhado em 3 passos: timeline vertical com step-cards numerados, hover interativo e simulações visuais da tela azul do Windows. Após clicar em "Baixar", formulário transforma: campos somem, ícone ✓ verde aparece + botão laranja em destaque "⚠️ Instruções importantes para a instalação" que rola suavemente até a seção `#instrucoes`. No lançamento pago: assinar com **Azure Trusted Signing** (~US$10/mês, exige CNPJ) — decisão registrada; EV/Store descartados por ora.

**Planos REDESIGN-GERAL atualizados (04/07/2026):** 5 planos em `docs/PLANEJAMENTO/REDESIGN-GERAL/` agora incluem: metas quantitativas de performance (LCP ≤ 3s, CLS ≤ 0.1, peso Desktop ≤ 800KB), paleta HSL com 6 cores, tipografia Inter (substitui IBM Plex Sans — marcada 🔶 p/ aprovação), lazy-loading obrigatório, prompts detalhados de geração de imagem com resolução/tamanho máximo/formato (WebP q80), e diretrizes de micro-animações CSS leves (só transform/opacity, prefers-reduced-motion, ≥ 60fps, zero libs JS).

**Revisão dos planos REDESIGN-GERAL (04/07/2026, sessão 9):** processo = revisar **um plano por vez com gate "pode seguir"**. `00-VISAO-GERAL.md` → v1.1: fonte das metas corrigida de Inter para **IBM Plex Sans/Mono** (canônica da marca — Inter é o genérico proibido), removida ferramenta inexistente `visual_check.py` (verificação real: porteiro + pytest + `qa_agent_test.py` + protocolo de revisão visual), LCP ajustado para 2,5s/Fast-3G (3s/Slow-3G era impossível com 800 KB). **Pendente decisão do Mestre no P1:** proposta 🔶 Inter + paleta HSL (recomendação: manter IBM Plex). `02-DS-PAGINA` virou par espelhado `.md` v2.0 (Tema Claro VC + tratamento de fotografia industrial) + `.html` navegável (a fundir no P1 e arquivar).

**Calculadora de tráfego/investimento/retorno (04/07/2026):** protótipo HTML funcional (funil de aquisição: visitantes→leads→clientes, ROI, CAC, LTV) registrado como objetivo futuro pós-v4 em `docs/PLANEJAMENTO/CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md`. Tokens visuais compatíveis com o DS; zero dependências; integração futura como tela/gaveta do painel via QWebEngineView.

**Melhorias e micro-animações do Painel (04/07/2026, Sessão S3/S4 do PLANO-04):** implementadas correções visuais moderadas em `01-PAINEL-CONTRATO-VISUAL.html`. 1. Acessibilidade global ativada via `@media (prefers-reduced-motion: reduce)` no topo do CSS para suprimir animações e transições. 2. Adicionado hover lift (`translateY(-1px)`) em botões principais (`.btn.cta`, `.btn.sec`, `.ghost`), scale sutil de `1.005` no hover do explorer (`.exprow`), e slide-in animado (`toast-slide-in`) na entrada de toasts. 3. Símbolo oficial da marca (`marca_velocidade.png`) inserido na sidebar/menu lateral como `.sbnav__brand`, agindo como flowmark unificado e responsivo ao colapso do menu. 4. Criado pop-up elástico de scale no chip aplicado (`.chip.applied`) e no ícone check (`.ci`). Sincronizado com o embutido e validado com 255 testes pytest verdes.

---

**Auditoria/Refatoracao FlowNC — Fase 1, 2 e 3 CONCLUIDAS (05/07/2026):** `RELATORIO-AUDITORIA.md` (Fase 1) + `docs/operacional/REVISAO-FASE-1-AUDITORIA.md` (revisao) geraram `docs/PLANEJAMENTO/PLANO-EXECUCAO-AUDITORIA-REFATORACAO.md` (Fase 2, 6 itens) — todos executados na Fase 3, um commit isolado por item, 257 testes pytest verdes + ruff limpo + mypy sem novos erros + `qa_agent_test.py` 17/17, nenhum impasse:
- **ITEM-01:** removidos 192 arquivos/~123MB de build antigo do PyInstaller versionados por engano (`flownc/_arquivado_build_antigo_2026-06-15/`); `.gitignore` cobre recorrencia.
- **ITEM-02:** `flownc/tools/visual_check.py` (caminhos quebrados) arquivado em `_arquivo/2026-07-05/` (decisao do Mestre: arquivar, nao restaurar); corrigida a contradicao na linha 206 deste doc, que citava o script como "trava visual automatizada" — agora aponta para `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` (processo vigente).
- **ITEM-03:** `runCheck()`/`_scan_lote()` (`ui/web_bridge.py`) agora capturam snapshot de `mtime_ns` por programa; `publish()` valida contra esse snapshot antes de gravar — se o arquivo mudou no disco desde a ultima Conferencia (editor externo, CAM), aborta a gravacao DAQUELE arquivo com erro claro em vez de sobrescrever.
- **ITEM-04:** `core/file_handler._read_cache` trocou a chave de invalidacao de `st_mtime` (float) para `st_mtime_ns` (int) — reduz a janela de leitura obsoleta.
- **ITEM-05:** mapeamento (`docs/PLANEJAMENTO/MAPEAMENTO-MOTOR-DE-LOTE.md`) confirma `ui/lote_scan.py` como unico motor real de producao (usado por `web_bridge.py` e pelo fallback Qt); `core/replacement_plan.py` so serve o `cli.py` (destino em aberto); `program_list_v4._verificar_conflito_edicao` e uso interno do fallback. Proposta (nao executada): migrar `ui/lote_scan.py` -> `core/lote_scan.py`, mecanico, numa etapa futura separada.
- **ITEM-06:** debounce (200ms) em `#file-search-input`/`#imp-search-input` no contrato `01-PAINEL-CONTRATO-VISUAL.html` — evitava reconstruir a tabela inteira do DOM a cada tecla digitada.

Fora de escopo (adiado de proposito): threading para `publish()`/`runCheck()`; migracao fisica do motor de lote; limpeza cosmetica do fallback Qt (`_repolish` duplicado, `file_row.py`) — so no Gate 7. Itens que continuam exigindo decisao do Mestre antes de qualquer acao: CRUD de presets (`preset_store.py`), `cli.py`, `settings_store.save_settings`, `rename_file.renomear_arquivo` (unitario), duplicidade `gera_brand.py`×`gera_logo_assets.py`. `undoLastSave()` **nao e** codigo morto — reservado em `07-ARQUITETURA.md:68`, nao tocado.

**Plano unificado UX Explorer revisado e granularizado (05/07/2026):** consolidado `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md` como plano mestre da frente UX Explorer, ja corrigido contra o estado real do repo (maquinas em estado misto, dependencia do Acesso rapido com o bloco G, criterio de `chip-editing`, pre-condicao da biblioteca tecnica e criterios mensuraveis para bug report, tutorial e microinteracoes). Para execucao por agente com pouco contexto, foi criado o roteiro operacional `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md`, que quebra a ordem em etapas curtas (`G0`, `A1a`, `A1b`... `Z1`) com leitura minima, ponto de parada e verificacao por sessao. Ao retomar esta frente, abrir primeiro esses dois arquivos e iniciar por `G0`.

**Execucao granular UX Explorer (06/07/2026):** concluídas as etapas D1/D2/E1/E2 do roteiro granular. O monitor de pasta passou a detectar mudancas externas com `FolderMonitor`, a bridge aplica merge nao destrutivo com `folderSync` e preserva selecao/edicoes, o importador recolhe a sidebar ao abrir e restaura a preferencia ao fechar, e a sidebar do painel foi compactada para caber inteira sem scroll em `1366x768`. O contrato visual `01` segue como fonte da UI real; `04-DESIGN-SYSTEM.md` documenta a densidade compactada.

**F1/F2 — chip-editing com confirmacao no backend (06/07/2026):** o lapis (`editChip`) no contrato `01` deixou de remover a chip de imediato — entra no estado `editingChip`/`.chip-editing` (ja estilizado desde B4) e so confirma com os botoes novos **Salvar alteracoes** / **Cancelar edicao** no compositor. `Cancelar` nao chama nada no backend (nada foi tocado ao entrar em edicao), entao o estado/ordem originais ficam intactos por construcao. Para `Salvar`, `flownc/ui/web_bridge.py` ganhou `FlowNCBridge.updateProgramEdit(program_id, edit_id, payload_json)`: substitui a edicao corrigida **no mesmo indice** da lista `self._edits` (nao no fim) — se a chip corrigida era a unica no escopo daquela edicao, troca no proprio lugar; se era compartilhada com outro programa, so a fatia deste programa sai (como `removeProgramEdit` ja fazia) e a corrigida entra logo em seguida, sem mexer na posicao das chips do outro programa. Isso evita a regressao de "corrigir uma chip do meio e ela pular pro fim da lista" que o padrao antigo (remover+criar sempre no fim) causaria. Proxima etapa real: G1 (migrar indice de maquinas para MAQ-01..05).

**Finalização da Página de Vendas v2 e Troca Atômica (06/07/2026):** concluído o desenvolvimento da sandbox `site/v2/`, com o `mobile.html` dedicado para celular e script `js/mobile.js` integrando captura de lead em segundo plano e honeypot. Realizada a **Troca Atômica (S8)** promovendo os arquivos da sandbox (`site/v2/`) para a raiz de produção (`site/`), após remoção das tags `noindex, nofollow` de sandbox. Atualizado o build do executável portátil (`FlowNC.exe` na pasta `flownc/dist/`) via script `build_exe.ps1` para incorporar o HTML atualizado do contrato canônico e resolver o erro de HTML embutido desatualizado no script `tools/verificar_projeto.py`. Suíte de testes Pytest (276/276) e ruff 100% verdes, e `verificar_projeto.py` retornando projeto limpo e validado.

**Auditoria do painel + reorganização documental (06/07/2026):** o plano UX Explorer (28 etapas, dado como 28/28) foi auditado contra o código real — a maioria correta, mas com divergências: lista não garante 10 programas visíveis, coluna Tipo só no backend (sem UI), "Acesso rápido" implementado mas não solicitado (Mestre mandou remover), botão do menu retrátil sem a alteração pedida. Entrevista de refinamento fechou todas as decisões → **fonte única vigente das correções: `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`** (18 tarefas com índice de acompanhamento). Decisões duradouras: barra de ações permanece (só o Acesso rápido sai); ordem oficial das colunas da lista = Checkbox · Programa · Indicadores · **Tipo** · Modificado · Tamanho · botão textual **"Editor 2D"** (não mais só o lápis) · Excluir; indicadores com slots fixos (menor não desloca os demais); botão do menu retrátil = **retangular sutil** (não redondo), replicado no DS; estado inicial minimalista com pulsação laranja no botão principal até a 1ª pasta + guia automático após boas-vindas; menus de ação só no Editor lotes (não no Editor 2D). Docs obsoletos arquivados em `_arquivo/2026-07-06/` (MANIFESTO). **Regra Global de acompanhamento de plano** agora vale para todo plano (índice numerado + modelo mínimo + riscar concluídas + resumo início/fim de sessão) — gravada no `~/.claude/CLAUDE.md`.

**Frente Refatoração da Página de Vendas + prioridade revista (06/07/2026):** a página v2 saiu com **1 versão** quando a pesquisa previa **3 (A/B/C)** e critérios ficaram sem atender; a estratégia de copy será **refeita**. Nova frente planejada em `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/` (plano `00` em 14 etapas + inventário `01`). **Prioridade revista pelo Mestre:** a próxima sessão é dedicada **só a Pesquisa e Estratégia de Copy** (etapas 3–6 + `BANCO-DE-IDEIAS-COPY.md` com múltiplas variações de headlines/subheadlines/propostas de valor/CTAs/ângulos) — **sem implementação, layout ou copy final** — e vem **antes** de retomar a implementação técnica da auditoria. `docs/PLANEJAMENTO/PLANO-EXECUCAO-PAGINA-VENDAS.md` (decisão "versão C única" de 03/07) fica **superado** por esta frente.

**Refatoração da Página de Vendas — sessão de estratégia de copy (2026-07-09):** executadas as etapas **3–10** do plano `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/00-PLANO-EXECUCAO.md` (só planejamento — nada foi ao site): proposta de valor (`03`), insumos/fatos verificáveis (`04`), matriz benefícios×objeções (`05`), estratégia revisada + `BANCO-DE-IDEIAS-COPY.md` (`06`), definição das 3 versões A/B/C (`07`) e esqueletos seção-a-seção A/B/C (`08`/`09`/`10`). **Decisões-chave da estratégia:** entrar pela dor concreta do operador (lote/alívio), segmentar em 3 versões com **uma emoção cada** (A custo/dono, B alívio/operador, C utilização/dono), promover o **alívio mental** a valor de 1ª linha, nomear a dor antes da categoria "editor". **Ressync do hero (confirmado pelo Mestre):** o site v2 em produção usa o H1 **"Edite 30 programas… sem medo de errar"** (ângulo operador) sobre um corpo de ângulo dono — a tensão que a refatoração corrige; `01-COPY-PAGINA.md` §1 e `05-BANCO-DE-COPY v2.md` §3 ressincronizados contra o `site/*.html` real (as marcações estavam trocadas: a headline Carlton "A máquina de meio milhão…" nunca foi ao ar). **Faltam etapas 11–14** (visuais, componentes, plano de implementação, gate) + 1–2 (triagem docs, auditoria da página). **Pendências do Mestre (não travam):** número de tempo economizado ("5h" agressivo × "10–20 min" do produto — Alerta nº 1 em `04`), validar fresa/hora-máquina, preços/planos, condição de fundador, qual dupla A/B/C estreia. ⚠ subheadline no ar tem "em tempo real" (beira o roadmap).

**Reversão do painel + publicação real do site/exe (08/07/2026):** o Mestre pediu para **retroceder o painel** (travava e elementos saíram do esperado). Achado-chave: a frente inteira do **plano granular UX Explorer** (`PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md`) vive em **apenas 2 arquivos** — o contrato `01-PAINEL-CONTRATO-VISUAL.html` (visual **+** JS) e `flownc/ui/web_bridge.py` (backend). Reverter = `git checkout b0eeedd -- <esses 2 arquivos>` (commit `a0f0128`); o site de vendas fica em arquivos separados e não é afetado; o histórico/planos permanecem. Depois: **build novo do `.exe`** (com a UI revertida) publicado no GitHub Releases substituindo o asset `FlowNC-Beta-4.0.1.zip`, e **correção do botão de download do desktop** (`site/js/script.js` apontava para `/assets/download/FlowNC_Beta.zip` inexistente → trocado pela URL do Release que o mobile já usava). **Aprendizados de publicação (antes indocumentados — agora em `PROTOCOLO-DE-DEPLOY-SITE.md`):** (1) branch de produção do Cloudflare Pages é **`master`**, não `main` (`--branch main` só gera Preview); (2) rodar o deploy **de dentro de `site/`** (`cd site && wrangler pages deploy .`) para o Wrangler ler o `site/wrangler.toml` — senão sai **sem as Functions e sem o D1** (sintoma: `GET /api/lead`=200, `POST`=405) e, como **o download só dispara após o cadastro do e-mail dar 200**, o download quebra; deploy correto imprime "Compiled Worker" + "Uploading Functions bundle"; (3) a v2 estava commitada mas **nunca publicada** (regra "commit sem push" → Cloudflare servia a v1 antiga até o deploy manual). Falha do `build_exe.ps1` no PowerShell 5.1 (stderr do PyInstaller vira erro terminante) contornada rodando o PyInstaller pelo Bash — registrado no `PROTOCOLO-DE-BUILD-EXE.md`.

**Correções do painel, Bug Report e Editor 2D (09/07/2026):** implementadas correções críticas de layout e de rede. 1. Corrigido o hover das linhas de programa (`.exprow`), removendo o `transform: scale(1.005)` que estourava as bordas do container e ativava o scrollbar horizontal indesejado da Área de Trabalho. Adicionado `overflow-x: hidden` a `.explorer-wrap` para maior robustez. 2. Removida a máquina "Torno Nardini" da base de dados ativa (`index.json`) e da interface mockada do seletor, promovendo "Centro Romi D800" a padrão. 3. Restaurada a bridge Python (`web_bridge.py`) para o commit verde `32bef7b`, resolvendo as regressões do backend (276 testes pytest verdes). 4. Implementado modal de Report de Bugs no HTML e integrado ao backend (`reportBug`). Injetado header `User-Agent: FlowNC-Desktop/{versao}` nas requisições HTTP para contornar o bloqueio WAF 403 (código 1010) da Cloudflare. 5. Redimensionado o painel de digitação de código do Editor 2D (`.editwrap`) para ocupar exatamente 35% da tela (`35vw`), permitindo que a lista de programas (`.file-list-wrap`) cresça flexivelmente no restante do espaço (`flex: 1`).

**Experimento Explorador + Área de Trabalho (10–11/07/2026) — frente ativa de redesenho do painel:** nova direção de UX nascida do contexto do Mestre (o operador vive no ciclo Explorador do Windows → Bloco de Notas → tabelas → calculadora; o FlowNC absorve tudo para o operador não precisar de outra ferramenta). Mockup funcional em **cópia isolada** `docs/experimento-explorer/01-MOCKUP-EXPLORER.html` (o contrato canônico `01` **não foi tocado**): tela **Explorador** (navegação de pastas, favoritos/recentes, busca) + trilho direito multi-funções (**Editor rápido** com CodeMirror, **Calculadora**, **Tabelas & Parâmetros** com persistência local) + modo **"Preparar lote"** (checkboxes contextuais + seletor de ponto zero + "Enviar para Área de Trabalho") + **Área de Trabalho** reformada (compositor removido do topo; lista em tela cheia agrupada por ponto zero com cabeçalhos sticky e drag & drop entre grupos) + **gaveta de Configuração** com 2 formatos ("Setup" humanizado que converte intenção em edições planejadas + "Por código" = compositor transplantado). Em 11/07 o Mestre decidiu **20 pontos de workflow/design item a item** — decisão-mãe: **grupo de ponto zero = destino declarado**, com 5 regras Fanuc (a Conferência detecta o WCS no arquivo e gera a troca, mostrando no relatório; multi-WCS = aviso de conflito, nunca troca cega). **Fonte de verdade das regras do painel novo: `docs/experimento-explorer/03-DECISOES-PAINEL.md`** (+ `00-ESPECIFICACAO.md` com o adendo do contexto, `02-CRITICA-WORKFLOW-DESIGN.md` com as 20 críticas/decisões, `NOTAS-DS.md` com os componentes a catalogar). **Rodada 2 do Mockup 100% Concluída:** dividida em 4 sessões e implementada no `01-MOCKUP-EXPLORER.html`: (1) coluna "Códigos" com badges G54/T01/S... e motor WCS de destino com alertas no relatório; (2) chegada pré-marcada na Área, carrinho multi-pasta `N selecionados ▾` e resumo em tempo real do Setup/Replicar com alcance; (3) cabeçalho agregado `.wo-head` de grupo com marcação em lote, filtro por Ponto Zero (`[x] G54`) no modal de confirmação de execução, utilitários no trilho unificado e botão "Usar no campo RPM (S)" na Calculadora; (4) rótulos visíveis em caráter permanente sob os ícones do trilho lateral, abas `Setup | Por código`, botão `⭐` na barra de caminho com divisão `Pastas recentes`/`Programas recentes`, relatório de execução com 2 saídas explícitas (`Limpar concluídos` / `Voltar ao Explorador`) e compactação automática de colunas (`Modificado`/`Tamanho`) em telas `≤1366px` quando qualquer gaveta lateral estiver aberta. Próximos passos: apresentação/homologação final do protótipo ao Mestre → só então atualizar DS/contrato canônico e portar ao app (`flownc/ui/`).

**Rodada 3 do Mockup — refino de clareza (17/07/2026), 8/8 etapas concluídas e validadas pelo Mestre no navegador:** regra A1 (destino declarado) fechada de ponta a ponta — nenhum chip explícito de ponto zero sobra em lugar nenhum, campo "De/Para" da aba Substituir bloqueia G54–G59/G54.1; relatório ganhou 2 modos (Conferência ≠ Execução, nunca mais mostra "Limpar concluídos" antes de gravar); contagens agregadas (rodapé/cabeçalho de grupo/prévia viva) passaram a sair de uma função única (`countPlanned`); regra de conflito multi-ferramenta espelhando a regra 3 do WCS (`fxCheckTools`); linha discreta de orientação de etapa no topo da Área de Trabalho. Detalhe completo (Problema/Decisão/Por quê por item) em `docs/experimento-explorer/03-DECISOES-PAINEL.md` §11; plano de execução em `docs/experimento-explorer/PLANO-EXECUCAO-MOCKUP-RODADA-3.md`. Segue mockup isolado — nada portado ao contrato canônico ou ao app ainda.

**Rodada 4 do Mockup — clareza de propósito + trilho direito (19/07/2026), 5/5 itens concluídos:** decisão A do Mestre = clique no programa **já abre editando** (velocidade é o diferencial; a alternativa "visualizador só-leitura" foi descartada); proteção passa a ser o **Desfazer fantasma→aceso** (sempre presente, acende em laranja a qualquer edição, 2 degraus: desfaz edição não salva → desfaz a própria gravação via `fxPrevSaved`); atalho **"Editar em lote →"** dentro do Editor rápido (liga Preparar lote com o programa no carrinho); **importador antigo removido de vez** (aba "Adicionar pasta"/"Trocar pasta…" — o Explorador cobre o fluxo; entradas da Área de Trabalho levam a `goScreen('explorer')`; código morto marcado NÃO portar); trilho com rótulos desambiguados (**"Editor G-code"** lote × **"Editor rápido"** Explorador) + divisor ação×apoio (`.drawer-sep`); linha de contexto `.fx-context` no topo ("Um programa … · Vários de uma vez …"). Regras: `03-DECISOES-PAINEL.md` §12 · componentes novos: `NOTAS-DS.md` itens 15–17. Validação visual do Mestre (R1) pendente.

**Entrega Interativa v2 (19/07/2026) — padrão canônico aprovado:** `docs/_canonico/11-ENTREGA-INTERATIVA.html` reescrito no DS (temas claro/escuro oficiais, IBM Plex) com **payload JSON de blocos tipados** (resumo · decisoes · metricas · plano · comparacao · codigo · arquivos · comandos_qa · proximos_passos — schema em comentário no próprio arquivo) e **decisões clicáveis** (toggle tri-estado, segmentado, slider com `previa:"fonte"`, checkboxes) devolvidas via botão **"Copiar respostas"** (Mestre cola no chat). Compatível com o payload v1 antigo. Regras de uso: `AGENTS.md` §Regras de Entrega + gatilho permanente no `CLAUDE.md`; componentes candidatos ao DS em `docs/operacional/NOTAS-DS-ENTREGA.md` (catalogação no `03`/`04` só com gate).

## 18. Índice de docs — o que cada agente deve verificar (detalhe sob demanda)
Abra **só** o que a tarefa exigir:
- **Contrato visual do painel (PRINCIPAL):** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (mockup aprovado — fonte única de layout/comportamento).
- **Tokens/componentes:** `docs/_canonico/03-DESIGN-SYSTEM.html` (HTML = verdade) + `docs/_canonico/04-DESIGN-SYSTEM.md` (+ `docs/_canonico/05-MAPA-ELEMENTOS.md`, derivado).
- **Guia de interações:** `docs/_canonico/09-GUIA-INTERACOES.md`.
- **Detalhes técnicos (pastas, módulos, caminhos):** `docs/_canonico/07-ARQUITETURA.md` — inclui o **contrato de domínio CNC** (tokenização/borda, encoding/EOL/BOM, estados do lote/alteração, edge cases).
- **Produto e decisões:** `docs/_canonico/06-PRD.md` (não-objetivos, personas, riscos e métricas) + `docs/_canonico/08-DECISOES.md`.
- **Como rodar / comandos de teste:** `CONTRIBUTING.md` (raiz).
- **Testes práticos / QA (só abrir quando o Mestre pedir para testar):** `docs/operacional/PROTOCOLO-DE-TESTES.md` — protocolo executável (`flownc/tests/qa_agent_test.py`), o que já foi testado, armadilhas e histórico.
- **Limpeza / arquivamento de docs (só abrir quando o Mestre pedir limpeza):** `docs/operacional/PROTOCOLO-DE-LIMPEZA.md` — como arquivar (não apagar) documentos obsoletos em `_arquivo/`, com proposta+aprovação e manifesto.
- **Build/atualização do `.exe` (só quando pedir buildar/empacotar):** `docs/operacional/PROTOCOLO-DE-BUILD-EXE.md` — porteiro → build → conferência do HTML embutido → publicar no GitHub Releases.
- **Publicar o site / ver leads (quando pedir subir a página, deploy do site ou ver os cadastros):** `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md` — deploy Cloudflare Pages (branch `master`, de dentro de `docs/site/`), armadilhas das Functions/D1 e como consultar os leads.
- **Criar página de vendas nova / reformar estruturalmente (blueprint seção a seção):** `docs/operacional/protocolo_pagina_vendas_flownc/PROTOCOLO.md` — protocolo próprio do FlowNC (não o genérico SaaS/B2B), ficha do produto pré-preenchida, branches fixos, 2 gates do Mestre (blueprint → contratos 🔶 → HTML).
- **LP v4 (frente ativa, 2026-07-16 → 17):** nova página de vendas. Copy aprovada 10/10 seções + revisão crítica de 2026-07-17 em `docs/site/LP_v4/LP_v4_copy-secoes.md`; decisões em `LP_v4_aprovado.md`. **Contratos com GATE 2 APROVADO (2026-07-17):** PARTE E do `01-COPY-PAGINA.md` (com 3 exceções de regra decididas em E.0: CTA "Baixar o FlowNC grátis", data 01/09/2026 no H2 da S7, microcopy nova), §8 do `02-DS-PAGINA.md`, §5 do `03-SPEC-IMAGENS.md`. **Imagem de IA liberada pelo Mestre (2026-07-17)** — exceto simulando tela do app/prova (`02-DS` §5). Animações: 12 sugestões numeradas 🔶 em `LP_v4_animacoes.md` (aguardam aprovação por número). **Vídeo: roteiro OFICIAL APROVADO** `LP_v4_roteiro-video.md` (41s, 7 cenas, 30 programas, troca única G54→G55, teaser ~10s cortado do mesmo vídeo); a animação HTML de 8 programas (`docs/site/v3/demo-anim.html`) fica separada, fora de uso por enquanto. Regras vinculantes do Mestre: persona = fresador/operador; copy curta sem storytelling; página 100% anônima; backup NÃO é argumento de venda; "salvar" nunca "gravar"; visual = 2 fotos do setor de fundo + 1 vídeo demo + tipografia (print só no guia de instalação). **HTML construído e refinado** em `docs/site/_refino/lp-v4/` (ainda NÃO no ar). **Validado pelo QA `docs/operacional/protocolo_validador_pagina_vendas/` — score 90,2/100** (2 rodadas: #1 88 → #2 90,2 após a correção do E2, 2026-07-18). **VIDEO-01 produzido (v3, 46,8s) e EMBEDADO na área de refino (2026-07-20):** mídia em `_refino/lp-v4/assets/media/` (o site nunca referencia `VIDEO-01/producao/` direto); Seção 2 = `preload="none"` + `<source>` WebM→MP4 + poster WebP q80 + `width/height`; Topo = teaser 10,8s `autoplay muted loop preload="metadata"` (só MP4 — não existe WebM do teaser). O sync dos 3 passos em `assets/js/lp-v4.js` usa **marcos absolutos medidos** (`PASSO_2_EM = 9`, `PASSO_3_EM = 25`) — refazer a medição se o vídeo for regravado. QA reexecutável: `_sessao/qa_video01_embed.py` (11 checagens do `02-DS` §8.1; medido 825 KB de carga inicial, CLS 0). Próximo: capturar SMART-02 + depoimentos de beta (fraqueza nº1 = Prova/D) + (opcional copy) enxugar F2; promoção a `docs/site/index.html` + deploy só com ordem.
- **Plano de execução vivo:** `PLAN.md` (raiz).
- **Histórico de versões/changelog:** `docs/operacional/HISTORICO-VERSOES.md` (só em tarefa de versionamento).
- **Estado entre sessões:** `HANDOFF.md`.
- **Grafo de conhecimento do código / diagnóstico (só o app):** `docs/_canonico/graphify/LEIA-ME.md` — graphify (local, sem custo) mapeia `flownc/`; painel legível `PAINEL-PADRAO.html` (saúde/hotspots/limpeza) + acervo `fotos-do-mapa/`. Atualizar: `graphify . --code-only` + `graphify cluster-only .` + `python tools/graphify_painel.py`. **Nunca `graphify update`** (polui o grafo). Falsos-positivos ("código morto"/"fora do lugar") exigem conferência.
- **Protocolo do Painel de Gestão (para agentes e Mestre):** [PROTOCOLO-PAINEL-GESTAO.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/operacional/PROTOCOLO-PAINEL-GESTAO.md) — especificação da API, leitura/escrita e regras de sincronização.


---

**Posicionamento Oficial de Mercado (12/07/2026):** Após pesquisa de mercado abrangente nas frentes de concorrentes, busca de usuários, SEO e terminologia oficial da indústria, ficou definido que a categoria comercial do FlowNC é **Editor CNC** (em inglês, **CNC Editor** ou **CNC Program Editor**). O termo *"Editor CNC em lote"* foi descontinuado como categoria por não possuir reconhecimento no mercado ou volume de busca. A capacidade de **edição em lote** é mantida como a principal proposição de valor e diferencial competitivo do produto na copy de vendas e comunicação (não como categoria). A "verificação" textual do FlowNC não deve ser confundida com software de simulação cinemática 3D (ex: Vericut).

> **Regra:** este `CONTEXTO-FLOWNC.md` é o **único documento de contexto / fonte da verdade**; o **mockup `01-PAINEL-CONTRATO-VISUAL.html` + design system** são o **contrato visual**. Os demais são apoio (detalhe sob demanda). Se algum conflitar com este, **este prevalece** — e a divergência deve ser corrigida.

> **Regra de Build da Animação-Demo (14/07/2026):** O arquivo de animação-demo da página de vendas (`docs/site/v3/demo-anim.html`) é gerado automaticamente pelo script `tools/build_demo_anim.py` a partir do contrato visual `01-PAINEL-CONTRATO-VISUAL.html` injetando o auto-player JS. **Nunca edite `demo-anim.html` manualmente.** Toda alteração visual deve nascer no contrato e ser compilada para a demo rodando o script de build.


