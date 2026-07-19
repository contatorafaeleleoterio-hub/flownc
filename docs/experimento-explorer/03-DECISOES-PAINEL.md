# DECISÕES DO PAINEL — Explorador + Área de Trabalho
### Documento de regras do novo painel: o que foi decidido, por que foi decidido e como deve ser implementado

**Data das decisões:** 11/07/2026 · **Decisor:** Mestre (Rafael), item a item, com recomendação técnica em cada um.
**Papel deste documento:** é a **fonte de verdade das regras do painel Explorador/Área de Trabalho**. O mockup (`01-MOCKUP-EXPLORER.html`) e qualquer port futuro ao app devem obedecer a estas regras. Quando o experimento for aprovado, o conteúdo daqui alimenta o contrato canônico e o Design System.
**Documentos irmãos:** `00-ESPECIFICACAO.md` (a especificação de origem + adendo do Mestre) · `02-CRITICA-WORKFLOW-DESIGN.md` (as 20 críticas que geraram estas decisões) · `NOTAS-DS.md` (componentes novos a catalogar no DS).

---

## 0. A visão que rege tudo (contexto do Mestre — fonte primária)

O dia real do operador é: **Explorador do Windows na pasta de programas → Bloco de Notas para editar um por um → área de trabalho do PC para achar tabelas → planilha/calculadora**. O FlowNC absorve esse ciclo inteiro para que o operador **não precise de nenhuma outra ferramenta** — e goste de estar aqui ("viciar" no bom sentido: hábito por prazer de uso, não por prisão).

A arquitetura que realiza isso:

1. **Explorador FlowNC** — porta de entrada; navegação de pastas feita para CNC.
2. **Trilho lateral direito multi-funções** — Editor rápido (substitui o Bloco de Notas), Calculadora, Tabelas & Parâmetros; gavetas retráteis, uma aberta por vez.
3. **Preparar lote** — seleção com checkboxes + ponto zero + "Enviar para Área de Trabalho".
4. **Área de Trabalho** — lista em tela cheia agrupada por ponto zero (sem compositor no topo), arrastar suave entre grupos.
5. **Painel de configuração** — gaveta direita com dois formatos: **Setup** (humanizado: intenção → código, estilo NC-Assistant) e **Por código** (as 4 funções: substituir, inserir, renomear, remover).

---

## 1. Semântica do ponto zero — "destino declarado" (decisão A1, resolve A4)

### O problema
O mockup da primeira rodada misturava dois significados para "estar no grupo G55": às vezes só etiqueta visual (enviar/arrastar não gerava edição nenhuma — Executar não mudava o arquivo), às vezes edição real (trocar no Setup criava chip `G54→G55`). O mesmo gesto tinha efeitos diferentes conforme o lugar, e a lista podia mostrar "G55" para um arquivo que ainda era G54 — uma mentira visual que fere os princípios "uma verdade por número" e "nome do botão = efeito do botão" (§10 do contexto), com risco real de programa ir errado para a máquina.

### A decisão
**Grupo = destino declarado.** Estar no grupo G55 significa "este programa VAI rodar em G55". A **Conferência** é quem materializa: varre o arquivo, encontra o ponto zero atual e gera a troca automaticamente, mostrando no relatório antes de gravar. Consequências:
- Arrastar entre grupos, enviar pelo Explorador e escolher no bloco Ponto Zero do Setup viram **três gestos do mesmo mecanismo** (mover de grupo) — sem contradição possível entre eles.
- O chip explícito `G54→G55` **deixa de existir** para ponto zero (o grupo é a representação única).

### Por quê
- É como o operador pensa ("essa peça é do G55"), não como o arquivo está escrito.
- O manual Fanuc do projeto (checklist de segurança) manda literalmente *"confirmar que o WCS corresponde ao zero real da peça antes de executar"* — o relatório da Conferência formaliza e automatiza exatamente essa confirmação.
- Elimina a possibilidade de intenções contraditórias (grupo dizendo G55 e chip dizendo G54).

### As 5 regras Fanuc (fundamentadas no `Manual_Programacao_Fanuc_CNC.md`)
G54–G59 é **código modal (grupo 14)** — pode aparecer várias vezes num programa, e um programa multi-fixação pode conter **dois pontos zero diferentes**. Por isso a troca nunca é cega:

