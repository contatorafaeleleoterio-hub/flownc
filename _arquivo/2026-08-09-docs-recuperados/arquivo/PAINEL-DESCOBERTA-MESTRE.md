# PAINEL · DESCOBERTA — DOCUMENTO MESTRE DE EXECUÇÃO

> **Para a IA/agente que vai executar a nova proposta de painel:** leia **apenas este arquivo**. Ele consolida, em um só lugar e na ordem da execução, tudo o que estava espalhado em 6 documentos + o HTML do design system. **Não varra o projeto. Não abra os insumos originais** — só use os ponteiros do §11 se faltar um detalhe pontual.
>
> **Status:** pronto para execução da FASE 1 · criado em 2026-06-21
> **Escopo deste doc:** apenas a **FASE 1 — Descoberta e Proposição do novo painel** (PLAN.md). Termina entregando um blueprint textual + wireframes de baixa fidelidade para o GATE 1.
> **Substitui a leitura de:** `guia-design-painel-industrial.md`, `PLANO-NOVA-PROPOSTA-PAINEL.md`, `CONTEXTO-FLOWNC.md`, `PLAN.md` (FASE 1), `design-system.html`, `DESIGN-SYSTEM.md`, `MAPA-ELEMENTOS.md`.

---

## 0. Como usar este documento

1. Leia os §1–§3 (missão, método, régua) antes de qualquer coisa — são o contrato de trabalho.
2. Os §4–§7 são o **material de base** (problema, produto, arquitetura atual, contrato visual). Consulte conforme a etapa exigir.
3. Os §8–§9 alimentam a fase criativa (hipótese, lacunas, padrões candidatos).
4. O §10 define o que entregar e os gates de aprovação.
5. **Regra de ouro desta fase:** *não se edita o app (`flownc/`) nem o mockup interativo*. O resultado é **texto + esboços de baixa fidelidade**. Código HTML/CSS de mockup só começa **depois** do GATE 1.

---

## 1. Missão, limites e critérios de aceite (FASE 1)

### 1.1 Missão
Construir uma **nova proposta de arquitetura de interação do painel** do FlowNC, guiada por **tarefa real e prevenção de erro** (não por estética). O método base é: **tarefa real → arquitetura da informação → wireflow → proposta do painel → validação**.

A ordem atual do app — `selecionar → configurar → executar` — **não é regra fixa**. A hipótese de inverter para `configurar → selecionar → executar` (ver §8) entra como **hipótese a validar**, não como conclusão.

### 1.2 O que ENTREGAR ao fim da fase (pacote completo)
- síntese do **problema operacional** do painel;
- **matriz** `tarefa × frequência × criticidade × risco de erro` (marcando fato / hipótese / lacuna);
- **diagnóstico** da arquitetura/interação atual e suas tensões;
- **2 a 3 alternativas** de arquitetura de interação (nível de fluxo e zonas, não visual);
- uma **recomendação principal + 1 reserva**, com justificativa **operacional**;
- um **blueprint textual completo** da nova proposta (zonas, fluxo, estados, ações);
- **wireframes estáticos de baixa fidelidade** (zonas e fluxos, sem polimento);
- um **plano posterior de mockup** HTML/CSS já quebrado em passos.

### 1.3 O que NÃO fazer nesta fase
- **Não editar** o app (`flownc/`) nem criar/editar mockup interativo (HTML/CSS).
- **Não tratar nenhum painel/tela/protótipo anterior como base** — o desenho é do zero (ver conflito C1 no §6.3). O painel antigo serve só como *retrato do estado atual a diagnosticar*.
- **Não chutar** dados de frequência/criticidade/erro que não existam — registrar como **lacuna explícita** (§8.2).
- **Não detalhar nem desenhar as funções futuras** (calculadoras, ISO, etc.) — elas só aparecem no menu como itens "em breve" (ver §5.7).
- **Não preencher etapa de visual** (cor/tipografia/espaçamento final) antes de a arquitetura estar fechada — visual é a parte rápida e vem por último.

### 1.4 Critérios de aceite (o plano só está pronto quando…)
- outro agente consegue criar a proposta sem inventar etapas;
- fica claro o que é **decisão tomada / hipótese / conflito / lacuna**;
- existe **método explícito** de comparação entre alternativas (não opinião visual);
- a proposta é guiada por **tarefa e prevenção de erro**;
- os **wireframes de baixa fidelidade são gate obrigatório** antes do mockup de alta fidelidade;
- o plano separa claramente **descoberta → proposta baixa fidelidade → mockup → app**;
- **nenhum passo edita o app ou o mockup interativo ainda**.

