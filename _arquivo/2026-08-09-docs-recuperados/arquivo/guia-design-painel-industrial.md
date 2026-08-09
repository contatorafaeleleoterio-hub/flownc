# Guia de Design de Painéis Industriais
### Metodologia profissional para interfaces operador-máquina (HMI) em ambientes de chão de fábrica

> **Como este guia se encaixa no FlowNC.** Este é o **material metodológico de base** da frente de descoberta descrita em `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md`. Ele define *o processo* para chegar a um bom painel — não decide, por si só, o desenho final. Em particular, a ordem `configurar → selecionar → executar` aparece aqui como **hipótese forte e bem fundamentada**, mas que será **reavaliada contra a tarefa real do operador** naquela frente, e não tratada como conclusão fechada.

---

## Por que esse problema é diferente de UI "normal"

Painéis para operadores de máquina não seguem as mesmas regras de SaaS, apps mobile ou dashboards corporativos. Existe uma norma internacional específica para esse domínio: **ANSI/ISA-101.01-2015 — *Human-Machine Interfaces for Process Automation Systems***, usada por engenheiros de automação para projetar HMIs (Human-Machine Interfaces) em ambientes industriais — exatamente a categoria do seu sistema.

Os princípios centrais da ISA-101 que se aplicam diretamente ao seu caso:

- **Relevância sobre detalhe**: mostrar só o que o operador precisa para decidir, nada além disso.
- **Fundo neutro, cor reservada para anomalia**: cores fortes só aparecem quando algo precisa de atenção. Em operação normal, a tela deve ser visualmente "quieta".
- **Hierarquia de overview → detalhe**: o operador vê o panorama primeiro, e mergulha em detalhe só quando precisa.
- **Design baseado em tarefa, não em equipamento**: a interface é organizada pelo que o operador *faz*, não pela estrutura técnica do sistema por trás.

A literatura do ASM Consortium (Abnormal Situation Management) é frequentemente citada com estimativas de que HMI mal projetada contribui para uma parcela expressiva das situações anômalas em operações industriais (números na faixa de ~40% aparecem nessas fontes), e que HMIs bem projetadas reduzem erro do operador de forma relevante (estimativas usuais na faixa de 40-60%). Trate esses valores como ordens de grandeza referenciadas, não como medições exatas do seu caso. O ponto que importa independe do número preciso: a qualidade do painel não é estética — é uma variável direta de erro operacional. No seu contexto, sem risco de segurança física, o "erro" equivale a programa errado enviado, retrabalho, ou parada de máquina.

---

## Parte 1 — O processo que engenheiros seniores realmente seguem

Não existe um "pulo do gato" único. Existe uma sequência. Pular etapas é a causa mais comum de painéis que tecnicamente funcionam mas que os operadores não conseguem usar sem treinamento extensivo.

### Etapa 1 — Análise de tarefa (Task Analysis)

Antes de qualquer wireframe, mapeia-se a tarefa real do operador, passo a passo, no mundo físico — não no software. Você já fez parte disso ("mapeei o fluxo executado pelo operador"). O que costuma faltar nessa etapa:

- **Frequência**: quais ações o operador faz 50x por dia vs. 1x por semana? A ação frequente precisa de menos cliques, mesmo que isso signifique mais complexidade nas ações raras.
- **Janela de decisão**: quanto tempo o operador tem para decidir antes de a ação ter consequência (programa errado na máquina, por exemplo)?
- **Estado mental no momento da tarefa**: o operador está parado, focado, com tempo para ler? Ou está no meio de outra tarefa, sob pressão de tempo?
- **Pontos de erro históricos**: onde, hoje, no processo manual, o erro acontece? Isso vira requisito de prevenção de erro no design (Etapa 5).

Resultado dessa etapa: uma lista de tarefas ordenadas por frequência × criticidade. Essa lista define a hierarquia visual do painel — não o inverso.

### Etapa 2 — Arquitetura da informação (Information Architecture)

Aqui se decide *o que existe na tela* antes de decidir *como aparece*. Pergunta central: o operador precisa ver tudo de uma vez, ou navegar entre estados?

Técnica usada por times seniores: **Card Sorting** simplificado — listar todas as ações/informações possíveis em post-its (físicos ou digitais) e agrupá-las por proximidade de uso real, não por categoria técnica. O agrupamento que emerge naturalmente costuma virar os painéis/seções da interface.