| # | Situação encontrada na varredura | Comportamento |
|---|---|---|
| 1 | Escopo da varredura | Detectar G54–G59 **e G54.1 Px** (pontos adicionais do 0i em diante) |
| 2 | **Um único WCS** (mesmo repetido N vezes) | Troca automática de **todas** as ocorrências; relatório: *"O2500: encontrado G54 (2×) → será G55"* |
| 3 | **Dois ou mais WCS distintos** no mesmo arquivo | **Aviso de conflito** na linha (padrão do RPM múltiplo) — o operador decide; nunca trocar cegamente |
| 4 | **Nenhum WCS** no arquivo | Aviso "programa sem ponto zero declarado" + opção de inserir no bloco de inicialização segura |
| 5 | **G92 ou G10 L2** presentes | Aviso de atenção: "este programa altera offsets por conta própria — confira antes" (G92 muda o WCS permanentemente; G10 L2 grava valores de WCS via programa) |

---

## 2. Fluxo Explorador → Área de Trabalho (decisões A2, A3, A10)

### 2.1 Chegada dos programas enviados (A2)
**Problema:** enviados chegavam desmarcados — o operador precisava re-selecionar os mesmos programas para configurá-los. Pagar duas vezes pela mesma intenção.
**Decisão:** programas enviados chegam **marcados**, com **pulso laranja** de chegada, e a **gaveta de Configuração já abre no formato Setup**.
**Por quê:** o envio é uma declaração explícita de "quero trabalhar nestes agora"; abrir a configuração é a continuação natural do gesto. É seguro por construção: pela regra §10.6 ("seleção não comanda alteração"), estar marcado nunca cria edição sozinho. Quem só queria agrupar fecha com Esc — custo de um toque.

### 2.2 Seleção multi-pasta no Preparar lote (A3)
**Problema:** a seleção era global mas invisível — marcava 3 na pasta FUROS, navegava para CAVIDADES e o contador dizia "3 selecionados" sem mostrar quem. Risco de enviar 8 achando que eram 5.
**Decisão:** **carrinho com popover** — seleção multi-pasta continua valendo; o contador vira botão "N selecionados ▾" que abre a lista dos selecionados (nome + pasta de origem + ✕ para remover).
**Por quê:** preparar uma peça com programas em mais de uma pasta é caso real (desbaste numa pasta, acabamento noutra) — proibir multi-pasta jogaria fora um caso legítimo. O carrinho dá auditoria completa antes do envio, como o carrinho de uma loja: você navega e ele te acompanha, visível.

### 2.3 Orientação na troca de tela (A10)
**Problema:** enviar trocava de tela num piscar, e as duas telas são listas de programas — risco de "onde estou?".
**Decisão:** **considerada resolvida pela A2** (chegada marcada + pulso + gaveta aberta são três sinais fortes de contexto). Revalidar na homologação; se ainda houver desorientação, as opções registradas são faixa de contexto no topo da Área ou transição animada.
**Por quê:** não gastar em solução para problema que talvez já não exista; testar com o mockup na mão.

---

## 3. Painel de Configuração (decisões A8, A9, B6)

### 3.1 Os dois formatos e seus nomes (B6)
**Decisão:** o toggle do painel chama-se **"Setup" | "Por código"**.
**Por quê:** "Setup" é vocabulário vivo do chão de fábrica ("fazer o setup da máquina") e descreve o formato humanizado — preparar o programa para a fixação por intenções (Ponto Zero, Ferramenta T/H, RPM, Refrigeração, Rotação de peça). "Por código" descreve a natureza do outro formato: trabalhar nos códigos crus (substituir/inserir/renomear/remover — o compositor clássico transplantado). O rótulo anterior "4 funções" era jargão interno de desenvolvedor; "Avançado" sugeriria hierarquia falsa; "Manual" é ambíguo.

### 3.2 Prévia viva da conversão (A8)
**Problema:** o Setup promete "você escolhe a intenção, o sistema converte em código", mas a conversão era invisível até depois do clique.
**Decisão:** **linha viva de resumo amigável** acima do CTA, atualizada enquanto o operador preenche: *"Vai criar 3 edições em 2 programas: T→T05 · H→H05 · S→S3000 · M08 no início"*. O CTA mostra o número.
**Por quê:** Pilar 1 (Clareza) — comunicar o que será afetado **antes** de executar. Transforma o painel num contrato legível da intenção. O resumo é amigável (não G-code cru) porque quem quer código usa o formato "Por código".