### 1.5 Os dois gates (paradas obrigatórias do Mestre)
- **🚦 GATE 1 — Aprovação Conceitual:** apresentar os wireframes de baixa fidelidade ao Mestre e obter "aprovado". **Sem isso, não inicia o mockup de alta fidelidade.**
- **🚦 GATE 2 — Aprovação Visual e de Fluxo:** apresentar o mockup HTML/CSS de alta fidelidade e obter "aprovado". **Sem isso, não inicia a implementação no app (FASE 2).**
- Convenção do Mestre: **pausar e reportar ao fim de cada etapa**, esperando "pode seguir" antes de prosseguir. Explicar termos técnicos em linguagem simples (o Mestre não é técnico em informática).

---

## 2. Método — etapas de trabalho (checklist)

As **8 etapas de trabalho** da fase (do plano) já casadas com as **6 etapas do método HMI/ISA-101** (do guia). Execute em ordem; o output de cada uma alimenta a próxima.

| # | Etapa de trabalho | Etapa HMI equivalente | Output |
|---|---|---|---|
| 1 | **Consolidar o problema operacional** — extrair fluxo atual, estados, pontos de erro, decisões travadas. Produzir a matriz `tarefa × frequência × criticidade × risco de erro`. Marcar fato vs hipótese. | Etapa 1 — Análise de Tarefa | síntese + matriz (§4 é a fonte) |
| 2 | **Mapear a arquitetura atual e suas tensões** — desenhar telas/zonas/decisões/confirmações do painel atual; achar onde mistura coisas demais; registrar conflitos. | Etapa 2 — Arquitetura da Informação | diagnóstico (§6 é a fonte) |
| 3 | **Definir critérios de desenho** — fixar a régua curta de avaliação (§3) + o critério da ordem. | (transversal) | régua aprovada |
| 4 | **Gerar 2–3 alternativas de arquitetura** — em nível de fluxo e zonas. Cada uma descreve: estado inicial, sequência, seleção de escopo, onde configura/revisa/executa, recuperação de erro, navegação às outras telas. Uma pode reusar a lógica atual; outra desafia a ordem; uma terceira híbrida. | Etapa 2 → 3 (Card Sorting + Wireflow) | 2–3 alternativas |
| 5 | **Escolher 1 direção principal + 1 reserva** — comparar contra a régua (§3). Justificativa **operacional**, não estética. | (decisão) | direção escolhida + reserva |
| 6 | **Transformar em blueprint textual** — objetivo do painel, zonas fixas, fluxo principal, ações primárias/secundárias, estados (vazio/erro/confirmação), seleção, revisão/execução, relação com as outras telas. | Etapa 3 — Wireflow | blueprint textual |
| 7 | **Wireframes de baixa fidelidade (GATE conceitual)** — esboços/diagramas de zonas estáticos, sem CSS/HTML polido, mostrando fluxo de telas e disposição. Validar com o Mestre → **GATE 1**. | Etapa 6.1 — Wireframe lo-fi | wireframes + aprovação |
| 8 | **Fechar o plano de mockup de alta fidelidade** — o que desenhar primeiro no HTML/CSS, quais telas precisam de interação real, quais decisões dependem dos tokens. (Mockup só inicia **após GATE 1**.) | Etapa 6.2 — protótipo média/alta fid. | plano de mockup em passos |

> **A pergunta que separa wireflow amador de profissional, feita em TODO passo:** *"o que acontece se o operador errar aqui?"* — não só no caminho feliz.

**Princípio de esforço (do guia):** times sêniores gastam a **maior parte do esforço nas Etapas 1 e 2** (tarefa + arquitetura), porque erro ali se propaga para todo o resto. Visual (Etapa 4) é o mais rápido de acertar quando o resto foi bem feito.

---

## 3. Régua de avaliação — critérios de desenho

Critérios **obrigatórios** para julgar qualquer alternativa de painel (§ Etapa 3 do método). Use como checklist comparativo entre as alternativas — não como opinião.

1. **Menor risco de erro operacional** — *prioridade absoluta*. (No FlowNC, sem risco físico, "erro" = programa errado enviado, retrabalho, parada de máquina.)
2. **Leitura imediata do próximo passo** — o operador sabe o que fazer agora sem treinamento.
3. **Estado do sistema sempre visível** — ocioso / processando / concluído / erro; nunca adivinhar.
4. **Confirmação proporcional ao risco** — ação reversível não pede confirmação; ação irreversível (publicar/gravar na pasta) pede **uma** confirmação explícita. Confirmação em excesso vira ruído que o operador ignora.
5. **Preview/conferência obrigatório antes de executar** — mostrar quais arquivos e quais regras serão aplicados antes do clique de execução. (Já é decisão firme: gravação real tem gate de conferência — §5.6.)
6. **Compatível com o design system aprovado** — cores, tipografia, bordas, componentes do §7.
7. **Flexibilidade estrutural** — a navegação e as telas do app se adaptam à melhor solução de fluxo (não o contrário).
8. **Critério da ordem (decisão explícita):** ao fim, decidir se `configurar → selecionar → executar` **permanece, muda ou vira variante híbrida** — com justificativa de tarefa (§8.1).

