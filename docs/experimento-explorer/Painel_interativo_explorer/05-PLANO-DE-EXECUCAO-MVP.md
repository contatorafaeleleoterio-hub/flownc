# Plano de Execução — MVP "Painel Explorer Otimizado" (Editor CNC)

status: pronto

> Entrada: `04-PROPOSTA-MVP-PAINEL-OTIMIZADO.md` (contexto/intenção). Este documento é o **plano de execução** derivado dele, cruzado com a documentação canônica.
> Formato: índice numerado, 1 linha por etapa + tamanho de modelo sugerido, ordem por dependência técnica → maior impacto.
> Refinado em 4 etapas (disambiguate → atomize → resilience → validate, 25/07/2026): cada etapa tem 1 verbo de ação, critério de conclusão mensurável, comportamento em caso de falha e dependências explícitas. Pronto para execução por qualquer agente.

---

## Contexto (por que este plano existe)

O documento-base `04-PROPOSTA-MVP-PAINEL-OTIMIZADO.md` pede um **MVP enxuto, construível em um dia**, extraído do mockup `01-MOCKUP-EXPLORER.html` (6.678 linhas, cheio de telas e ferramentas de apoio). O objetivo é um **Editor CNC** com o mínimo de telas, priorizando **velocidade → clareza → redução de erros**, mantendo **três funções obrigatórias**: (1) lista/visualizador com pré-visualização, (2) Editor 2D básico, (3) Setup (configuração por intenção). O restante vira "fora de escopo".

O trabalho de investigação cruzou o documento-base com a documentação canônica e ajustou o que estava impreciso ou incompleto (ver "Correções" abaixo), decidiu o modelo de monetização deste MVP e confirmou o diferencial competitivo.

