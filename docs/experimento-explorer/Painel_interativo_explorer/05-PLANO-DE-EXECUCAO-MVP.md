# Plano de Execução — MVP "Painel Explorer Otimizado" (Editor CNC)

> Entrada: `04-PROPOSTA-MVP-PAINEL-OTIMIZADO.md` (contexto/intenção). Este documento é o **plano de execução** derivado dele, cruzado com a documentação canônica.
> Formato: índice numerado, 1 linha por etapa + tamanho de modelo sugerido, ordem por dependência técnica → maior impacto.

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

1. **Cópia isolada** — copiar `01-MOCKUP-EXPLORER.html` para `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html` (pasta nova, caminho fixo), deixando o original intocado — **pequeno**
2. **Poda de escopo** — no arquivo do MVP, remover Área de Trabalho multi-grupo, calculadora, tabelas, carrinho multi-pasta, favoritos/recentes, seletor de máquina, importador "Trocar pasta…" e o formato "Por código"; o trilho direito fica com **2 gavetas** (Editor + Configurar/Setup) e o contador de seleção vira número simples, sem popover (depende de 1) — **intermediário**
   - 2.1 **Comunicação de propósito preservada** — a poda mantém a linha de contexto do Explorador (`.fx-context`, `03 §12.5`) e o hint do Setup ("converte em G-code e mostra tudo na Conferência antes de gravar"); texto que cite tela removida é reescrito, nunca apagado (depende de 2) — **pequeno**
3. **Função 1 — Lista/visualizador** — coluna "Códigos" com badges G54·T·S por varredura leve só-leitura, ⚠ para **multi-WCS e multi-T** no mesmo arquivo e badge de aviso próprio para "sem T declarado" (`03 §11.5`); painel de pré-visualização de código; **mapa de cliques da linha** (clique=abre editando · checkbox=seleciona · prévia=linha ativa; regra 2) (depende de 2) — **avançado**
4. **Função 2 — Editor 2D básico** — clique no programa abre já editando (digitar / salvar grava direto), subtítulo permanente "Salvar grava direto no arquivo" + toast com Desfazer (regra 3); botão **Desfazer** sempre visível — fantasma sem edição, laranja assim que algo muda — funcionando em 2 degraus (`03 §12.2`); rótulo na tela = **"Editor rápido"** (nome = efeito, `03 §12.4`); dos extras, manter apenas os que já existem no mockup base (realce, buscar, ir-para-linha) — nenhum recurso novo é construído e a vigia externa fica fora (depende de 3) — **intermediário**
5. **Função 3 — Setup por intenção** — portar do `cnc_state_panel_abstraction_v2.html` **só os 5 grupos** do `04 §2` (Ponto zero de destino · Ferramenta T/H · Rotação S · Refrigeração · Rotação de peça), com os controles tipados gerando código ao vivo, linha viva de resumo amigável e CTA numerado; o bloco Ponto zero de destino substitui o grupo da Área de Trabalho (regra 1) (depende de 2) — **avançado**
6. **Função central — aplicar de verdade** — fluxo selecionar na lista → Setup → Conferir → Publicar; o Conferir usa o relatório em modo "check" (futuro, "→ será G55", nada gravado) aplicando as **5 regras Fanuc** do `03 §1` ao ponto zero e a regra irmã de ferramenta do `03 §11.5` (T/H repetido troca mostrando o alcance real; 0 ou 2+ distintos viram aviso, nunca troca cega); Publicar grava **simulado em memória no mockup** (depende de 3 e 5) — **intermediário**
   - 6.1 **Relatório em modo execução** — depois de Publicar o mesmo modal vira modo "exec" (passado, "→ virou G55 ✓") com as 2 saídas da decisão A6 ("Limpar concluídos" · "Voltar ao Explorador"); "Limpar concluídos" **nunca** aparece no modo check (`03 §11.1`) (depende de 6) — **pequeno**
7. **Muro de monetização** — cap de 5 programas por lote: ao marcar o 6º, aviso inline no contador **sem modal** (regra 4); o bloqueio real e o modal "grátis até 5 · assine para volume total" só no CTA de aplicar; nenhum outro gate no MVP (depende de 3 e 6) — **pequeno**
8. **Higiene de estado** — função única `countPlanned` alimentando resumo vivo, CTA e relatório; plural por troca de palavra inteira (`n===1?'edição':'edições'`), nunca sufixo concatenado; depois de aplicar, os campos do Setup zeram e a seleção de programas permanece (`03 §11.3` e `§11.4`) (depende de 5 e 6) — **intermediário**
9. **Responsividade** — compactação automática ≤1366px (gaveta aberta oculta Modificado/Tamanho) + smoke test em 1366×768; **executar por último, depois da etapa 15**, para o teste cobrir também o diff lado a lado (depende de 11 a 15) — **pequeno**
10. **Fora de escopo documentado** — bloco no próprio arquivo do MVP listando o que foi retirado e por quê; **executar por último, depois da etapa 15** (depende de 15) — **pequeno**
11. **Diff visual na Conferência** — relatório com trecho antes/depois lado a lado e linha alterada destacada; colapsado por programa em lotes grandes, expandido onde há aviso (depende de 6) — **avançado**
12. **Receitas de Setup** — salvar a combinação de intenções como receita nomeada em `localStorage` e reaplicar em 1 clique, montando intenções pendentes com prévia viva, nunca gravando direto (depende de 5) — **intermediário**
13. **Painel proativo** — varredura aponta divergências da pasta ("3 programas com WCS diferente ⚠") como checklist informativo e dispensável; "confirmar" nunca aplica mudança sozinho (regra 6; depende de 3) — **avançado**
14. **Desfazer publicação** — reverter a última publicação em lote (simulado em memória no mockup); botão vive no relatório de execução, com guarda que avisa antes de sobrescrever arquivo editado depois da publicação (regra 5; depende de 6.1 e 4) — **pequeno**
15. **Zero fricção de entrada** — o painel guarda a última pasta usada em `localStorage` e reabre nela com varredura e badges prontos; o 1º uso (ou pasta indisponível) mostra um único gesto "escolher pasta" no estado vazio do Explorador — substituto declarado do importador removido na etapa 2 (depende de 3) — **pequeno**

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
6. Roteiro: selecionar ≥2 programas → Setup (incluindo Ponto zero de destino) → Conferir mostra "→ será G55" sem gravar → Publicar aplica. **Casos obrigatórios:** arquivo com 2 WCS distintos = aviso de conflito sem troca · arquivo sem WCS = aviso + opção de inserir no bloco de inicialização · arquivo com G92 ou G10 L2 = aviso de atenção · 2 ferramentas distintas = aviso sem troca · 1 ferramenta repetida = troca com alcance real ("T01 (2×) → T05").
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