**Leis de usabilidade aplicáveis (do guia, Etapa 4):**
- **Lei de Fitts** — alvos de ação crítica (executar, publicar) **grandes e isolados**, não decorativos.
- **Lei de Hick** — cada opção visível custa decisão. Duas ações que nunca aparecem juntas na vida real (ex.: "configurar regra" e "executar") **não precisam competir na mesma tela**.
- **Cor com significado único** — laranja = ação em todo lugar (nunca alerta). Consistência semântica > variedade.
- **Hierarquia tipográfica restrita** — 3 a 4 tamanhos no máximo.

---

## 4. Problema operacional (base da Etapa 1)

### 4.1 O que é o FlowNC
App **desktop Windows, offline**, em **português do Brasil**, para **verificação, estabilização e edição em lote de programas CNC**. Analisa **vários programas ao mesmo tempo**, faz **alterações em massa**, **substituições pontuais** de códigos e garante programas **consistentes e prontos** para a máquina. Gravação segura (atômica + conferência dupla SHA-256, **sem backup** — a fonte de verdade é o PC dos programadores). Substitui o processo manual de abrir arquivo por arquivo no Bloco de Notas.

**Usuário no dia a dia:** operador/preparador/programador CNC de chão de fábrica, **geralmente não-técnico em informática**.

### 4.2 Fluxo real do operador (cenário G54/G55)
Duas peças fixadas, uma em **G54** e outra em **G55**; em alguns casos não basta substituir — é preciso **inserir blocos** (ex.: rotação de programa).
1. **Pontos de referência.** Após centrar os zeros, o operador vai ao PC e, com as folhas de processo, identifica qual peça usa G54 e qual usa G55 (marca à mão).
2. **Localiza os programas.** Abre a pasta e identifica sequência/numeração (ex.: `O2583`, `O2584`, `O2585`…).
3. **Edita e confere cada programa.** Abre, localiza códigos, edita, confere visualmente, navega para checar trechos/fim. Às vezes: adicionar linhas para ativar função; inserir blocos de **rotação**; verificar **prefixos**; **remover** comandos com **valor variável** (ex.: a palavra `S` + qualquer número).
4. *(Contexto, não coberto hoje)* **Retomada de usinagem:** se parou no meio, montar programa que reinicia só com os movimentos restantes.
5. **Salva e repete** para todos os programas da peça G54.
6. **Prepara para G55:** repete; os programas de G54 passam a usar **G55** como origem.
7. **Finaliza:** tudo conferido e salvo → arquivos vão para a máquina.

### 4.3 Os quatro desafios e a prioridade
| Prioridade | Problema | Status |
|---|---|---|
| 1 | **Preparação/adequação de programas** (ferramentas T/H, origem G54/G55/G56, substituir códigos, inserir blocos, remover comandos, conferir padrões) | coberto |
| 2 | **Validação/verificação** (garantir que comandos existam ou não — inclusive por **prefixo com valor variável**: `S1000`, `S2500`…) | coberto |
| 3 | Apoio técnico (parâmetros de corte, trigonometria) | futuro |
| 4 | Central técnica (roscas, ISO, tolerâncias, manuais, alarmes) | futuro |

A primeira entrega resolve **1 e 2**. O painel em descoberta serve a **1 e 2**.

### 4.4 Pontos de erro / impacto (vira requisito de prevenção)
- Editar em massa no "localizar e substituir" comum é perigoso: `M8` casa dentro de `M80`, `T1` dentro de `T1.0` → resolvido pela **Borda CNC** (regra de fronteira — ver §5.4).
- Medo de gravar errado → nunca gravar sem **conferência prévia com números reais**; gravação **atômica + SHA-256**.
- Falta de rastro → **Histórico** registra cada publicação.
- Impacto do erro: programa errado na máquina, retrabalho, quebra de ferramenta, colisão, parada de máquina, perda de produtividade.

### 4.5 Matriz a produzir (modelo — preencher na Etapa 1)
Montar `tarefa × frequência × criticidade × risco de erro`. Exemplo de linhas a avaliar (frequência/criticidade reais = **lacuna**, ver §8.2 — não chutar número):