No seu caso, você já chegou a um princípio candidato por conta própria: **configurar → selecionar arquivos → executar**. Essa é uma hipótese de arquitetura plausível — ela tenta seguir a ordem mental do operador, não a ordem de implementação do sistema. Esse é exatamente o tipo de insight que costuma vir da Etapa 1 bem feita; o passo seguinte é confirmá-lo (ou ajustá-lo) contra a lista de tarefas real, não assumi-lo como dado.

### Etapa 3 — Fluxo de interação (Interaction Flow / Wireflow)

Aqui se desenha o caminho que o operador percorre, estado por estado, incluindo os caminhos de erro — não só o "caminho feliz". Um wireflow profissional sempre documenta:

- Estado inicial
- Ação do operador
- Resposta do sistema
- Caminho de sucesso
- Caminho de erro (e como o operador se recupera)
- Estado final

A pergunta que separa um wireflow amador de um profissional: **"o que acontece se o operador errar aqui?"** — perguntada em todo passo, não só no final.

### Etapa 4 — Sistema visual (Visual Design System)

Só agora se decide cor, tipografia, espaçamento. Antes disso é prematuro. Princípios aplicáveis ao seu domínio:

- **Lei de Fitts**: alvos clicáveis maiores e mais próximos do ponto de atenção do operador são mais rápidos de acionar e geram menos erro. Botões de ação crítica (executar, enviar para máquina) devem ser grandes, não decorativos.
- **Lei de Hick**: quanto mais opções simultâneas, mais devagar a decisão. Cada escolha visível na tela tem custo cognitivo. Quando duas ações nunca aparecem juntas na vida real (ex: "configurar regra" e "executar"), elas não precisam competir visualmente na mesma tela.
- **Cor com significado único**: se laranja significa "ação primária" em um lugar, ele não pode significar "alerta" em outro. Consistência semântica de cor é mais importante que variedade. (No FlowNC isso já está definido: **azul = marca/estrutura**, **laranja = ação**.)
- **Hierarquia tipográfica restrita**: 3 a 4 tamanhos de fonte no máximo. Mais que isso, o olho do operador perde a noção de prioridade.

### Etapa 5 — Prevenção e recuperação de erro

Esta é a etapa mais frequentemente subestimada e a que mais reduz erro operacional. Técnicas padrão:

- **Confirmação proporcional ao risco**: ações reversíveis (mudar um filtro) não precisam de confirmação. Ações irreversíveis ou que afetam a máquina física (enviar programa) precisam de uma confirmação explícita — mas só uma; confirmação em excesso vira ruído que o operador aprende a ignorar.
- **Preview antes da execução**: sempre que possível, mostrar o que vai acontecer antes de a ação ser disparada. No seu caso: mostrar quais arquivos serão afetados e quais regras serão aplicadas antes do operador clicar em "executar". Isso conversa com a hipótese de "configurar antes de selecionar", mas vale como princípio por si só, qualquer que seja a ordem final do painel.
- **Estado do sistema sempre visível**: o operador nunca deve precisar adivinhar se uma ação foi concluída, está em andamento, ou falhou. Isso é o princípio "visibilidade do estado do sistema" de Nielsen, e é crítico em ferramentas que enviam comandos para máquinas físicas.
- **Desfazer ou reversão clara**: quando reversão não é possível tecnicamente (programa já foi enviado), a interface precisa deixar isso explícito antes da ação, não depois.

### Etapa 6 — Prototipagem e validação

Times seniores não vão direto para código. A sequência padrão:

1. **Wireframe de baixa fidelidade** (papel, ou ferramenta simples): testa só o fluxo e a hierarquia, sem cor ou estilo. Objetivo: validar se a ordem das ações faz sentido antes de investir em visual.
2. **Protótipo navegável de média fidelidade**: já com hierarquia visual real, mas sem polimento final. Objetivo: validar com 2-3 operadores reais se eles entendem o fluxo sem explicação prévia.
3. **Teste de usabilidade informal**: sentar com um operador, dar uma tarefa real, e *não falar nada* enquanto ele tenta. Onde ele hesita, clica errado, ou pergunta "e agora?" — é exatamente onde o design tem um problema, não o operador.
4. **Iteração**: corrigir os pontos de hesitação, repetir com outro operador se possível.