### 3.3 Alcance do "Replicar no grupo" (A9)
**Problema:** o link replicava um campo para o grupo inteiro (5 ou 30 programas) sem dizer o tamanho do alcance antes.
**Decisão:** **o número no próprio rótulo** — "Replicar no grupo **(14)**". Proteção final continua sendo o desfazer de 5s. **Sem modal de confirmação.**
**Por quê:** prevenção visível vale mais que remédio, e modal em ação usada o dia inteiro vira fricção repetitiva. Número + undo cobre o doc original ("estudar para evitar alterações acidentais") sem burocratizar.

---

## 4. Editores e regimes de gravação (decisão A5)

**Problema:** o Editor rápido (gaveta do Explorador) grava direto no arquivo — como o Bloco de Notas que substitui. A Área de Trabalho tem o ritual Conferir → Publicar. Dois regimes corretos, mas nada avisava que são mundos diferentes; e tecnicamente havia dois controles de rascunho separados para o mesmo arquivo.

**Decisão (comunicação):** o subtítulo do Editor rápido diz permanentemente **"Salvar grava direto no arquivo"**, e o toast de salvamento oferece **"Desfazer"** por alguns segundos.
**Por quê:** aplica ao novo contexto o §10.5 que o produto já prometeu ("Desfazer imediato após salvar" no editor) — consistência sem fricção. A frase permanente elimina a suposição errada de que "tudo passa pela conferência".

**Regra de engenharia (sem alternativa, obrigatória no port):** rascunho/estado dirty é **um modelo único por arquivo**, compartilhado entre Editor rápido e Editor 2D do Lote. Nunca dois caches para o mesmo programa.

---

## 5. Ferramentas de apoio — presentes onde a necessidade nasce (decisões A7, B2)

### 5.1 Utilitários nas duas telas + calculadora no campo RPM (A7)
**Problema:** Calculadora e Tabelas só existiam no trilho do Explorador — mas o momento de maior necessidade da calculadora é preenchendo o RPM no Setup, na outra tela.
**Decisão:** o trilho é **idêntico nas duas telas** (Editor rápido, Calculadora, Tabelas — e Configurar/Importar onde couber). O campo RPM do Setup ganha um **botão de calculadora embutido**, e o resultado volta ao campo com um clique ("Usar no campo").
**Por quê:** Pilar 2 — "funções complementares perto do momento de uso". As ferramentas seguem o operador, não moram numa tela. O "Usar no campo" fecha o ciclo calcular→preencher num gesto.

### 5.2 Rótulos no trilho (B2)
**Problema:** o trilho icon-only (decisão antiga, de quando eram 2 abas) esconde as ferramentas novas — ferramenta não descoberta é ferramenta que não existe.
**Decisão:** **rótulo curto permanente sob cada ícone** ("Editor / Calc. / Tabelas / Configurar").
**Por quê:** o contexto da decisão antiga mudou (2 abas óbvias → 5 funções, sendo 3 novidades) e o público é não-técnico: descoberta ganha de minimalismo. Reversão consciente e registrada do "Item 4" da auditoria de 06/07.

---

## 6. Explorador CNC (decisões B1, B8, B10)

### 6.1 Coluna "Códigos" — a alma CNC na navegação (B1)
**Problema:** a lista mostrava Nome/Tipo/Modificado/Tamanho — idêntica ao Windows Explorer, com a coluna Tipo repetindo "Programa CNC" (ruído). O diferencial CNC estava escondido no editor.
**Decisão:** a coluna Tipo é **substituída pela coluna "Códigos"**: badges compactos detectados no arquivo — **ponto zero (G54) + ferramentas (T01 T05) + rotação (S2500)**, com overflow `+N`. Programa com **dois WCS distintos** já aparece com ⚠ na própria navegação.
**Por quê:** é o que o Windows não conta e que hoje obriga a abrir arquivo por arquivo no Bloco de Notas. Triagem visual instantânea ("bato o olho e sei quais são do G54") = o maior gatilho de hábito do produto. O motor é a mesma varredura leve do Conferir (somente leitura). Com a decisão A1, o badge de WCS ganha função dupla: é ele que a Conferência compara com o grupo de destino.