| Tarefa | Frequência | Criticidade | Risco de erro | Fonte |
|---|---|---|---|---|
| Substituir código em lote (ex.: M8→M08) | alta (hipótese) | alta | alto (casamento parcial) | fato: §4.2/§4.4 |
| Inserir bloco (ex.: rotação após G54) | média (hipótese) | alta | alto (âncora inexistente) | fato: §4.2 |
| Remover comando com valor variável (`S…`) | média (hipótese) | média | médio | fato: §4.2 |
| Renomear programa | baixa (hipótese) | média | médio (nome repetido) | fato: §5.3 |
| Verificar se código saiu/existe (auditoria) | média (hipótese) | alta | alto (falso "ok") | fato: §4.3 |
| Conferir antes de publicar | toda publicação | crítica | — (é a trava) | fato: §5.6 |

> **Regra:** cada célula de frequência/criticidade marcada **(hipótese)** é lacuna até haver dado do operador real. O risco de erro e as tarefas em si são **fato** (vêm do fluxo documentado).

---

## 5. Produto e UX (restrições firmes que a proposta deve respeitar)

### 5.1 Os 5 pilares de experiência (toda decisão de interface valida contra eles)
- **Pilar 1 — CLAREZA:** elementos comunicam a finalidade no 1º contato; o estado inicial orienta por onde começar; mudanças de estado são perceptíveis. **Separar visualmente seleção, configuração, confirmação e execução.** Comunicar **o que será afetado** antes de executar.
- **Pilar 2 — EFICIÊNCIA:** com muitas opções, facilitar achar o relevante; minimizar esforço para itens recorrentes; em grandes conjuntos (centenas/milhares de arquivos) busca/filtro/atalhos/menos cliques; funções complementares perto do uso; áreas se adaptam ao volume real (sem espaço reservado a conteúdo inexistente).
- **Pilar 3 — CONSISTÊNCIA:** elementos equivalentes iguais; terminologia de chão de fábrica; nomes comunicam propósito.
- **Pilar 4 — SEGURANÇA/CONFIANÇA:** toda ação relevante dá retorno; processos longos comunicam estado (iniciou/andamento/concluiu) com progresso; rastreabilidade, reversibilidade, preservação dos originais, previsibilidade.
- **Pilar 5 — PRODUTIVIDADE:** o usuário entende quais arquivos entram na execução; operações em massa minimizam participação involuntária; reaproveitar configurações frequentes; listas extensas legíveis. **Experiente faz operação complexa com máxima eficiência sem comprometer a compreensão do iniciante.**

> **Síntese da UX:** o desafio não é só executar alterações, mas fazer o usuário entender rápido **o que pode fazer**, **o que já configurou**, **o que será executado** e **qual o resultado esperado** — em alto volume e alta repetição.

### 5.2 Os 10 princípios (a "constituição")
1. **Uma verdade por número** — nenhum contador estimado; números só após varredura real (conferência simula o mesmo encadeamento da publicação → número conferido = número gravado).
2. **Um caminho, uma lista** — a edição montada cai direto no lote; sem estágios intermediários nem botões duplicados.
3. **Nome do botão = efeito do botão** — "Conferir" só confere; "Publicar" grava.
4. **Lugares, não modos** — navegação por telas fixas numa barra lateral, não janelas sobrepostas. *(Ver tensão C2 no §6.3 — "4 lugares" está sob revisão.)*
5. **Gravação segura, sem backup no app** — atômica + SHA-256; no editor, "Desfazer" imediato após salvar.

### 5.3 Decisões de produto firmes (independem do desenho do painel)
- **Renomear programa:** muda só o **nome do arquivo no disco** (extensão preservada, conteúdo intocado); 1 por vez; prefixo + nº que **incrementa sozinho**; nomes repetidos **bloqueiam** a publicação.
- **Editor:** manter a vigia de alteração externa (avisar quando o arquivo muda fora do app + recarregar).
- **Verificação = capacidade dedicada:** varrer os programas marcados conferindo se códigos saíram/não existem (relatório **código × programa**); reusa o motor do core.
- **Salvar edição = reutilizável + multi-tipo:** blocos/renomear viram itens reutilizáveis; a configuração salva serializa troca + bloco + renomear.
- **Design-primeiro:** toda mudança de interface nasce no design **antes** de ir ao app.

### 5.4 Comportamentos do motor a respeitar (não regredir)
- **Borda CNC:** um código só casa isolado — `M8` **não** casa em `M80`, `M81`, `T1.0`. Regra de segurança nº 1.
- **Conferir ≠ Publicar:** conferir nunca grava; publicar grava atômico + SHA-256 duplo.
- **Edições rodam em cadeia, na ordem do lote** — e a conferência conta nessa mesma ordem (uma troca anterior pode mudar a âncora de um bloco posterior).
- **Remover = trocar por vazio**, sempre por escolha explícita; linhas que ficarem vazias são apagadas.