### Correções do documento-base contra as fontes canônicas
- **Categoria** = "Editor CNC" (decisão #16) — o documento-base já está correto; manter, nunca "editor em lote".
- **Setup "completo"**: a referência real é `Painel_configurar_programas_interativo/cnc_state_panel_abstraction_v2.html` — painel de estados Fanuc com controles tipados (segmented/radio/toggle/slider/stepper/number/conditional) por grupo modal, cada um gerando código NC ao vivo. Usar **só** essa camada de Setup; ignorar o resto do arquivo.
- **Editor 2D — tensão resolvida**: o documento-base o quer obrigatório com extras "desejáveis"; a monetização (`11 §4.5` / `02`) alerta que editor de texto **não é fosso competitivo** e não deve receber engenharia pesada nem virar isca paga. Reconciliação: Editor 2D **básico e replicado** (table-stakes); extras (realce, buscar, ir-para-linha, vigia externa) só se baratos no mockup; **nunca** gate de pagamento sobre ele.
- **Regras de usinagem** (rodadas 3/4 do `03-DECISOES-PAINEL.md`) que o MVP herda: "destino declarado" (grupo = destino, Conferência materializa a troca de WCS), nunca troca cega em multi-WCS/multi-ferramenta, "uma verdade por número" (`countPlanned` único), clique no programa já abre editando + Desfazer sempre presente.

---

## Monetização — decisão para este MVP (prioridade 1→2 da missão)

**O que funciona no mercado (concorrência real):** CIMCO Edit (US$ 475–3.629), NCPlot (US$ 299), Predator (~US$ 575 / US$ 250/ano), G-Wizard (descontinuado). Todos são **editores de arquivo único**, code-first, caros e sem edição em lote nem camada de intenção. O que comprovadamente vende no B2B de usinagem: preço de impulso em R$, offline-first/portátil, e **integridade/segurança do código intactas** (aversão a sinistro de fuso).

**Cruzamento com as decisões internas (`11`, `02`, `03`, `04`):** modelo travado = **Freemium com teto por tamanho de lote**. No lançamento: **todas as funções liberadas no grátis; a única limitação é 5 programas por lote**, sem expiração. Muro concentrado no volume (5 grátis → ilimitado pago), porque é o único ponto sem fuga grátis fácil. Editor 2D = bônus, não isca. Painel/funções novas = tier pago no futuro. Segurança (varredura, SHA-256) 100% intacta no grátis.

**Ajuste do MVP (seção 4 do documento-base) para coerência:** as 3 funções já entregam o valor percebido exato do modelo — preview de códigos = confiança grátis; Setup intenção→código = o valor; Editor 2D = bônus. O **único muro** do MVP é o cap de **5 programas por lote** no fluxo de Setup/aplicação (modal limpo "grátis até 5 · assine para volume total"), sem gate em nenhuma outra função.

---

## Diferencial competitivo (prioridade 5 da missão)

As três funções obrigatórias **já contêm** diferenciais que nenhum concorrente mapeado oferece:
1. **Lista com coluna "Códigos"** — badges de G54/T/S detectados no arquivo direto no explorador, com ⚠ para multi-WCS. Nenhum editor concorrente mostra os códigos na navegação (é preciso abrir arquivo por arquivo).
2. **Setup por intenção** — intenção → G-code com prévia amigável ao vivo antes de gravar. Concorrentes são code-first, sem camada de abstração de intenção.
3. **Editor 2D** é table-stakes (replicado), mas combinado com os dois acima compõe um conjunto inédito.

**Conclusão:** as três funções bastam para competir. **Nenhuma função nova é proposta** — o plano se concentra apenas nelas.

---

## Melhorias de valor (aprovadas 25/07/2026)

Cinco melhorias aprovadas pelo Mestre para reforçar o valor central ("sem medo de errar") e a velocidade, sem criar tela nova nem gate de pagamento:
1. **Diff visual na Conferência** — o relatório mostra o trecho do código antes/depois lado a lado, com a linha alterada destacada; conferir vira "ver com os próprios olhos", não "confiar no resumo".
2. **Receitas de Setup** — a combinação de intenções montada no Setup pode ser salva como receita nomeada e reaplicada em 1 clique; o trabalho repetido do dia a dia cai de minutos para segundos.
3. **Painel proativo** — a varredura que já alimenta os badges também aponta divergências ("3 programas desta pasta com WCS diferente ⚠") como checklist que o operador só confirma; o painel deixa de esperar e passa a assistir a preparação.
4. **Desfazer publicação** — botão "reverter última publicação" devolve os arquivos ao estado anterior à gravação (no mockup, simulado em memória); elimina o último resquício de medo.
5. **Zero fricção de entrada** — o painel abre já na última pasta usada, com varredura e badges prontos, sem nenhuma configuração inicial.

---

## Regras de interação (crítica aprovada pelo Mestre em 25/07/2026)

Revisão de interação do plano contra `03-DECISOES-PAINEL.md` gerou 6 regras vinculantes para a construção:

1. **Destino do ponto zero sem grupos** — o MVP cortou a Área de Trabalho com grupos, então o gesto de declarar "este programa vai rodar em G55" passa a ser um bloco **Ponto zero de destino** dentro do Setup. A Conferência continua materializando a troca (as 5 regras Fanuc do `03 §1`). Como o formato "Por código" também saiu do MVP (etapa 2), some a única porta por onde um G54–G59 podia ser digitado à mão: o ponto zero passa a nascer **só** da escolha do destino, por construção — nada a bloquear.
2. **Mapa de cliques da linha** — na lista: **clique na linha = abre já editando** (decisão 12.1) · **checkbox = seleciona para o Setup** (seleção nunca comanda alteração) · **pré-visualização** = painel de leitura da linha ativa antes de qualquer edição, que vira editor no clique. Esse mapa é definido na etapa 3, antes do fluxo de lote — não descoberto na etapa 6.
3. **Dois regimes de gravação anunciados** — Editor 2D salva direto; Setup passa por Conferir→Publicar. Como no MVP os dois convivem na mesma tela, a comunicação da decisão A5 é obrigatória: subtítulo permanente "Salvar grava direto no arquivo" no Editor 2D + toast com Desfazer.
4. **Muro dos 5 sem modal na marcação** — marcar o 6º programa **não** abre modal (fricção repetida, mesma lógica que rejeitou modal na A9); o contador mostra aviso inline ("6 selecionados · grátis aplica até 5") e o bloqueio real acontece só no CTA de aplicar.
5. **Mapa de desfazeres** — 3 camadas com lugar fixo: undo do editor (Ctrl+Z) · Desfazer de gravação do Editor 2D (2 degraus, decisão 12.2) · "Reverter última publicação" vive no relatório de execução. Guarda obrigatória: se algum arquivo foi editado **depois** da publicação, a reversão avisa e pede confirmação antes de sobrescrever a edição manual.
6. **Proativo sem alarme falso** — WCS diferente entre programas da pasta pode ser legítimo (fixações diferentes); o checklist é informativo e **dispensável**, o "confirmar" nunca aplica mudança sozinho, e o ⚠ forte fica reservado ao multi-WCS dentro do **mesmo** arquivo.

Ajustes menores: receita reaplicada monta intenções pendentes e mostra a prévia viva (nunca grava direto) · "zero fricção" vale do 2º uso em diante (o 1º uso escolhe a pasta, uma única vez) · o diff da Conferência colapsa por programa em lotes grandes (expandido onde há aviso).

---

## Plano de execução (índice)

> Toda etapa declara de quem depende. Onde não há `(depende de …)`, a etapa pode começar a qualquer momento. Nada aqui é renumerado: itens novos entram só como sub-item `N.1`.

1. **[CRÍTICO]** **Cópia isolada** — copiar `01-MOCKUP-EXPLORER.html` para `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html` (pasta nova, caminho fixo), deixando o original intocado — **pequeno**
   - Critério de conclusão: o novo arquivo existe nesse caminho e `git status` mostra `01-MOCKUP-EXPLORER.html` sem alteração.
   - Se falhar (cópia não aparece, ou o original aparece alterado no `git status`): parar imediatamente e rodar `git checkout -- 01-MOCKUP-EXPLORER.html` para restaurar o original antes de repetir a cópia. Nunca seguir para a etapa 2 com o original divergente.
2. **Remover** do arquivo do MVP as telas/ferramentas fora de escopo: Área de Trabalho multi-grupo, calculadora, tabelas, carrinho multi-pasta, favoritos/recentes, seletor de máquina, importador "Trocar pasta…" e o formato "Por código" (depende de 1) — **intermediário**
   - Critério de conclusão: buscar no arquivo pelos termos "Área de Trabalho", "calculadora", "tabelas", "carrinho", "favoritos", "recentes", "seletor de máquina", "Trocar pasta…" e "Por código" — nenhuma ocorrência restante referente a essas telas.
   - Se falhar (algum termo ainda aparece na busca): não seguir para a etapa 3; reverter a edição do arquivo do MVP para o estado da etapa 1 (`git diff`/desfazer) e remover de novo, item por item, conferindo a busca depois de cada remoção.
   - 2.1 **Comunicação de propósito preservada** — a poda mantém a linha de contexto do Explorador (`.fx-context`, `03 §12.5`) e o hint do Setup ("converte em G-code e mostra tudo na Conferência antes de gravar"); texto que cite tela removida é reescrito, nunca apagado (depende de 2) — **pequeno**
     - Critério de conclusão: `.fx-context` e o hint do Setup continuam visíveis no HTML; nenhum texto restante cita, pelo nome, uma tela removida na etapa 2.
     - Se falhar (`.fx-context` ou o hint sumiram): restaurar o trecho a partir do arquivo gerado na etapa 1 e reaplicar a poda da etapa 2 sem remover esse trecho.
   - 2.2 **Simplificar** o trilho direito para 2 gavetas (Editor + Configurar/Setup) e trocar o contador de seleção por número simples, sem popover (depende de 2) — **pequeno**
     - Critério de conclusão: o trilho direito exibe exatamente 2 gavetas; clicar no contador de seleção não abre popover, só mostra o número.
     - Se falhar (sobra popover ou gaveta extra): reverter só esse trecho de layout e refazer, sem tocar no que já passou em 2.1.
3. **Adicionar** à lista/visualizador a coluna "Códigos" com badges G54·T·S por varredura leve só-leitura, incluindo ⚠ para multi-WCS e multi-T no mesmo arquivo e badge de aviso próprio para "sem T declarado" (`03 §11.5`) (depende de 2) — **avançado**
   - Critério de conclusão: sem abrir nenhum arquivo, a lista mostra os badges G54·T·S; um arquivo com 2 WCS distintos mostra ⚠; um arquivo com 2 T distintos mostra ⚠; um arquivo sem T declarado mostra o badge de aviso próprio.
   - Se falhar (badge errado, ausente ou ⚠ não aparece no caso multi-WCS/multi-T): não seguir para 3.1; testar a varredura contra pelo menos 1 arquivo de exemplo de cada caso (normal, multi-WCS, multi-T, sem T) até os 4 baterem.
   - 3.1 **Criar** o painel de pré-visualização de código, que mostra a linha ativa da lista sem permitir edição (depende de 3) — **intermediário**
     - Critério de conclusão: selecionar (sem marcar checkbox nem clicar) uma linha da lista atualiza o painel de pré-visualização com o conteúdo dessa linha; digitar no painel não é possível.
     - Se falhar (painel não atualiza ou aceita edição): corrigir o vínculo painel↔linha-ativa antes de seguir para 3.2 — 3.2 depende do comportamento correto deste painel.
   - 3.2 **[CRÍTICO]** **Implementar** o mapa de cliques da linha: clique na linha abre já editando · marcar o checkbox seleciona para o Setup sem abrir o editor · a pré-visualização (3.1) mostra a linha ativa antes de qualquer clique (regra 2) (depende de 3.1) — **intermediário**
     - Critério de conclusão: marcar o checkbox de uma linha não abre o editor; clicar na linha (fora do checkbox) abre o editor já editando essa linha.
     - Se falhar (checkbox abre editor, ou clique não abre): parar e não seguir para a etapa 4 — o Editor 2D (etapa 4) depende deste mapa de cliques estar certo; um mapa errado propaga o erro para toda a experiência de edição.
4. **Implementar** o comportamento de abertura do Editor 2D: clique no programa abre já editando (digitar / salvar grava direto), com o subtítulo permanente "Salvar grava direto no arquivo" e toast com Desfazer ao salvar (regra 3), sob o rótulo de tela "Editor rápido" (depende de 3.2) — **intermediário**
   - Critério de conclusão: o editor exibe o texto "Salvar grava direto no arquivo" e o rótulo "Editor rápido"; salvar grava o arquivo e mostra um toast contendo a ação Desfazer.
   - Se falhar (subtítulo, rótulo ou toast ausentes): corrigir antes de seguir para 4.1 — o aviso "Salvar grava direto no arquivo" é a comunicação obrigatória da regra 3; não pode faltar.
   - 4.1 **[CRÍTICO]** **Implementar** o botão Desfazer do Editor 2D em 2 degraus (`03 §12.2`): fantasma quando não há edição, laranja assim que algo muda, primeiro clique desfaz a edição não salva, segundo clique (se já salvo) desfaz a própria gravação (depende de 4) — **intermediário**
     - Critério de conclusão: digitar no editor acende o Desfazer em laranja; acionar Desfazer com edição não salva volta ao conteúdo do arquivo; acionar Desfazer depois de já ter salvo desfaz a gravação (2º degrau).
     - Se falhar (qualquer um dos 2 degraus não desfaz corretamente): não seguir para 4.2 nem para a etapa 5; Desfazer é a garantia contra perda de trabalho do operador — testar os 2 degraus separadamente até os dois baterem antes de avançar.
   - 4.2 **Manter** no Editor 2D apenas os extras já existentes no mockup-base `01-MOCKUP-EXPLORER.html` (realce, buscar, ir-para-linha) — nenhum recurso novo é construído nesta etapa e a vigia externa fica fora de escopo (depende de 4) — **pequeno**
     - Critério de conclusão: realce, buscar e ir-para-linha funcionam no editor do MVP exatamente como no mockup-base; nenhuma função de edição além dessas três existe no arquivo do MVP.
     - Se falhar (algum extra quebrou no port, ou apareceu recurso novo não listado): remover o recurso não listado; corrigir o extra quebrado comparando linha a linha com o mockup-base antes de seguir.
5. **Portar** do `cnc_state_panel_abstraction_v2.html` para o Setup do MVP só os 5 grupos do `04 §2` (Ponto zero de destino · Ferramenta T/H · Rotação S · Refrigeração · Rotação de peça), com os controles tipados gerando código ao vivo, linha viva de resumo amigável e CTA (botão de ação principal do Setup, ex.: "Aplicar") mostrando a contagem de alterações pendentes no próprio texto do botão (ex.: "Aplicar (3)"); o bloco Ponto zero de destino substitui o grupo da Área de Trabalho (regra 1) (depende de 2) — **avançado**
   - Critério de conclusão: os 5 grupos aparecem no Setup com seus controles; alterar qualquer controle atualiza, sem recarregar a página, a linha viva de resumo e o número exibido no texto do CTA.
   - Se falhar (grupo faltando, ou controle não atualiza a linha viva/CTA): comparar grupo a grupo contra `04 §2` e corrigir antes de seguir para a etapa 6 — a etapa 6 assume os 5 grupos funcionando.
6. **[CRÍTICO]** **Implementar** o fluxo selecionar na lista → Setup → Conferir → Publicar: o Conferir mostra o relatório em modo "check" (futuro, "→ será G55", nada gravado) aplicando as 5 regras Fanuc do `03 §1` ao ponto zero e a regra de ferramenta do `03 §11.5` (T/H repetido troca mostrando o alcance real; 0 ou 2+ distintos viram aviso, sem troca cega); Publicar grava as alterações simuladas em memória no mockup, sem tocar arquivo real em disco (depende de 3.2 e 5) — **intermediário**
   - Critério de conclusão: selecionar ≥2 programas → Setup (incluindo Ponto zero de destino) → Conferir mostra "→ será G55" sem gravar nada → Publicar registra as alterações em memória. Casos obrigatórios a testar: arquivo com 2 WCS distintos mostra aviso de conflito sem troca · arquivo sem WCS mostra aviso + opção de inserir no bloco de inicialização · arquivo com G92 ou G10 L2 mostra aviso de atenção · 2 ferramentas distintas mostram aviso sem troca · 1 ferramenta repetida mostra troca com alcance real (ex.: "T01 (2×) → T05").
   - Se falhar (qualquer um dos 5 casos obrigatórios não bater): esta é a lógica de segurança central do produto ("sem medo de errar") — não seguir para 6.1, 7 ou 8. Corrigir a regra específica e re-testar os 5 casos obrigatórios inteiros (não só o que falhou), porque as regras Fanuc são interdependentes e uma correção pode quebrar outro caso.
   - 6.1 **Trocar** o relatório para o modo execução depois de Publicar: o mesmo modal vira modo "exec" (passado, "→ virou G55 ✓") com as 2 saídas da decisão A6 ("Limpar concluídos" · "Voltar ao Explorador"); "Limpar concluídos" nunca aparece no modo check (`03 §11.1`) (depende de 6) — **pequeno**
     - Critério de conclusão: depois de Publicar, o relatório mostra "→ virou G55 ✓" e os botões "Limpar concluídos" e "Voltar ao Explorador"; no modo check (antes de Publicar), "Limpar concluídos" não existe na tela.
     - Se falhar (modo exec não troca, ou "Limpar concluídos" aparece no modo check): corrigir a condicional de modo antes de seguir para a etapa 14, que depende deste modo execução.
7. **[CRÍTICO]** **Implementar** o cap de 5 programas por lote: ao marcar o 6º programa, mostrar aviso inline no contador sem abrir modal (regra 4); bloquear de fato e mostrar o modal "grátis até 5 · assine para volume total" apenas quando o CTA de aplicar for clicado com mais de 5 marcados (depende de 3.2 e 6) — **pequeno**
   - Critério de conclusão: marcar 6 programas mostra aviso inline no contador sem abrir modal; clicar em aplicar com 6+ marcados abre o modal de limite de 5; com 5 ou menos marcados, o fluxo de aplicar segue sem modal nenhum.
   - Se falhar (bloqueio não aparece com 6+, ou bloqueia indevidamente com 5 ou menos): é a única regra de monetização do MVP — não seguir para a etapa 8 até o limite bater exatamente em 5 nos dois sentidos (libera até 5, bloqueia a partir de 6).
8. **Centralizar** a contagem de alterações pendentes numa função única `countPlanned` usada pelo resumo vivo, pelo CTA e pelo relatório, com pluralização por troca de palavra inteira (`n===1?'edição':'edições'`, nunca sufixo concatenado); depois de aplicar, os campos do Setup zeram e a seleção de programas permanece marcada (`03 §11.3` e `§11.4`) (depende de 5 e 6) — **intermediário**
   - Critério de conclusão: rodapé, CTA e relatório mostram sempre o mesmo número; 1 edição pendente exibe o texto "1 edição" e 2 exibem "2 edições" (nunca "ediçãoões"); depois de aplicar, os campos do Setup ficam vazios, os programas selecionados continuam marcados, e aplicar de novo sem alterar nada não duplica nenhuma edição no relatório.
   - Se falhar (números divergem entre os 3 pontos, ou duplica edição): garantir que rodapé, CTA e relatório leem todos da mesma função `countPlanned`, nunca de cópia local; corrigir e reconferir os 3 pontos juntos, não um de cada vez.
9. **Implementar** a responsividade: compactação automática em telas ≤1366px (gaveta aberta oculta as colunas Modificado e Tamanho); **executar esta etapa por último de todo o plano, depois de todas as outras 14 etapas** (depende de 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14 e 15) — **pequeno**
   - Critério de conclusão: rodar o smoke test em resolução 1366×768 com a gaveta aberta — as colunas Modificado/Tamanho somem, nome e badges continuam legíveis, e o diff lado a lado da etapa 11 cabe na tela sem gerar barra de rolagem horizontal.
   - Se falhar (layout quebra ou aparece barra horizontal): como é a última etapa do plano, as etapas 1–8 e 11–15 já entregues continuam válidas — registrar a responsividade como pendência isolada, não bloquear a entrega do restante do MVP por causa dela.
10. **Documentar** no próprio arquivo do MVP o bloco "Fora de escopo", listando cada item retirado e o motivo; **executar depois da etapa 15** (a etapa 9 é sempre a última de todas, então esta etapa 10 vem antes dela) (depende de 15) — **pequeno**
    - Critério de conclusão: o bloco "Fora de escopo" existe dentro do HTML do MVP, com um motivo escrito para cada item retirado.
    - Se falhar (bloco ausente ou incompleto): não considerar o plano fechado; completar a lista antes de rodar a etapa 9 (última do plano).
11. **Implementar** o diff visual na Conferência: cada alteração no relatório mostra o trecho antes/depois lado a lado com a linha alterada destacada, colapsado por programa em lotes grandes e expandido automaticamente onde há aviso (depende de 6) — **avançado**
    - Critério de conclusão: no Conferir, cada alteração mostra o trecho antes/depois com a linha destacada; num lote grande, o diff abre colapsado por programa, exceto os que têm aviso, que abrem expandidos.
    - Se falhar (diff não aparece, ou avisos não expandem): corrigir antes da etapa 9 — o smoke test de responsividade da etapa 9 depende deste diff estar pronto para caber na tela.
12. **Implementar** as Receitas de Setup: salvar a combinação de intenções montada no Setup como receita nomeada em `localStorage` e reaplicá-la em 1 clique, montando as intenções pendentes com prévia viva, sem gravar nada diretamente (depende de 5) — **intermediário**
    - Critério de conclusão: montar intenções → salvar como receita nomeada → limpar o Setup → reaplicar a receita em 1 clique reproduz as mesmas intenções pendentes e a mesma prévia (nada gravado); recarregar a página e a receita salva continua disponível.
    - Se falhar (receita não persiste após reload, ou reaplicar não reproduz o mesmo resultado): checar a chave usada no `localStorage` e o serializador da receita; corrigir antes de considerar a etapa concluída — receita reaplicada nunca pode gravar direto (regra herdada da seção "Ajustes menores").
13. **[CRÍTICO]** **Implementar** o painel proativo: a varredura da pasta aponta divergências (ex.: "3 programas desta pasta com WCS diferente ⚠") como checklist informativo e dispensável, em que "confirmar" nunca aplica mudança nenhuma sozinho (regra 6) (depende de 3) — **avançado**
    - Critério de conclusão: uma pasta com WCS divergente entre programas mostra o checklist; clicar em "confirmar" não altera nenhum arquivo; uma pasta homogênea (sem divergência) não mostra o checklist.
    - Se falhar ("confirmar" alterar algum arquivo sozinho): corrigir imediatamente antes de liberar a etapa — um "confirmar" que aplica mudança sozinho contradiz a regra 6 e pode alterar programa do operador sem ação explícita dele.
14. **[CRÍTICO]** **Implementar** "Reverter última publicação": botão no relatório de execução que desfaz a última publicação em lote (simulado em memória no mockup), com guarda que avisa e pede confirmação antes de sobrescrever um arquivo editado depois da publicação (regra 5) (depende de 6.1 e 4.1) — **pequeno**
    - Critério de conclusão: depois de Publicar, clicar em "reverter última publicação" no relatório de execução restaura o estado anterior à gravação; se algum arquivo foi editado depois da publicação, a reversão mostra aviso e pede confirmação antes de sobrescrever essa edição.
    - Se falhar (a guarda não avisa antes de sobrescrever edição posterior): não liberar a função — reverter sem essa guarda pode apagar trabalho manual do operador feito depois da publicação, o exato medo que o produto promete eliminar.
15. **Implementar** a zero fricção de entrada: o painel guarda a última pasta usada em `localStorage` e reabre nela com varredura e badges já prontos; no 1º uso (ou se a pasta guardada estiver indisponível), mostrar um único gesto "escolher pasta" no estado vazio do Explorador, substituto declarado do importador removido na etapa 2 (depende de 3) — **pequeno**
    - Critério de conclusão: recarregar o painel reabre a última pasta usada, já com badges visíveis, sem pedir nada ao operador; só no 1º uso (ou com a pasta indisponível) o painel pede a pasta, uma única vez.
    - Se falhar (pasta guardada não reabre): cair no estado vazio "escolher pasta" já previsto para o 1º uso — esse é o próprio fallback da etapa, não é bloqueante para as demais.

---

## Arquivos-chave
- Base a copiar: `docs/experimento-explorer/Painel_interativo_explorer/01-MOCKUP-EXPLORER.html`
- Fonte do Setup: `docs/experimento-explorer/Painel_configurar_programas_interativo/cnc_state_panel_abstraction_v2.html`
- Regras herdadas: `docs/experimento-explorer/Painel_interativo_explorer/03-DECISOES-PAINEL.md`
- Regras de usinagem: `docs/experimento-explorer/Painel_configurar_programas_interativo/Manual_Programacao_Fanuc_CNC.md`
- Novo arquivo do MVP (caminho fixo, conforme a proposta `04 §1`): `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html`

## Fora de escopo desta 1ª versão
Área de Trabalho multi-grupo por ponto zero · carrinho multi-pasta · calculadora e tabelas · favoritos/recentes · seletor de máquina/perfil · importador "Trocar pasta…" · formato "Por código" (substituir/inserir/renomear/remover) · placar de fatos · Sequenciador. Todos registrados como candidatos a versões seguintes.

## Verificação

Um item por etapa, **numerado igual à etapa** (a etapa N se conclui quando o item N passa). Base: abrir o HTML do MVP no navegador pelo protocolo de abertura de entrega — as 3 funções devem operar a partir de uma única tela + gavetas.

1. O arquivo existe no caminho fixado e `git status` mostra `01-MOCKUP-EXPLORER.html` **sem alteração**.
2. Nenhum item podado aparece no MVP (buscar no arquivo: Área de Trabalho, calculadora, tabelas, carrinho, favoritos, recentes, seletor de máquina, "Trocar pasta…", "Por código"); o trilho mostra 2 gavetas; o contador de seleção é número simples, sem popover.
   - 2.1 A linha de contexto do topo do Explorador continua visível e nenhum texto da tela cita função removida.
3. Sem abrir arquivo nenhum, a lista mostra os badges G54·T·S; arquivo com 2 WCS distintos mostra ⚠, com 2 T distintos mostra ⚠, sem T declarado mostra o badge de aviso; marcar checkbox não abre editor; clique na linha abre editando; a prévia mostra a linha ativa sem permitir edição.
4. O editor exibe "Salvar grava direto no arquivo" e o rótulo "Editor rápido"; digitar acende o Desfazer em laranja; Desfazer com edição não salva volta ao conteúdo do arquivo; salvar mostra o toast com Desfazer; acionar Desfazer já salvo desfaz a própria gravação (2º degrau).
5. Os 5 grupos do Setup aparecem com seus controles; mexer em qualquer um atualiza na hora a linha viva de resumo e o número do CTA.
6. Roteiro: selecionar ≥2 programas → Setup (incluindo Ponto zero de destino) → Conferir mostra "→ será G55" sem gravar → Publicar grava as alterações (simulado em memória no mockup, sem tocar o arquivo real em disco) e o relatório passa ao modo execução. **Casos obrigatórios:** arquivo com 2 WCS distintos = aviso de conflito sem troca · arquivo sem WCS = aviso + opção de inserir no bloco de inicialização · arquivo com G92 ou G10 L2 = aviso de atenção · 2 ferramentas distintas = aviso sem troca · 1 ferramenta repetida = troca com alcance real ("T01 (2×) → T05").
   - 6.1 Depois de Publicar o relatório muda para o passado ("→ virou G55 ✓") e oferece "Limpar concluídos" e "Voltar ao Explorador"; no Conferir, "Limpar concluídos" não existe.
7. Marcar 6 programas → aviso inline no contador (sem modal); clicar em aplicar → modal de 5/lote; com 5 ou menos, fluxo livre.
8. Rodapé, CTA e relatório mostram **o mesmo número**; 1 edição escreve "1 edição" e 2 escrevem "2 edições" (nunca "ediçãoões"); depois de aplicar, os campos do Setup estão vazios, os programas seguem marcados e clicar em aplicar de novo não duplica nada.
9. Smoke 1366×768 com gaveta aberta (rodado depois da etapa 15): Modificado/Tamanho somem, nome e badges legíveis, e o diff lado a lado da etapa 11 cabe sem barra horizontal.
10. O bloco "Fora de escopo" está dentro do HTML do MVP, com o motivo de cada item retirado.
11. No Conferir, cada alteração mostra o trecho antes/depois com a linha destacada; lote grande abre colapsado por programa, com os avisos expandidos.
12. Montar intenções → salvar como receita nomeada → limpar → reaplicar em 1 clique monta as intenções pendentes com o mesmo resultado na prévia (nada gravado); recarregar a página e a receita continua salva.
13. Pasta com WCS divergente exibe o checklist dispensável; "confirmar" não altera arquivo nenhum; pasta homogênea não exibe nada.
14. Após Publicar, "reverter última publicação" (no relatório de execução) restaura o estado anterior; se um arquivo foi editado depois da publicação, a reversão avisa e pede confirmação antes de sobrescrever.
15. Recarregar o painel reabre a última pasta usada com badges já visíveis; só o 1º uso (ou pasta indisponível) pede a pasta, uma única vez.