### 6.2 Favoritos e Recentes (B8)
**Problema:** os Favoritos do mockup eram fixos — **não existia o gesto de favoritar**; e os Recentes eram só de programas, ignorando o hábito territorial do operador (voltar à mesma pasta toda manhã).
**Decisão:** **⭐ de favoritar/desfavoritar pasta** (gesto obrigatório, na barra de caminho e/ou clique-direito) + **dois blocos de recentes**: "Pastas recentes" e "Programas recentes" (3 itens cada). Favoritos acima de tudo.
**Por quê:** intenção declarada (favorito) vale mais que histórico automático (recente) — por isso vem primeiro. Os dois recentes cobrem os dois hábitos reais: o territorial ("minha pasta") e o de retomada ("onde eu estava mexendo").

### 6.3 Onde o Explorador navega (B10)
**Decisão:** **raízes de trabalho definidas** — no primeiro uso o operador aponta a(s) pasta(s) raiz de programas (quantas quiser, inclusive rede); o Explorador vive dentro delas. "Trocar pasta…" sempre disponível.
**Por quê:** foco (não é um clone do Windows perdido em `Program Files`), segurança (o FlowNC nunca opera fora do território dele), performance (o monitor de mudanças vigia poucas árvores) e coerência com o perfil por máquina que o produto já tem. O modo guiado do app deve recomeçar pelo Explorador (escolher raiz → navegar → preparar lote → enviar) — registro para o plano de port.

---

## 7. Área de Trabalho (decisões B4, B5, A6)

### 7.1 Cabeçalho de grupo (B4)
**Problema:** o cabeçalho sticky (o melhor imóvel da tela) mostrava só "G54 · 2 programas".
**Decisão:** ganha **contadores agregados** ("2 programas · **5 edições · 1 aviso**") e o **gesto de marcar o grupo inteiro** com um clique. Import rápido por grupo (📁+) fica registrado como opção pós-homologação.
**Por quê:** o operador bate o olho e sabe qual grupo tem pendência sem varrer linhas (síntese do §11). Marcar grupo + gaveta aberta (A2) = "configurar todo o G54" em 2 cliques.

### 7.2 Executar por grupo (B5)
**Decisão:** o modal de confirmação do Executar ganha **checkboxes por grupo de ponto zero** (padrão: todos marcados), com os contadores da B4.
**Por quê:** caso real — preparou G54 e G55, mas a máquina vai rodar só a primeira fixação agora. Já estava aprovado na spec §7; escolha no modal (e não botões de executar por grupo na tela) preserva "um caminho" para a execução.

### 7.3 Fechamento do ciclo (A6)
**Problema:** após Executar, a área ficava cheia de ✓ sem próximo passo — o ciclo não tinha fim declarado.
**Decisão:** o **relatório de execução bem-sucedida ganha duas saídas**: "Limpar concluídos da área" e "Voltar ao Explorador". **Nada automático.**
**Por quê:** o fim do ciclo é onde nasce a satisfação que forma hábito; limpeza automática apagaria o registro visual do que acabou de acontecer (fere a rastreabilidade do Pilar 4). O destino físico dos programas (pasta da máquina/pendrive/DNC) pertence ao futuro Sequenciador — registrado, não puxado para agora.

---

## 8. Padrões visuais e responsividade (decisões B3, B7)

### 8.1 Larguras de gaveta tokenizadas (B3)
**Problema:** 4 gavetas com 4 larguras (35vw, 36vw, 44vw, 50vw) — o painel direito mudava de tamanho conforme a função (inconsistência silenciosa, Pilar 3).
**Decisão:** **2 tokens**: `--drawer-md` (~36vw — formulários/ferramentas: Configuração, Calculadora, Tabelas) e `--drawer-lg` (~44–50vw — editores de código: Editor rápido, Editar rápido, Importar). O Editor 2D do Lote fica documentado como exceção (tem coreografia própria com a lista). Os tokens entram no DS quando o experimento for aprovado.
**Por quê:** semântica clara (formulário × código) com o mínimo de variação; largura única faria o editor apertado ou o formulário largo demais.