### 5.5 As duas bibliotecas (modelo de dados que o painel consome)
- **Biblioteca 1 — Consulta** (referência técnica): completa, organizada por categorias; serve para consultar/aprender. **Não** é usada pelo sistema para edições automáticas.
- **Biblioteca 2 — Operacional** (motor de edição): enxuta, só o que é usado; o operador adiciona/edita. **Não é base única** — tem **bases separadas por função**:
  - *Base de códigos para substituir* (ex.: `T1`, `H1`, `G54`, `M8`, `G68`);
  - *Base de blocos para inserir* (trechos de 1+ linhas com posição; o operador salva um bloco montado e reusa).
  - Cada função que precise de itens próprios ganha sua própria base (separadas, reutilizáveis, editáveis).

### 5.6 Conferência e publicação (o coração — gate de segurança obrigatório)
- **Conferir** abre um resumo com **números reais**: total de alterações, "em X de Y programas", trocas, bloco em M programas, K renomeados, conflitos, edições sem efeito; um cartão por edição com exemplo real (linha original riscada → linha nova). **Nada gravado ainda.**
- **Publicar** grava de forma **atômica** na pasta original com **conferência dupla SHA-256** (arquivo nunca fica parcial); sem backup. Conflito de nome de renomeação **bloqueia** a publicação.
- A nova proposta de painel **deve manter** esse gate (preview obrigatório antes de gravar).

### 5.7 Funções futuras (só no menu, "em breve" — não desenhar)
Calculadora de parâmetros, trigonometria visual, tabelas ISO, auxiliares de programação, consulta técnica. **Regra única de UI:** cada função futura **já aparece no menu** como item **visível porém desabilitado/opaco**; ao clicar, só a mensagem **"disponível em breve"**. Organizadas por categorias temáticas (ex.: *Ferramentas*, *Referência*). **Sem tela, sem lógica, sem parâmetros.**

### 5.8 Limites de escopo (o que o FlowNC NÃO é)
Não é CAM/CAD; não transmite programas para a máquina (sem DNC); não interpreta a semântica completa do G-code (trabalha com texto estruturado + borda CNC); não é multiusuário/nuvem (local, offline, um operador por vez).

---

## 6. Arquitetura atual a diagnosticar (Etapa 2) + tensões

> **Atenção:** isto é o **retrato do estado atual** do app/painel, para a Etapa 2 **diagnosticar e desafiar** — **não é base a copiar** (ver conflito C1). Onde o painel atual "mistura coisas demais", é candidato a redesenho.

### 6.1 Estrutura atual (o que existe hoje)
- **Rail (barra lateral) + topo + área da tela ativa.** Hoje 4 lugares fixos: **Lote** (principal), **Editor**, **Códigos** (biblioteca), **Histórico**.
- **Tela Lote (principal), 2 colunas:** *Programas* (esquerda ~40%: lista com checkbox, nome mono, data, tamanho, abrir, remover; marcar = clique na linha; "N de M marcados"; adicionar por botão ou arrastar) e *Editar Lote* (direita ~60%: compositor + lista de edições).
- **Compositor (3 abas, 1 botão "+ Adicionar ao lote"):** *Trocar código* (dropdowns origem→destino, opção "remover sem código"), *Inserir bloco* (textarea + posição por âncora/linha + prévia real), *Renomear* (prefixo + nº auto-incremento, 1 por vez).
- **Editar Lote:** cada edição vira **cartão numerado**; acordeão "N programas ▾" por cartão; conflitos ficam âmbar; rodapé com CTA "Conferir lote →".
- **Editor (tela):** faixa de arquivos + editor mono; toolbar localizar/substituir/inserir; salva direto (toast "Desfazer").
- **Códigos (tela):** biblioteca código + descrição; alimenta todos os dropdowns.
- **Histórico (tela):** uma linha por publicação (registro, sem restaurar).

### 6.2 Onde o painel atual concentra coisas demais (sintomas a investigar)
- A tela Lote acumula **selecionar + configurar + revisar (lista de edições) + disparar conferência** na mesma área — candidato a sobrecarga (Lei de Hick).
- O **acordeão de programas por cartão** mistura escopo de seleção dentro da configuração.
- O botão **"Aplicar aos marcados"** já é apontado como redundante no fluxo normal.
- **Editor** e **Histórico** como telas separadas vs. desejo de mantê-los **inline/split** na tela do Lote para preservar contexto (assunção do plano).

### 6.3 Conflitos e tensões a registrar (decisão pendente)
**C1 — "Mockup aprovado" vs "desenho do zero".** Alguns docs de apoio ainda citam um mockup anterior (`painel_final_aprovado.html`) como contrato. A **fonte da verdade** diz: **não há painel/tela/protótipo anterior a usar como base; o desenho é do zero**, a partir do design system. → **Resolução nesta fase:** o painel antigo é só *retrato do estado atual a diagnosticar* (§6.1), **nunca base**. O único contrato visual é o **design system** (§7).