Esse ciclo é mais importante do que qualquer escolha visual. A maioria dos painéis industriais mal sucedidos pula direto da Etapa 2 para o código.

---

## Parte 2 — Padrões de interação aplicáveis ao seu caso

Considerando que seu sistema lida com **processos repetitivos, seleção de arquivos, configuração de regras, e envio para máquina**, três padrões de interação são os mais relevantes. Cada um é um **candidato a avaliar** na frente de descoberta — não uma escolha já feita.

### Wizard (assistente passo a passo)
Bom para: tarefas pouco frequentes, onde o operador precisa de orientação explícita.
Ruim para: tarefas de alta frequência — o wizard se torna fricção repetitiva depois da primeira vez.

### Painel persistente com zonas fixas (área de trabalho em tela única)
Configurar → Selecionar → Executar, sempre visíveis, sem navegação entre telas.
Bom para: operadores experientes que repetem a tarefa dezenas de vezes por dia. Reduz cliques e mantém contexto visível o tempo todo — alinhado ao princípio "overview antes do detalhe" da ISA-101.
É um **forte candidato** para o seu caso de uso. A hipótese de **configurar antes de selecionar** tem um argumento de prevenção de erro a seu favor (reduz a chance de o operador aplicar a regra errada a um arquivo já escolhido), mas deve ser confirmada contra a tarefa real do operador na Etapa 1 — pode ser que selecionar primeiro, ou um híbrido, encaixe melhor no fluxo mental dele.

### Dashboard de monitoramento + ação
Se parte do seu sistema envolve acompanhar o status de múltiplas máquinas ou múltiplos jobs em andamento, isso é uma camada separada do fluxo de configuração — não deve compartilhar tela com a área de edição/configuração. Mistura das duas é uma causa comum de painéis confusos.

---

## Parte 3 — Checklist de implementação (ordem recomendada)

Use esta ordem para o seu projeto atual:

**Fase 1 — Antes de qualquer tela**
- [ ] Lista de tarefas do operador ordenada por frequência × criticidade
- [ ] Mapa dos pontos de erro do processo manual atual
- [ ] Definição clara de quais ações são reversíveis e quais não são

**Fase 2 — Arquitetura**
- [ ] Agrupamento de ações/informações por proximidade de uso real (não por categoria técnica do sistema)
- [ ] Validação (ou ajuste) da hipótese de fluxo configurar → selecionar → executar contra a lista de tarefas da Fase 1
- [ ] Wireflow incluindo caminhos de erro, não só o caminho feliz

**Fase 3 — Visual**
- [ ] Paleta com cor reservada para estado/alerta, não decorativa (você já tem isso definido com o laranja como ação — mantenha essa disciplina semântica)
- [ ] Hierarquia tipográfica de no máximo 3-4 tamanhos
- [ ] Alvos clicáveis de ações críticas maiores e isolados de ações secundárias

**Fase 4 — Segurança operacional**
- [ ] Preview do que será executado antes da confirmação
- [ ] Confirmação explícita apenas em ações irreversíveis
- [ ] Indicador de estado do sistema sempre visível (ocioso / processando / concluído / erro)

**Fase 5 — Validação**
- [ ] Protótipo navegável testado com pelo menos 2 operadores reais antes do código final
- [ ] Observação silenciosa da tentativa de uso, sem explicação prévia
- [ ] Iteração nos pontos de hesitação identificados

---

## Síntese

O erro mais comum em painéis industriais não é estético — é arquitetural. Times seniores investem a maior parte do esforço nas Etapas 1 e 2 (tarefa e arquitetura), porque erro ali se propaga para todo o resto do sistema e é caro de corrigir depois. O visual (Etapa 4) é a parte mais rápida de acertar quando as etapas anteriores foram bem feitas — e é também a parte que mais gente tenta resolver primeiro, na ordem errada.

No seu caso específico, o princípio que você identificou — **configurar antes de selecionar, selecionar antes de executar** — é uma **hipótese de arquitetura forte e com fundamento de prevenção de erro**, alinhada aos princípios da ISA-101. Mas, conforme `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md`, ela entra na frente de descoberta como hipótese a **validar, ajustar ou confirmar** contra a tarefa real do operador — não como regra fechada antes da análise. Se, ao fim da descoberta, ela se sustentar, aí sim vale formalizá-la como âncora semântica do projeto; até lá, é a melhor aposta atual, não um dado.