### 8.2 Telas de 17" — 1366×768 (B7)
**Problema:** com gaveta aberta, sobram ~570px para a lista; as colunas fixas comem 368px — nome e chips espremidos.
**Decisão:** **compactação automática** — qualquer gaveta aberta em tela ≤1366px oculta as colunas Modificado/Tamanho (voltam ao fechar), mesmo padrão que o Editor 2D já pratica. **Compromisso:** smoke test dedicado em 1366×768 antes da homologação final (tradição do DS §4.5).
**Por quê:** o público declarado usa monitor comum de 17"; a solução já existe na casa, é só estender.

---

## 9. Registrados para o app real (fora do mockup)

| Item | O que é | Por que não agora |
|---|---|---|
| Rascunho único (A5-engenharia) | Um modelo de dirty por arquivo, compartilhado entre editores | Regra de port, não de mockup |
| Tokens `--drawer-md/lg` (B3) | Entram no DS `03`/`04` | DS só muda após aprovação do experimento (regra do projeto) |
| Placar de fatos (B9) | Rodapé "Hoje: 14 programas preparados · 32 edições aplicadas" — **só números contáveis, nenhuma estimativa** (respeita §10.1 "uma verdade por número"; a versão "≈X min poupados" foi rejeitada por ser estimativa) | Feature de retenção, não de fluxo |
| Raízes + modo guiado (B10) | Onboarding: escolher raízes → tutorial recomeça pelo Explorador | Só existe no app real |
| Import por grupo 📁+ (B4) | Botão de import no cabeçalho do grupo | Caminho secundário; avaliar pós-homologação |
| Sequenciador / destino físico (A6) | Enviar programas à pasta da máquina/pendrive/DNC | Ideia futura já registrada no projeto |

---

## 10. Roteiro de implementação no mockup (rodada 2)

A ordem, com dependências primeiro (regra global de acompanhamento):

1. **A1/A4** — semântica "destino declarado": badge de WCS detectado, Conferir/relatório "encontrado G54 → será G55", conflitos (multi-WCS/sem-WCS/G92), Setup sem chip de ponto zero — **avançado**
2. **B1** — coluna "Códigos" no Explorador (badges G54 · T · S, ⚠ multi-WCS) — **avançado**
3. **A2/A10** — envio chega marcado + pulso + gaveta Setup aberta — **pequeno**
4. **A3** — carrinho "N selecionados ▾" com popover multi-pasta — **intermediário**
5. **A8/A9** — linha viva de resumo no Setup + "Replicar no grupo (N)" — **pequeno**
6. **B4/B5** — cabeçalho de grupo com contadores + marcar grupo; modal Executar por grupo — **intermediário**
7. **A5/A7** — frase+desfazer no Editor rápido; utilitários nas 2 telas + calculadora no campo RPM — **intermediário**
8. **B2/B6/B8** — rótulos no trilho; "Setup | Por código"; ⭐ favoritar + 2 blocos de recentes — **pequeno**
9. **A6 + B7** — relatório com saídas; compactação ≤1366px + smoke test 1366×768 — **intermediário**

---

## 11. Rodada 3 (refino de clareza) — 17/07/2026

**Contexto:** o Mestre reportou interação confusa/excesso de informação após a Rodada 2; auditoria ao vivo achou 3 famílias de problema (bugs que mentiam sobre o estado, contradições com as decisões de 11/07, lacunas de regra de usinagem). Plano em `PLANO-EXECUCAO-MOCKUP-RODADA-3.md`.

### 11.1 Conferir ≠ Executar (aprofunda A1/A6)
**Problema:** `openCheckReport()` reusava o mesmo modal do relatório de execução — título fixo "Relatório de execução" e botão "Limpar concluídos da área" apareciam mesmo quando nada tinha sido gravado ainda; `reportClearCompleted()` podia apagar a área inteira sem nada ter sido executado.
**Decisão:** `#modal-report` ganha dois modos (`reportMode = 'check' | 'exec'`) com título, subtítulo e rodapé próprios. Modo conferência: "Relatório de conferência" / "Nada foi gravado ainda" / `[Voltar e ajustar]` + `[Executar agora]` — nunca oferece "Limpar concluídos". Modo execução: mantém as 2 saídas da decisão A6. Texto do item muda de tempo verbal (futuro na conferência "→ será G55", passado na execução "→ virou G55 ✓").
**Por quê:** o relatório é a última barreira antes de gravar no arquivo real — confundir "vou fazer" com "já fiz" é o tipo de mentira visual que a decisão A1 já havia banido para o ponto zero; aqui a mesma disciplina se aplica ao relatório inteiro.