**C2 — "4 lugares fixos" vs gaveta por grupos + 5ª tela.** O Princípio 4 ("lugares, não modos", 4 telas) conflita com a direção mais recente: o rail vira **gaveta retrátil reestruturada em grupos** (ex.: Dashboard + EDIÇÃO / FERRAMENTAS / REFERÊNCIA) e surge a tela **Verificador em Lote** (5º lugar). → **Tensão a resolver na descoberta:** a navegação tem **flexibilidade estrutural** (critério 7), mas a mudança precisa ser justificada por tarefa, não por estética.

**C3 — Ordem `configurar → selecionar → executar` (hipótese central).** O app **hoje faz o inverso**: o operador **marca programas primeiro** e a edição montada **captura** os marcados como escopo. A hipótese de **configurar antes de selecionar** tem argumento de prevenção de erro (reduz aplicar a regra errada a um arquivo já escolhido), mas **deve ser validada contra a tarefa real** — pode ser que selecionar primeiro, ou um híbrido, encaixe melhor no fluxo mental do operador. → Ver §8.1.

### 6.4 Assunções estruturais do plano (entram como insumo, não como dogma)
- **Edição em Lote = tela principal padrão** (onde o usuário cai); utilitários/referências orbitam no menu lateral.
- **Autonomia de fluxo:** a ordem do core (motor de verificação, gravação) pode mudar se trouxer ganho de segurança.
- **Rigor de segurança:** gravação real tem gate obrigatório de conferência/preview.
- **Bibliotecas estanques:** a tela de Lote consome dados; gerenciar catálogo/referências ocorre em telas dedicadas.
- **Detalhes inline:** Editor individual e Histórico podem entrar **inline/split** na tela do Lote para manter contexto.
- **Varredura dedicada:** a Verificação/Auditoria de Lote fica em **tela independente** da Edição em Lote.

---

## 7. Contrato visual — design system (tokens reais embutidos)

O **único contrato visual** é o design system. Toda cor/tipografia/componente/estado sai daqui. **Não inventar medida "no olho"** — repetir token existente é regra; novo número é exceção. Estados críticos lidos por **forma + texto/ícone**, não só por cor.

### 7.1 Paleta e semântica
- **Par estrutural:** **azul = estrutura/marca/foco** ↔ **laranja = ação** (única cor de ação).
- **Ação = laranja da marca** com **texto/ícone escuro** `--on-accent` (≥4.9:1). Branco sobre laranja é **descartado**.
- Neutros = cinza-ardósia frio. **Foco = anel azul.** Semânticos distintos: verde (sucesso), dourado/âmbar (atenção), vermelho (erro), azul (info).

### 7.2 Tokens — tema claro (App)
```
Marca:    --brand-blue #2E6BE6 · --brand-blue-lt #5AA0FF · --brand-orange #E85D04 · --brand-orange-lt #FF7A1E · --brand-bg-dark #0A0E1A
Texto/cor:--on-accent #21130A (sobre laranja) · --on-sec #FFFFFF · --on-err #FFFFFF
Fundo:    --bg #F4F6FB · --surface #FFFFFF · --surface-2 #F7F9FD · --rail #EAEEF6
Bordas:   --border #D5DCE8 · --border-strong #AEB9CC
Texto:    --tx-1 #18212E · --tx-2 #4A5A70 · --tx-3 #647289
Ação:     --accent #E85D04 · --accent-hv #CF5204 · --accent-ac #A8430A · --accent-bg #FFF1E8 · --accent-bd #F4B48C
Secund.:  --sec #2B3A4A · --sec-hv #1F2C39 · --sec-tint #E7ECF3
Sucesso:  --ok #1A7A3C · --ok-bg #E7F5EC · --ok-bd #9AD3AD
Atenção:  --warn #97670A · --warn-bg #FBF1DC · --warn-bd #E4C273
Erro:     --err #C0271E · --err-bg #FCEBE9 · --err-bd #F0A49C
Info:     --info #1D5BD6 · --info-bg #E9F0FE · --info-bd #A9C6F7
Código:   --code-bg #EEF1F7
Camadas:  --scrim rgba(15,21,33,.50) · --ring 0 0 0 3px rgba(46,107,230,.45)
Sombra:   --shadow 0 4px 14px rgba(20,28,38,.10) · --shadow-2 0 16px 40px rgba(20,28,40,.16)
```
*(Tema escuro existe com os mesmos nomes; ação no escuro = `--accent #F26511`. Usar o claro como referência principal.)*