### 11.2 A1 aplicada de ponta a ponta — sem chip explícito de ponto zero em lugar nenhum
**Problema:** apesar da decisão A1 (§1), o `DEMO_STATE` e o modelo salvo "Offset G54→G55" ainda continham chips explícitos `sub G54→G55` — o próprio dado de demonstração contradizia a regra.
**Decisão:** chips de ponto zero removidos do `DEMO_STATE`; a conversão "vai virar G55" nasce só do mismatch grupo (`wo`) × G-code real, detectado pela varredura (`fxCheckWCS`). Campo "De"/"Para" da aba Substituir (formato Por código) **bloqueia** entrada de G54–G59/G54.1 com dica inline explicando que o ponto zero é decidido pelo grupo. Linha da lista ganha badge informativo cinza (`G54 ⭢ G55`, tooltip "a Conferência fará a troca") — informação, nunca edição.
**Por quê:** uma regra só vale se não tiver exceção nos próprios dados de exemplo; o bloqueio fecha a última porta pela qual um chip de WCS explícito ainda podia nascer.

### 11.3 Uma verdade por número
**Problema:** rodapé (contagem geral), cabeçalhos de grupo e a prévia viva do Setup calculavam edições planejadas cada um com sua própria fórmula — o cabeçalho de grupo esquecia de somar conversões de WCS pendentes, então o rodapé podia dizer um total maior do que a soma dos grupos. Bug de digitação à parte: `edição${n===1?'':'ões'}` concatena "edição"+"ões" = "ediçãoões" (existia em 2 lugares).
**Decisão:** função única `countPlanned(list)` (chips + conversões WCS pendentes) alimenta rodapé, cabeçalho de grupo, modal de execução e prévia viva. Plural sempre por troca de palavra inteira (`n===1?'edição':'edições'`), nunca concatenação de sufixo.
**Por quê:** um número que diverge de outro número que descreve a mesma coisa é a definição de mentira visual (princípio §10.1 do contexto do produto).

### 11.4 Higiene de estado do Setup
**Problema:** `cfgApplyClick()` não limpava os campos após aplicar — um segundo clique em "Aplicar" reaplicava os mesmos valores e duplicava chips.
**Decisão:** depois de aplicar, o formulário do Setup zera (T/H/S/refrigeração/rotação/ponto zero) mas a **seleção de programas permanece** (só zera no Executar, padrão já estabelecido no §10 do doc de contexto).
**Por quê:** a seleção representa "nestes programas estou trabalhando agora" — zerar seria forçar o operador a re-selecionar; o formulário vazio é que sinaliza corretamente "nada de novo pendente para aplicar".

### 11.5 Regra de conflito multi-ferramenta (espelha a regra 3 do WCS, §1)
**Decisão:** `fxCheckTools(f)` mede T/H distintos no G-code real, mesma lógica de `fxCheckWCS`. Setup: 1 ferramenta repetida → troca automática (chip mostra o alcance real, "T01 (2×) → T05"); 0 ou 2+ T distintos → chip nasce como aviso, **nunca troca cega** (mesmo padrão do aviso de RPM múltiplo, §5.1). Regra idêntica para H (compensação). Badge "Códigos" do Explorador: multi-T ganha ⚠ (igual ao multi-WCS do §6.1); "sem T declarado" ganha badge de aviso próprio.
**Por quê:** um programa com fixação múltipla pode legitimamente ter mais de uma ferramenta por T repetido em contextos diferentes — a mesma cautela que a decisão A1 aplicou ao ponto zero (nunca resolver ambiguidade sozinho) vale para ferramenta.