### 7.3 Fundações
- **Espaçamento (escala oficial):** `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64` px.
- **Raio:** `2 (xs) · 4 (sm) · 8 (md) · 14 (lg) · pill (999)`.
- **Elevação:** `0` plano · `1` cartão (`--shadow`) · `2` modal/menu (`--shadow-2`).
- **Movimento:** `--t-fast .12s · --t .18s · --t-slow .3s`.
- **Alturas:** CTA `56px` · botão padrão `44px` · fantasma compacto `34px` · campo `40px`.
- **Proporção:** campo padrão = **190px** de largura; moldura/painel tende a largura cheia.
- **Tipografia:** **IBM Plex Sans** (interface) + **IBM Plex Mono** (códigos/nomes/números), embutidas, offline. Máximo **3–4 tamanhos**.

### 7.4 Componentes já prontos no design system (reusar — não reinventar)
Já existem no contrato, com estados; o redesign deve **montar a partir deles**:
- **Botões:** CTA, secundário, fantasma, destrutivo, desabilitado, foco, perigo leve, ícone, toggle, split, FAB, CTA 2 linhas.
- **Campos:** formulário, busca (`SR`/limpar `CL`), número (spin), **combo pesquisável** (com selecionado e vazio), **barra localizar/substituir** do editor (`findbar`).
- **Seleção:** radio, checkbox, **chip removível**.
- **Navegação:** rail simples, **gaveta retrátil** (`drw` com grupos/labels/rodapé), top bar, abas sublinhadas, menu de contexto.
- **Listas/cartões:** **Tabela Explorer** (colunas nome/modificado/tamanho/ação; estados padrão/hover/selecionado/foco), **Cartão genérico** (normal/editando/atenção-órfão/perigo), **Cartão de resumo** (índice + conteúdo read-only + escopo + barra de ações).
- **Feedback/estados de tela:** toast (sucesso/atenção/erro/info), **banner inline** com CTA, **modal/dialog** (cabeçalho/corpo/rodapé/scrim), **estado vazio** (ícone+título+apoio+CTA), **drop zone** (repouso/arrasto/soltando), tooltip (curto e multilinha).
- **Editor:** faixa lateral de arquivos (hover/ativo/foco/dirty), editor mono com gutter, **realce de ocorrência** (comum + atual), separador 1px.
- **Ícones:** sistema mínimo nomeado e **monocromático** (flowmark, lote/grid, editor, códigos/tag, histórico/clock, pasta, caret, aviso, duplicar, excluir, fechar). Foco visível = anel azul consistente.

### 7.5 Componentes ainda ausentes (entram só se a proposta nova os consolidar)
Scrollbar custom do catálogo; menu de contexto ancorado em linha; **grupo de ações sticky de rodapé** (se o novo Lote travar esse padrão); **cabeçalho de painel com busca + contador + ações** (se virar molde repetido entre Lote/Códigos/Verificar). Decidir na descoberta se viram contrato.

### 7.6 Proibições visuais
Sem roxo; sem glow aleatório; sem sombra pesada; sem glifos decorativos; sem raios inconsistentes; sem brilho 3D de marketing dentro do app. **Logomarca = ativo oficial fiel** — nunca recriar/redesenhar por IA; sempre derivar do ativo existente.

---

## 8. Hipótese central e lacunas explícitas

### 8.1 A hipótese da ordem (o ponto a decidir)
A ordem **`configurar → selecionar → executar`** é uma **hipótese forte**, alinhada à ISA-101 e com fundamento de prevenção de erro (configurar a regra antes de escolher os arquivos reduz aplicar a regra errada a um arquivo já escolhido). **Mas o app hoje faz o inverso** (selecionar → configurar). Na Etapa 4, **pelo menos uma alternativa deve testar a inversão** e outra deve preservar/ajustar a ordem atual; uma terceira pode ser híbrida. **Decisão só ao fim, contra a régua (§3) e a tarefa real — não antes.** Se a hipótese se sustentar na descoberta, aí vira âncora semântica; até lá é a melhor aposta, não dado.

### 8.2 Lacunas explícitas (NÃO preencher no chute)
- **Frequência real** de cada tarefa (quais ações são 50×/dia vs 1×/semana) — sem dado do operador.
- **Criticidade real** e **janela de decisão** (quanto tempo o operador tem antes da consequência).
- **Estado mental no momento** (focado e com tempo, ou sob pressão no meio de outra tarefa).
- **Pontos de erro históricos** quantificados do processo manual atual.
- **Validação com operadores reais** (teste de usabilidade silencioso) — previsto só na fase de protótipo.

Onde faltar dado, **registrar como lacuna na matriz/blueprint** e seguir com a hipótese marcada como tal. O guia é explícito: não assumir número como dado.

---

## 9. Padrões de interação candidatos (avaliar, não escolher de cara)

Três padrões relevantes para "processos repetitivos + seleção de arquivos + configuração de regras + execução". Cada um é **candidato a avaliar** na Etapa 4.