### 11.6 Camada de orientação (o "usuário perdido")
**Decisão:** linha discreta no topo da Área de Trabalho — `1 Agrupar · 2 Configurar · 3 Conferir · 4 Executar`, etapa acesa deduzida do estado (texto+CSS, não é navegação). Grupos vazios colapsam em 1 linha ("G56 — vazio · arraste para cá"). "Replicar no grupo" removido do bloco Ponto Zero (semanticamente vazio — replicar o próprio destino do grupo não faz nada) e nos demais blocos só aparece quando o campo correspondente está preenchido. Cabeçalho da gaveta de Configuração diz o motivo da seleção quando ela chegou agora via A2 ("— recém-enviados do Explorador").
**Por quê:** o operador não-técnico precisa de "onde estou / o que falta" sem que isso vire mais um controle para aprender — daí texto+CSS, nunca um novo mecanismo de navegação.

---

## 12. Rodada 4 (clareza de propósito + trilho direito) — 18–19/07/2026

**Contexto:** o Mestre reportou que a finalidade do painel não estava clara e que o trilho direito tinha organização/itens inadequados. Briefing [REFACTOR] de 18/07; decisões tomadas por texto e pelo painel de entrega interativa (D2/D3 de 19/07).

### 12.1 Clique no programa = abrir já editando (decisão A, do Mestre)
**Alternativas:** A) clique abre o Editor rápido direto (como estava); B) clique abre visualizador só-leitura com botão Editar.
**Decisão:** **A** — velocidade é o diferencial ("clica e já tem a possibilidade de editar"). A proteção contra edição acidental vem do Desfazer permanente (12.2), não de um degrau a mais.

### 12.2 Desfazer fantasma → aceso (obrigatório no port)
O botão **"Desfazer"** substitui o "Reverter": **sempre presente** na barra do Editor rápido, em estilo fantasma quando não há o que desfazer; **acende nas cores de ação do sistema (laranja)** no instante em que QUALQUER edição acontece. Funciona em **2 degraus**: com edição não salva, desfaz de volta ao conteúdo do arquivo; sem edição pendente mas com gravação recente, **desfaz a própria gravação** (snapshot `fxPrevSaved` por arquivo). O snackbar de 5s da decisão A5 continua, chamando o mesmo mecanismo.
**Por quê:** o operador precisa VER que mexeu em algo e ter a saída à mão o tempo todo — o toast de 5s sozinho some rápido demais.

### 12.3 Importador antigo REMOVIDO (decisão quase óbvia, confirmada)
A aba **"Adicionar pasta"** do trilho e o painel de importar pasta ("Trocar pasta…") saíram: o Explorador cobre exatamente esse fluxo (Preparar lote → Enviar) com mais clareza. Os pontos de entrada (estado vazio e toolbar da Área de Trabalho) agora **levam ao Explorador** (`goScreen('explorer')`), com texto explicando o caminho. Código do importador está morto no mockup — **não portar**.

### 12.4 Trilho direito: rótulos desambiguados + divisor ação×apoio
Dois "Editor" com efeitos opostos violavam "nome do botão = efeito do botão". Agora: **"Editor G-code"** (lote — tooltip diz que passa por Conferir→Executar) × **"Editor rápido"** (Explorador — tooltip diz que Salvar grava direto). Um **divisor** (`.drawer-sep`) separa abas de AÇÃO (Configurar/Editor) das de APOIO (Calc./Tabelas).

### 12.5 Comunicação de propósito
- **Linha de contexto** no topo do Explorador (`.fx-context`): *"Um programa: clique para abrir e editar na hora · Vários de uma vez: Preparar lote → enviar para a Área de Trabalho"* — separa consulta/edição individual × lote sem tentativa e erro.
- **Atalho "Editar em lote →"** dentro do Editor rápido: fecha a gaveta, liga o Preparar lote e já põe o programa aberto no carrinho.
- **Hint do Setup** completado: *"...converte em G-code e mostra tudo na Conferência antes de gravar"* (proposta de valor: intenção → código → conferência).
- Texto do modal Sobre alinhado à decisão #16 ("Editor CNC com verificação e edição em lote").

### 12.6 Correção de registro
O suposto bug `<\span>` no rodapé de status (apontado no diagnóstico) **não existia** — era artefato de exibição da ferramenta de busca; o código estava correto.