| Padrão | Bom para | Ruim para | Leitura no FlowNC |
|---|---|---|---|
| **Wizard** (passo a passo) | tarefa pouco frequente, precisa orientação explícita | alta frequência (vira fricção repetitiva) | provável só para fluxos raros |
| **Painel persistente com zonas fixas** (tela única: configurar/selecionar/executar sempre visíveis) | operador experiente que repete a tarefa dezenas de vezes/dia; mantém contexto e reduz cliques; alinhado a "overview antes do detalhe" da ISA-101 | iniciante sem orientação se mal hierarquizado | **forte candidato** — combina com a tarefa de alto volume |
| **Dashboard de monitoramento + ação** | acompanhar status de múltiplos jobs/máquinas | misturar com a área de edição/configuração (causa comum de painel confuso) | manter **separado** da edição (ex.: Verificação em tela própria) |

> Não misturar **dashboard/monitoramento** com a área de **edição/configuração** na mesma tela — separação reduz confusão.

---

## 10. Entregáveis, formato e gates

### 10.1 Sequência de saída desta fase
1. **Síntese do problema** (a partir do §4) + **matriz** `tarefa × frequência × criticidade × erro` (§4.5), marcando fato/hipótese/lacuna.
2. **Diagnóstico da arquitetura atual** (a partir do §6) com as tensões C1–C3 resolvidas/registradas.
3. **2–3 alternativas** de arquitetura (fluxo + zonas), cada uma cobrindo: estado inicial · sequência principal · seleção de escopo · onde configura · onde revisa · onde executa · recuperação de erro · navegação para Editor/Códigos/Histórico/Verificador.
4. **Comparação contra a régua (§3)** → **1 direção principal + 1 reserva**, com justificativa **operacional**.
5. **Blueprint textual completo** da direção escolhida: objetivo do painel · zonas fixas · fluxo principal · ações primárias/secundárias · estados (vazio/erro/confirmação) · comportamento de seleção · comportamento de revisão/execução · relação com as demais telas.
6. **Wireframes de baixa fidelidade** (estáticos, sem CSS/HTML polido): zonas + fluxo de telas.
7. **🚦 GATE 1** — aprovar com o Mestre.
8. **Plano de mockup de alta fidelidade** (após GATE 1): o que desenhar primeiro no HTML/CSS, quais telas precisam de interação real, quais decisões dependem dos tokens (§7).

### 10.2 Depois desta fase (contexto — não executar agora)
- **FASE 1.5:** construir o mockup HTML/CSS de alta fidelidade (`mockups/painel_novo_mockup.html`) com os tokens do §7 → **🚦 GATE 2**.
- **FASE 2:** só após GATE 2, implementar no app por changes OpenSpec (uma por vez), com `pytest`+`ruff`+`mypy` verdes no venv `flownc/.venv` (PySide6 6.11.1), zero regressões.
- **⚠ As changes C1–C8 do `PLAN.md` assumem o painel ATUAL** (citam estrutura/IDs de hoje) e devem ser **re-derivadas do mockup novo aprovado** (GATE 2) antes de executar — não são contrato pós-redesenho.

### 10.3 Formato e convenção de trabalho
- Linguagem **PT-BR, simples e direta** (o Mestre não é técnico); explicar termo técnico com analogia curta.
- **Pausar e reportar ao fim de cada etapa**, esperando "pode seguir".
- Antes de qualquer passo que escreva arquivo (nas fases seguintes), repo limpo; em falha, reverter (`git restore .`) e reportar.

---

## 11. Ponteiros mínimos (só fallback — não abrir por padrão)

Este documento basta para a FASE 1. Abra um original **somente** se faltar um detalhe pontual que não esteja aqui:
- Método HMI detalhado / literatura ISA-101 → `docs/_canonico/guia-design-painel-industrial.md`
- Texto-fonte do plano de descoberta → `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md`
- Contexto-produto completo (fonte da verdade) → `docs/_canonico/CONTEXTO-FLOWNC.md`
- Plano de execução vivo + gates + changes FASE 2 → `PLAN.md` (raiz)
- Contrato visual interativo (verdade) → `docs/_canonico/design-system.html`; referências escritas → `docs/_canonico/DESIGN-SYSTEM.md` + `docs/_canonico/MAPA-ELEMENTOS.md`
- Detalhe das telas/fluxos atuais (parcialmente desatualizado) → `docs/CONTEXTO-IA.md`
- Estado entre sessões → `HANDOFF.md`

> **Regra de precedência:** se algo aqui conflitar com `CONTEXTO-FLOWNC.md`, **aquele documento prevalece** (é a fonte da verdade) — e a divergência deve ser corrigida. O **design system** é o único contrato visual.
