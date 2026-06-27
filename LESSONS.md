# Lessons — FlowNC

## 2026-06-27 — `QWebEngineView.grab()` é flaky p/ screenshot; HTML como UI real funciona bem
- **Captura de screenshot do WebEngine:** `view.grab()` captura o widget, mas o conteúdo web é composto fora dele → a imagem depende do instante do paint. Capturas offscreen saem **em branco**; mesmo com janela visível, re-renderizar via `runJavaScript` e dar `grab()` flutua entre rodadas (estados divergem ~96k–430k px aleatoriamente). Mitigações que ajudam mas não resolvem: desligar transições/animações via CSS injetado, aquecimento de ~1.5s, esperar `loadFinished`. Para gating pixel-exato confiável, trocar por método determinístico (headless/devtools do Chromium ou sync de frame). Até lá, trava visual = **indicativa, não bloqueante**.
- **HTML-como-UI-real (PySide6 + QWebEngineView + QtWebChannel):** abordagem sólida — o contrato HTML aprovado vira a UI executável e o Python (bridge) mantém regra de negócio. Padrão que funcionou: bridge expõe `@Slot(...result=str)` retornando estado JSON; JS chama `bridge.metodo(args, callback)` e re-renderiza com `window.FlowNC.render(state)`; cada função JS fica "bridge-aware" (usa a bridge se existir, senão cai no demo do navegador). Reusar as funções de domínio já testadas (`scan_lote`, `aplicar_edicoes_no_programa`, `salvar_no_lugar`, `renomear_em_duas_fases`) em vez de reimplementar — gravação/renomeação reais saíram de graça e verdes.

## 2026-06-26 — Mypy type collision com variáveis de loop reutilizadas e build do PyInstaller com dist não vazio
- **Tipagem em Loops Reutilizados (mypy):** Reutilizar o mesmo nome de variável local de loop (como `itens`) para iterar coleções de tipos diferentes em loops consecutivos no mesmo método (ex: em `rail.py` para `_GRUPOS_ATIVOS` e `_GRUPOS_SOON`) faz com que o `mypy` gere erros de tipo incompatível de atribuição e desempacotamento de tuplas. Solução: utilizar nomes de variáveis distintos (como `itens_soon`) para evitar poluição e inferência incorreta.
- **PyInstaller em dist Não Vazio:** O PyInstaller falha ao tentar criar o pacote final em `dist/` se a pasta de destino correspondente ao app já contiver um build anterior. A execução do build deve ser sempre feita com a flag `-y` (`--noconfirm`) para limpar automaticamente o diretório de destino sem confirmações interativas que travam o ambiente automatizado/CI.

## 2026-06-24 — Restyle dos widgets antigos ≠ reprodução fiel do mockup (verificar lado a lado)
Ao "portar" o mockup refinado (`mockup-refinado.html`) para o app, a 1ª abordagem foi **restilizar e reposicionar os widgets v4 existentes** (`CompositorV4` 3 abas, `ProgramListV4` com cabeçalho próprio, cartões `_EdicaoCard`). Resultado: passou nos 197 testes e "parecia coerente", mas ficou **divergente do contrato** — 3 abas em vez de 4 segmentadas, work-card errado, cartões antigos sobrando, sem "Modelos salvos", sem gaveta inline `exprow-expand`, sem tela Verificação, slide/rodapé/modais fora do padrão. O Mestre reprovou.
- **Quando o contrato é um mockup pixel-a-pixel e a estrutura de componentes do app é diferente, NÃO restilizar o que existe — reconstruir componentes dedicados que espelham o mockup 1:1**, transcrevendo o CSS dele para QSS (`${TOKEN}`) e **aposentando** os widgets antigos. Reusar só o núcleo/lógica, nunca a casca.
- **"Testes verdes + visual coerente" não é critério de fidelidade.** O critério é **renderizar a tela e comparar lado a lado com a região correspondente do mockup** a cada passo. Sem essa comparação explícita, o "aproximado" passa despercebido.
- **Confirmar a estratégia com o Mestre antes de uma reescrita grande de UI:** restyle incremental vs rebuild fiel é uma decisão de abordagem que muda tudo — perguntar cedo evita refazer.

## 2026-06-23 — Refinos de Responsividade, Acessibilidade (:focus-visible) e Estilos no Design System
Nesta sessão de refinamento do Design System canônico (`design-system.html`), identificamos e corrigimos três problemas estruturais importantes de UI/UX:
- **Grid responsivo no CSS Grid:** O media query para telas menores reduzia as colunas de 6 para 5, mas o HTML mantinha os 6 elementos. Isso causava a quebra do layout responsivo (jogando a coluna "Ação" para fora). A solução correta foi ocultar a coluna secundária "Modificado" (`.dt`) de forma limpa, garantindo que o grid permanecesse com as 5 colunas funcionais sem quebras.
- **Acessibilidade nativa de foco (:focus-visible):** Vários componentes interativos (como abas `.tab`, botões segmentados `.segb` e `.select`) não possuíam indicador de foco visível nativo pelo teclado (outline/ring), dependendo apenas de classes estáticas. A criação de regras globais de `:focus-visible` no CSS resolveu a acessibilidade visual de teclado de forma robusta e automática para o app.
- **Classes semânticas contra estilo inline:** A presença de atributos `style="..."` inline (para chips `.rmchip` e botões de tamanho customizado na tabela) violava a diretriz de design system. A criação de classes específicas de cores de status para `.rmchip` e do utilitário compacto `.btn.iconly.sm` limpou o HTML mantendo o código semântico e baseado 100% em tokens.
- **Acessibilidade WAI-ARIA no Modal:** Elementos estáticos de diálogo devem carregar marcações como `role="dialog"` e `aria-modal="true"` para garantir a acessibilidade de leitores de tela.

## 2026-06-23 (sessão revisão doc canônico) — Doc de produto não prescreve telas/design; absorver, não duplicar; commitar só os paths da tarefa
Revisão de um "documento canônico" externo (em Downloads) trouxe 3 aprendizados:
- **Separar produto de design:** docs canônicos de produto/spec **não devem afirmar como devem ser as telas, quantas telas ou layout** — isso vive só no design system (`design-system.html`) + change `nova-proposta-painel`. Removidas "4 telas fixas/rail/colunas" do `PRD.md`, "barra lateral" do princípio "Lugares, não modos" em `CONTEXTO-FLOWNC.md`, e a citação a `painel_final_aprovado.html` como "contrato" em `ARQUITETURA.md`.
- **Validar contra a decisão firme, não contra o texto recebido:** o doc externo prescrevia **backup** e stack **Electron/React** — ambos contradizem o decidido (sem backup → atômica + dupla SHA-256; stack real Python/PySide6). Espelho corrigido. Conteúdo bom (contrato de domínio CNC §12, estados, edge cases) foi **absorvido** nos docs do repo (ARQUITETURA/PRD), sem criar um 2º "fonte da verdade".
- **Commit com pivô pendente no working tree:** havia o pivô de mockups/fontes **não aprovado** no working tree; commitar com `git add -A` arrastaria essas deleções. Regra: commitar **só os paths da tarefa** (`git add <arquivos>`), nunca `-A`, quando há trabalho de terceiros/pendente não relacionado.

## 2026-06-23 — Alinhamento e Sincronia Estrita no Design System antes do Mockup
Ao preparar o mockup final, identificamos inconsistências estruturais no Design System (`design-system.html`) e no WSD v2.0 que foram corrigidas antes de codificar:
- **Logo oficial na navegação:** A marca estilizada em texto na gaveta lateral `.sbnav` foi substituída pelo ativo de imagem oficial (`logo_flownc.png`), conforme a regra estrita de que toda aplicação de marca deriva pixel-a-pixel do ativo original.
- **Tabela Explorer de 6 colunas:** O grid da listagem Explorer foi expandido para 6 colunas para incluir a coluna "Alterações" com os chips de lote compactos (`.chip-action`), garantindo que o design system possua todos os componentes necessários do painel antes da sua implementação de fidelidade no mockup.
- **Mapeamento lógico de cores (Syntax Highlighting):** Em vez de injetar cores hexadecimais avulsas para colorir a sintaxe G-code, a melhor prática é mapear as famílias CNC (G, M, Coordenadas, Parâmetros) para os tokens semânticos adaptativos existentes (`var(--info)`, `var(--accent)`, `var(--ok)`, `var(--warn)`). Isso preserva a harmonia do Design System e garante suporte nativo a múltiplos temas (claro/escuro).
- **Cuidado com caminhos relativos em subdiretórios:** Ao editar os arquivos de planejamento/artefatos, atentar para o caminho absoluto de `task.md` e `implementation_plan.md` no sandbox (`.gemini`) para evitar erros de escrita e leitura de arquivo inexistente.

## 2026-06-21 (sessão 5b) — Faxina de assets: conferir quem ainda referencia antes de apagar
Num pivô de mockup, o working tree tinha as 6 fontes `mockups/assets/fonts/*.ttf` **apagadas** — mas o mockup **novo** (`painel_nova_proposta.html`) usa 5 delas via `@font-face` → commitar assim quebraria o "offline" (cai pra fonte do sistema). E o `painel_final_aprovado.html` apagado seguia citado como "contrato visual" em `CLAUDE.md`/`AGENTS.md`/`ARQUITETURA.md`/`DECISOES.md`/`PRD.md`.
- **Regra prática:** antes de deletar asset compartilhado (fonte, imagem) ou mockup, rodar `grep` por quem ainda o referencia (inclusive o artefato NOVO que está entrando). Deleção sem essa varredura = link morto + render quebrado.

## 2026-06-21 (sessão 5) — Doc mestre por fase + redirecionar ponteiros de design obsoletos
Para economizar tokens/contexto, consolidar os insumos de uma fase num **único doc mestre** (ex.: `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md` para a FASE 1) — incluindo os **tokens reais do design system extraídos do HTML** — para o agente executar sem abrir 6 documentos. Ao fazer isso, dois cuidados:
- **Ponteiros de design obsoletos:** quando o painel passa a ser "desenhado do zero", varrer (`grep`) e **redirecionar** todo ponteiro que mandava "consultar X como referência de design" (aqui: `GUIA-INTERACOES.md` em `CONTEXTO-IA.md` + 3 specs) para o novo rumo — senão um agente futuro segue material que não é mais base. Não mexer nas menções que são **regra de versionamento/histórico** (HISTORICO-VERSOES, IMPLEMENTACOES, LESSONS, README-índice).
- **Plano da fase seguinte pode estar defasado:** changes escritas contra o app atual (C1–C8, com IDs como `EdSave`) precisam de **alerta explícito de re-derivação** após o redesenho — não tratar como contrato fechado.

## 2026-06-21 (sessão 4) — Varredura completa de referências a arquivos obsoletos
Mesmo quando uma limpeza conceitual de mockups ou artefatos antigos é declarada como feita no HANDOFF, referências residuais ainda podem permanecer em seções periféricas (como metadados ou a lista de "Arquivos Críticos" no final do `PLAN.md`).
- **Regra prática:** Fazer uma varredura de texto global (`grep`) para garantir a erradicação completa das referências aos arquivos antigos em todos os documentos ativos e de planejamento de execução (`PLAN.md`, etc.), não se limitando apenas às seções principais de fluxo de tarefas.

## 2026-06-21 (sessão 3) — Conformidade do Ruff em scripts locais (E731 - lambda)
Ao executar verificações no repositório, o linter `ruff` checa inclusive as pastas auxiliares como `tools/` de acordo com a configuração de escopo. O uso de expressões lambda atribuídas a variáveis locais (ex: `lum = lambda c: ...`) dispara o erro `E731` (Do not assign a lambda expression, use a def).
- **Regra prática:** Reescrever sempre qualquer atribuição local de lambda utilizando `def` para manter a base de código 100% ruff-clean, mesmo em ferramentas administrativas de apoio como `gera_brand.py`.

## 2026-06-21 (sessão 2) — "Imagem violada": confirmar por hash; logo distorce com height fixo + max-width
Outra sessão mexeu nos assets da marca e o Mestre suspeitou que as **imagens** tinham sido alteradas. A verificação por hash (`git show HEAD:… | md5`) provou que os bitmaps (`logo_flownc.png`, `marca_velocidade.png`, `flownc.ico`, `.b64`) estavam **idênticos** ao commit; o `.svg`/`tokens.json` só diferiam em **quebra de linha** (CRLF×LF) — por isso o `git status` os mostrava limpos (normaliza EOL) mas o md5 divergia. O dano real foi outro: a **arte-fonte** `docs/logo/logo FlowNC.jpeg` tinha sido **deletada** (restaurada do git).
- **Regra prática:** antes de aceitar "a imagem foi alterada", comparar **hash do disco × `git show HEAD:`** e checar `git diff` ignorando EOL. Texto (svg/json) com quebra de linha trocada dá md5 diferente mas conteúdo igual.
- **Bug de exibição (CSS):** `<img style="height:NNpx">` (altura fixa) + `max-width:100%` dentro de coluna estreita **achata** a logo — o `max-width` corta a largura e a altura não acompanha, quebrando a proporção. Correção: `max-height` + `max-width:100%` + `width/height:auto` (escala mantendo proporção). Nunca fixar uma dimensão e limitar a outra na mesma imagem.
- **Vocabulário do Mestre:** "achatado" = a logo na proporção **real larga** (6,45:1), que é a CORRETA; a versão "espremida/condensada" é o defeito. Confirmar o termo antes de agir.

## 2026-06-21 — Logo fiel = preservar pixels, nunca redesenhar/vetorizar
Vários agentes falharam em "passar a logo para o design system" porque tentavam **recriar** a marca (texto em fonte genérica + barras em CSS, ou vetorização automática) — e todo redesenho diverge (tipografia, gradientes, halo). A arte só existe como raster (`docs/logo/logo FlowNC.jpeg`), sem vetor original.
- **Regra prática:** fidelidade exata só sai **preservando os pixels da arte**. O ativo oficial (`flownc/assets/brand/`) é derivado pixel-a-pixel por `flownc/tools/gera_brand.py`: remoção de fundo por **distância de cor** (não luminância) + **spill removal** (recupera a cor pura da letra na borda → mata o halo que sujava a logo no fundo claro). O `.svg` **envelopa a imagem** (`<image href="data:…">`), não é vetor refeito.
- **Validar com número, não no olho:** recompor o PNG sobre o fundo e fazer **diff de pixels** contra o original (deu ≈0,1/255) + painel de sobreposição. Aí "diferença perceptível = reprovado" vira medível.
- **Conferir o que se afirma da própria arte:** eu disse "4 barras"; ampliando o recorte, são **3** (longa/média/curta). Contar no pixel antes de cravar.
- **Pillow sem numpy:** keying/spill dá com `ImageMath.unsafe_eval`; armadilha: `**0.5` em imagem modo "I" quebra (`color must be int`) — converter a banda com `float(...)` antes da raiz.

## 2026-06-20 — Reorganizar docs: mover quebra referências; medir o raio antes
Ao consolidar a documentação numa pasta canônica, "mover tudo" parecia simples — mas um `grep` mostrou os docs referenciados em **30+ arquivos**, incluindo coisas intocáveis (`openspec/archive/`, `docs/impl/`, auditoria) e **tooling com caminho fixo**: as skills `plan-*` exigem `PLAN.md`/`HANDOFF.md` **na raiz** ("sempre leia/salve a partir de lá").
- **Regra prática:** antes de mover docs, `grep -rl` o nome em todo o repo; separar refs **ativas** (corrigir) de **históricas/arquivadas** (deixar). Não mover arquivos presos a tooling/gatilho.
- **Boas práticas de organização:** separar por **ciclo de vida** (canônico protegido × vivo), **fonte única sem cópia espelhada** (cópia+sync diverge; usar índice `README` em vez de duplicar).
- **Lock de arquivo no Windows:** `CONTEXTO-FLOWNC.md` aberto em editor dá `Device or resource busy`/`EPERM` no `mv`/escrita — pedir para fechar antes; não insistir em retry.

## 2026-06-20 — No Design System, o HTML manda sozinho
Nesta sessão eu deixei os `.md` entrarem cedo demais na leitura do Design System, e o Mestre precisou reforçar a regra: **`docs/_canonico/design-system.html` é o contrato e a fonte única da verdade**. `docs/_canonico/MAPA-ELEMENTOS.md` e `docs/_canonico/DESIGN-SYSTEM.md` existem só para espelhar o HTML, nunca para pautar decisão de contrato.
- **Regra prática:** ao auditar ou ampliar o DS, ler e decidir **direto no HTML**; só depois reconciliar os `.md`.
- **Sinal de erro:** se um doc estiver sendo usado para dizer "o que o contrato deve ser", a ordem está invertida.

## 2026-06-20 — Catálogo grande: classe nova pode colidir com uma existente
Ao adicionar o botão "limpar" (✕) do campo de busca, reusei a classe `.clear` — que JÁ existia no mesmo `design-system.html` como a moldura tracejada da "área de proteção" do logo (`border:1px dashed; padding:40px; display:inline-block`). O ✕ herdou a moldura + o padding gigante e virou uma caixa solta, quebrando 2 lugares (campo com foco + barra do editor). O Mestre pegou na revisão visual.
- **Regra prática:** num CSS grande e monolítico, antes de criar uma classe, **grep o nome no arquivo**; na dúvida usar nome específico (`.clr`, `.rmchip`, `.cbox`) em vez de genérico (`.clear/.tag/.val/.num`). Especificidade não salva: `.search .clear` vence nas props que ele define, mas o `.clear` global ainda injeta border/padding/display que só ele tem.
- **Podar escopo contra o código ANTES de codar:** o mapa previa ~45 componentes; cruzando com o app real (grep `QRadioButton/QSpinBox/QMenu/QTabWidget/QCheckBox/setAcceptDrops` + `QSplitter/QDateEdit/QSlider` ausentes) só **28 têm uso** — os outros 17 foram para "Avaliado e descartado". Catalogar o que o produto não usa é dívida, não completude. Validar no código, não supor.
- **Fiel ao app x coerente com o contrato:** o app pinta checkbox=verde e radio=slate (`theme.py` legado); no DS unifiquei em laranja (regra "laranja=seleção") e registrei a divergência como dívida a decidir — não silenciei nem inventei.

## 2026-06-20 — Limpeza de legado no contrato: corrigir primeiro, padronizar depois
Na revisão final do DS, a vontade inicial era sair trocando glifos antigos de cara. O Mestre travou certo: **o HTML só pode mudar para corrigir erro ou alinhar com o aprovado**. O caminho que funcionou foi: auditar o contrato, separar **erro real** de **legado visual**, e só então aplicar a padronização autorizada.
- **Regra prática:** antes de editar um mockup-contrato, listar o que é bug/risco concreto (ex.: `behavior:'instant'`, classe genérica colidindo, ação semântica ruim) e o que é apenas herança visual. Sem essa triagem, a limpeza vira redesign disfarçado.
- **Quando a padronização for aprovada:** aplicar o idioma visual novo no conjunto inteiro, não pela metade. Aqui, as demos antigas da área App só ficaram coerentes quando todas migraram para ícones funcionais nomeados/monocromáticos.

## 2026-06-17 — Working tree não pode acumular sessões inteiras sem commit
O working tree tinha ~50 arquivos não commitados de várias sessões anteriores (código v4 do Editor + ActionButton, 4 changes OpenSpec já "arquivadas" mas só no disco, logos, páginas de venda, site, mockups). Trabalho concluído ficou invisível ao git e misturado com WIP.
- **Regra prática:** cumprir o passo 5 do "encerrar sessão" (git add+commit) de verdade ao fim de CADA sessão — não deixar para depois. OpenSpec: o `archive` move a pasta no disco, mas só o commit registra; arquivar sem commitar = trabalho perdido na prática.
- **Limpeza retroativa:** quando já acumulou, agrupar por **frente coerente** (commits atômicos por concern: código / openspec / assets / docs-venda / mockups), nunca um blob único. Verificar saúde (pytest+ruff+mypy no venv) ANTES de commitar; o `git status --short` separa tracked×untracked pra mapear as frentes.

## 2026-06-17 — Decisão nova no GUIA precisa propagar para PLAN/CONTEXTO/openspec na mesma hora
Um relatório UX externo apontou 7 dívidas de sincronia (D-01..D-07) — todas confirmadas no código/docs. Causa raiz única: o `GUIA-INTERACOES.md` evoluiu até a v1.7.0 (stepper→barra de progresso, menu reestruturado em grupos+Dashboard, config movida pra dentro das abas) **sem propagar** para `PLAN.md`, `CONTEXTO-FLOWNC.md` e a change `mockup-redesign-lote` (tasks/specs). O `CONTEXTO` chegou a **se contradizer sozinho** (uma linha com o menu novo, outra com o antigo).
- **Regra prática:** ao fechar uma decisão de UI no guia, atualizar na mesma sessão TODOS os docs dependentes (PLAN, CONTEXTO, tasks/specs da change ativa). O guia é o canônico, mas canônico que não propaga vira armadilha.
- **Desambiguar plano = pensar no agente externo:** códigos de item (I1–I13/P1–P5) e IDs internos de mockup (`EdSave`/`head`/`editor`, "Mudança v4/2") eram opacos sem o laudo aberto. Adicionada legenda no PLAN e glosa em cada termo. Quem executa pode não ter o histórico — o plano tem que se bastar.

## 2026-06-16 (refino/propose) — Proposta vira contrato: passada de consistência + completar lacunas ANTES do mockup
Ao transformar o doc de proposta do redesign (`PROPOSTA-REDESIGN-LOTE.md`) em contrato, uma revisão dedicada achou contradições internas que passavam batido: **terminologia misturada** ("edição"×"alteração" entre stepper, botões e cartões), um **botão que sobrou** de decisão anterior ("+ Adicionar programa" mantido na regra de cor mesmo após o espelho ao vivo eliminá-lo — confirmado no mockup real, linhas 673/1175), e o **3º passo do stepper divergente** entre o doc ("Conferir") e o CONTEXTO ("Executar").
- **Regra prática:** antes de um doc virar contrato (mockup/spec), cruzar os rótulos de UI entre todas as seções e contra o CONTEXTO; validar afirmações factuais sobre o mockup no **arquivo real** (grep), não confiar no texto da proposta.
- **Completar lacunas de UX antes do pixel:** estados de erro (pasta sumiu/sem acesso), efeito do file watcher sobre a seleção já feita (programa marcado que sai = desmarca + avisa), acessibilidade (cor nunca é único sinal) e o gesto exato da barreira de gravação — definir no doc/spec evita retrabalho no contrato. Decisões de **produto** (vocabulário, gesto crítico, escopo de botão) = perguntar ao Mestre com recomendação (4 perguntas, recomendada em 1º); o resto = boas práticas, decidir direto.
- **Formalizar com OpenSpec:** a FASE 1 (mockup) virou a change `mockup-redesign-lote` cuja **spec é o critério de aceitação do GATE** (16 requisitos testáveis). As specs de comportamento do app ficam para a FASE 2 (C1–C8) — o mockup não muda código, então a change não traz "Modified Capabilities".

## 2026-06-16 — Redesign de UI: caminhar o painel parte-a-parte e registrar o vocabulário do Mestre
Refino do redesign da tela Lote. Aprendizados:
- **Processo que funciona com o Mestre:** descrever o painel **de cima para baixo, parte por parte**, esperando aprovação de cada uma. Ele ajusta **nome e comportamento na hora** — não adianta fechar tudo de uma vez.
- **Nome é decisão do Mestre e muda:** "Trocar código"→**"Substituir código"**; "Adicionar ao lote"→**"Adicionar alteração"**; "Conferir lote"→**"Executar alteração"**; aba **"Remover código"** reintroduzida (a "Retirar" tinha sido removida do plano em 2026-06-05). Não gravar rótulos sem confirmar; usar o vocabulário já conhecido no app.
- **Escopo cresce no refino:** o Mestre adicionou funções **novas além de C1–C8** — gaveta retrátil estilo chat (fechada some por completo), **espelho ao vivo da pasta** (file watcher) com busca/navegação-por-digitação/destaque-de-foco/voltar-ao-topo, e **divisória móvel** entre colunas (esquerda maior/foco). Registrar como "escopo novo a acrescentar ao PLAN.md **depois do GATE**", não como já planejado.
- **Salvar a análise no projeto, não só no temp do workflow:** o resultado do painel multi-agente vive em arquivo temporário; o Mestre cobrou "salve **tudo nos documentos**". Consolidar em `docs/PROPOSTA-REDESIGN-LOTE.md` (canônico) antes de descrever/avançar.
- **Seleção = caixinha, verdade única:** escopo por marcação (checkbox); "lote ativo" é só contador. Descartado o "carrinho/duas listas" (dois jeitos de dizer o que entra = erro num app que grava sem backup).

## 2026-06-15 — Um plano só: laudo/auditoria não é plano de execução
Tinha dois artefatos de plano vivos ao mesmo tempo — o `PLAN.md` (raiz, da finalização) e o laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` (auditoria) — e o Mestre cobrou "seguir apenas um plano para não usar o errado". Decisão: **`PLAN.md` é o único plano canônico**; o laudo vira **só referência detalhada por item** (com banner apontando pro PLAN). Ao revisar uma auditoria, **fechar as decisões em aberto** (não deixar "decidir com o Mestre" no doc executável) e **consolidar tudo num arquivo só** antes de chamar de "pronto para execução".
- **Regra prática:** auditoria/laudo = diagnóstico (causa, localização, risco). Plano = o que fazer, em que ordem, com gate. Não deixar os dois competindo como "o plano"; um aponta para o outro.
- **Antes de "pronto pra executar":** resolver ambiguidades com 1–2 perguntas (recomendação em 1º lugar), agrupar itens acoplados em changes coerentes, e fixar a ordem/gate (aqui: mockup-primeiro + aprovação antes de qualquer código).

## 2026-06-14 — `stretch` em QHBoxLayout só vale com SizePolicy Expanding
Mudei o `stretch` dos painéis da tela Lote (8/13) e visualmente nada mudou — continuavam quase iguais. Causa: QWidget/QFrame têm política horizontal **Preferred** por padrão, então o `stretch` divide só a *sobra* depois dos `sizeHint`, e o sizeHint da tabela de Programas dominava. Correção: `setSizePolicy(Expanding, Expanding)` nos **dois** painéis — aí a proporção do `stretch` passa a valer de fato (ficou 12/13 ≈ 48%/52%). Regra: quando ajustar proporção via `stretch` e não surtir efeito, conferir a SizePolicy antes de mexer nos números.

## 2026-06-13 — Remover uma feature: mapear o que depende dela antes
Ao tirar o backup "totalmente" (decisão do Mestre: redundante na oficina), o alvo óbvio era o controle na tela Lote — mas o backup sustentava também a **cópia de originais na publicação** e o **"↩ Restaurar originais" do Histórico**. Antes de prometer "remover X", `grep -i x` em todo o código e listar o que cai junto; surfacing do efeito colateral (perder o "desfazer publicação") na proposta, não no meio do apply. A garantia anti-corrupção (escrita atômica + SHA-256 do `inplace_save`) é **independente** do backup e permaneceu — separar "segurança contra corrupção" de "cópia para desfazer" evita remover demais.

## 2026-06-13 — `openspec archive` é estrito e NÃO é atômico
Arquivar uma change com specs-delta exige que as specs casem 100% com a main, senão aborta — e em alguns casos **deixa pasta parcial** em `openspec/specs/` (limpar antes de repetir). Checklist quando recusar: (1) toda spec (delta e main) precisa de `# titulo` + `## Purpose` + `## Requirements`; requisitos fora da seção `## Requirements` ficam invisíveis. (2) `## MODIFIED Requirements` só aceita header **idêntico** a um já existente na main — requisito novo vai em `## ADDED Requirements`; para "renomear", use o nome antigo no header (o corpo atualiza). (3) `## REMOVED Requirements` precisa do header existir na main. Rodar `openspec archive <nome> --yes` e ir corrigindo o que ele aponta, um erro por vez. Alternativa rápida só p/ doc/infra: `--skip-specs`.

## 2026-06-12 — v4 é a única versão: decidir e arquivar, nunca perguntar sobre o antigo
Perguntei ao Mestre como tratar os testes da UI antiga ao reestruturar o `main_window` — não devia. A regra já estava dada: a **v4 é a única versão considerada**; tudo de versão anterior do design (v2/v3, componentes/mockups/docs) se **arquiva** em `_descarte/` (sem impacto) ou se **refatora pra v4** (com impacto), sempre **sem deixar menções/rastros**, e **na dúvida arquiva** — sem usar AskUserQuestion.
- **Distinguir** "versão do design" (v2/v3 do painel = eliminar) de versionamento técnico legítimo que permanece: "PRD v2.3", "schema v2" do settings, dados de teste `b"v2"`. Estes NÃO são o design antigo e ficam.
- **Feito nesta sessão:** componentes UI v2 → `_descarte/ui_v2/`; mockups v2/v3 → `_descarte/mockups_antigos/`; docs antigos (CONTEXTO/CORRECOES_MOCKUP/STATUS) → `_descarte/docs_antigos/`; PLAN/HANDOFF/CLAUDE/spec/testes limpos.

## 2026-06-12 — QSS como template tokenizado (sem cor hex literal)
O `style.qss` é um **template** com placeholders `${TOKEN}` interpolados por `theme.render_qss()` (`string.Template`); nenhuma cor hexadecimal mora no `.qss` — todas vêm de `theme.py`. Armadilha: `string.Template` trata QUALQUER `$nome` como placeholder, inclusive dentro de comentário `/* */` — não escrever `${...}` em comentário (quebra com `KeyError`). "Verde" = comparar com o baseline (mypy caiu de 15→2 ao arquivar a UI v2), não fixar número absoluto.

## 2026-06-07 — Não inferir direção a partir de arquivo de exemplo
O preset `MAZAK_VTC530.json` tem `global_rules`/`verifications` por ser exemplo antigo. Isso NÃO reflete o sistema definido no plano: verificações automáticas e regras de perfil foram **retiradas do escopo**. A biblioteca é só código + descrição editável (operador monta a troca manualmente, origem→destino). Antes de propor conteúdo de perfil/biblioteca, conferir a direção no `PLAN.md` — não copiar do exemplo. Quando algo antigo não reflete mais o plano, descartar e marcar "como fica na nova atualização" no próprio plano, para o próximo agente não reler nem perguntar.

## 2026-06-07 — Biblioteca tem `replace` vazio de propósito (NÃO preencher)
A biblioteca (`data/library.json` e `data_default/library.json`, 89 códigos) usa schema `find`=código, `replace`=**vazio**, `label`=descrição, `tags`=categoria. O `replace` vazio é **intencional**: a biblioteca é um **dicionário de códigos** (código + significado), não uma lista de trocas prontas; o destino quem escolhe é o operador, na tela de montar edição.
- **Risco transitório:** enquanto o Compositor não for reescrito (Próximo passo 1), a tela antiga espera um par "de → para" e pode tratar um código da biblioteca como "trocar por nada" (apagar). Até a reescrita, não usar os códigos da biblioteca direto na tela antiga.
- **NÃO "consertar" preenchendo o `replace`** — isso volta ao modelo de pares prontos, que foi **descartado**. A correção certa é a tela nova com **dois campos** (código que sai / código que entra).
- **3 perfis iniciais:** `MAQ01`/`MAQ02`/`MAQ03` (só esses; sem regras nem verificações). Exemplo `MAZAK_VTC530.json` removido (git preserva).

## 2026-06-07 — Design é contrato: protótipo HTML antes do código (Regra de Ouro)
Causa raiz das entregas que saíam visualmente diferentes do proposto: o design era improvisado durante a programação. Decisão do Mestre: **separar a decisão visual da construção**. Fase 1 = protótipo HTML completo e interativo (TODAS as telas e popups do inventário), offline, aprovado pelo Mestre ("é esse") — vira o **contrato visual congelado**. Só depois: Fase 2 = app nativo (PySide6) reproduzindo o protótipo à risca, tela por tela com conferência lado a lado; Fase 3 = ligar backend sem tocar no layout aprovado.
- **Regra prática:** nenhuma tela/popup nasce no código sem antes existir e estar aprovada no protótipo. Mudança visual = primeiro o protótipo + nova aprovação, depois o código.
- **Tecnologia:** protótipo em HTML/CSS/JS; produção em PySide6 nativo (o HTML NÃO roda dentro do app — é só referência). Mantém EXE pequeno, sem navegador embutido.
- Registrado no topo do `PLAN.md` (Regra de Ouro + Reestruturação em 3 fases). Próximos passos 1–6 → Fase 2; 4/7/8/9 + Mudanças C/D → Fase 3.

## 2026-06-07 — Auditoria de terceiro também erra: verificar cada afirmação no código real
Uma auditoria do "sênior" (`auditoria_plano.md`) apontou 3 "erros críticos"; só 1 era real. Conferindo arquivo por arquivo: **CRLF no `publisher.py`** = alarme falso (ele é **byte-exato**, `read_bytes`/`_write_bytes_atomic`, não usa `read_text`/`write_text`); **`scope-select` faltando** = alarme falso (não existe no mockup v2, 0 ocorrências); **`verifier.py` não existe** = errado (existe). Real mesmo: só `data_default/` fora do `datas` do `.spec`. As classes de overlay citadas (`diff-line`/`summary-grid`/…) eram fictícias — as reais são `.run`/`.res`/`.confirm`/`.saved`.
- **Regra prática:** antes de agir sobre qualquer auditoria/relatório externo, validar cada item lendo o código real (nome de função > número de linha, que sofre drift). Registrar o veredito por escrito no `PLAN.md` ("Resposta à auditoria") para não reabrir a discussão.

## 2026-06-07 — Protótipo em `mockups/`: caminho relativo de `@font-face` é armadilha
Ao tornar o protótipo offline, o `@font-face` com `src:url("assets/fonts/...ttf")` **não** resolve a partir da raiz do projeto — resolve a partir da pasta do HTML (`mockups/`), ou seja procura `mockups/assets/fonts/`, que não existe. Resultado: todas as fontes caem no fallback (Segoe UI/Consolas) e o próprio critério de aprovação da FASE 1 ("abrir sem internet e ver IBM Plex") **falha silenciosamente**. Correção: copiar os `.ttf` também para `mockups/assets/fonts/` (ou usar `../flownc/assets/fonts/`); os canônicos ficam em `flownc/assets/fonts/` (insumo do EXE, Passo 7d). Pesos realmente usados no CSS: Sans 400/600/700 + Mono 500/600/700 (Sans nunca usa 500).
- **Regra prática:** caminho relativo em HTML é relativo ao arquivo, não ao repo. Ao prototipar offline, conferir que os assets existem a partir da pasta do HTML.
- **Achado de medição:** contar com grep engana — os 40 `drop` do protótipo eram todos de dropdown (`drop-btn`/`drop-list`/`dropdown`), nenhum de arrastar-soltar. Sempre desambiguar o que o número representa antes de concluir "existe".

## 2026-06-07 — Fonte dos `.ttf` IBM Plex: Google Fonts só tem variável; usar `IBM/plex`
Ao baixar as fontes para offline: o repo `google/fonts` em `ofl/ibmplexsans/` só tem a **fonte variável** `IBMPlexSans[wdth,wght].ttf` (+ italic) — **sem instâncias estáticas**. Já `ofl/ibmplexmono/` ainda tem os estáticos. Para os estáticos do **Sans**, usar o repo `IBM/plex`: `packages/plex-sans/fonts/complete/ttf/IBMPlexSans-{Regular,SemiBold,Bold}.ttf` (raw em `github.com/IBM/plex/raw/master/...`). Pesos realmente usados no CSS do protótipo: **Sans 400/600/700 · Mono 500/600/700** (Sans não usa 500; Mono não usa 400).
- **Regra prática:** `github.com/<repo>/raw/master/<path>` funciona bem; jsDelivr `gh` às vezes dá 403/404. Validar cada download pelo cabeçalho TrueType (`00 01 00 00`) e tamanho > 20 KB, não só pelo HTTP 200.
- **Verificação sem navegador no Windows:** o Control_Chrome MCP é Mac-only (usa AppleScript) → não roda aqui. Alternativa que funcionou: `node --check` no `<script>` extraído + harness **jsdom** carregando o HTML real e exercitando as funções (28/28). jsdom não renderiza fonte de verdade — render visual fica para conferência humana.

## 2026-06-08 (sessão 6) — Catálogo Técnico DESCARTADO; mockup é iterativo
O Mestre reavaliou ao ver o protótipo e **descartou o Catálogo Técnico** (Passo 11 / modelo LIGADO): volta ao modelo **biblioteca simples código + descrição** (`data/library.json` é a fonte; sem catálogo-mestre nem `active_catalog`). A lição anterior (2026-06-08 "Feature ligada…") fica **histórica**. O **Passo 12** (dropdowns só-código + descrição no hover) foi **mantido** e aprovado.
- **Regra prática:** decisão tomada no papel (PLAN) pode cair quando vira pixel. O valor da FASE 1 é exatamente esse — o Mestre vê e corta o que não serve **antes** de virar código. Não tratar o PLAN como imutável durante o refino do protótipo; anotar a reversão no PLAN (decisão supersede) e seguir.
- **Refino de espaço:** seção de Programas é o ponto principal → ganhar área tirando o que rouba linha (banner virou nota inline no cabeçalho; listas auxiliares com altura máx + scroll). Ações de remover (✕) em TODA lista (edições montadas, "em edição", programas).

## 2026-06-08 — Feature "ligada" ≠ reescrever o core: usar a fonte existente como cache
Ao adicionar o **Catálogo Técnico** como fonte-mestre dos códigos (decisão do Mestre "LIGADO"), o caminho de menor risco NÃO é trocar o que o Compositor/Editor consomem: é manter `data/library.json` como **cache gerado** (achatamento do catálogo ativo, mesmo schema `find`/`replace`/`label`/`tags`). Assim `load_library`/`set_library` e os testes existentes ficam intactos — muda só a **origem** dos dados, não a assinatura. O catálogo guarda o rico (categorias, exemplo, observação, exemplos livres); o cache é o achatado.
- **Regra prática:** quando uma feature nova vira "fonte" de algo já consumido, prefira adaptar a fonte para o formato atual (cache/adaptador) a reescrever os consumidores. Confirma o `replace=""` (destino é do operador).
- **UI:** descrição do código **não** vai inline no input (polui) — só no `title`/tooltip (hover). Isso muda o contrato visual do mockup (Compositor mostra descrição inline) → reaprovar no protótipo antes de codar.

## 2026-06-09 (sessão 9) — Aplicar paleta em mockup por tokens: trocar valor, não nome
O mockup é 100% por tokens no `:root` ("zero cor solta"). Para aplicar a paleta "Precisão Laranja", o caminho de menor risco é **manter os nomes dos tokens e trocar só os valores** — recolore as ~900 linhas de CSS de uma vez, consistente. Cuidado com **tokens sobrecarregados** (um nome usado em papéis que a nova paleta separa): `--color-bg-base` servia painel + input + botão de header; `--color-interactive` (azul) servia botão relevante + realce + foco. Resolver com poucos overrides estruturais (painel L/R, header slate, CTA laranja) em vez de reescrever tudo.
- **Regra de ouro da paleta:** laranja `#E85D04` é **exclusivo da única ação executável por tela** (Executar Lote); nunca decoração. O resto da hierarquia é slate (nível 2) / cinza (auxiliar) / outline.
- **Armadilha:** botão slate sobre header slate **some**. Usar um slate mais claro (`#3A4F63`) enquanto o botão mora no header; quando migrar para painel claro, volta ao slate padrão.
- **Fonte da verdade de cor:** `docs/PALETA_PRECISAO_LARANJA.md`.

## 2026-06-09 (sessão 9) — Decisão abstrata cai quando vira pixel; doc supersede
No Q&A o Mestre escolheu "🗑 exclui / ✕ só fecha"; ao ver na tela, aprovou o **botão ✕** da lista de programas como padrão único de exclusão (nas 3 seções) — revertendo a escolha anterior. Mesmo padrão da lição da FASE 1: a aprovação **no componente em tela** vence a decisão no papel.
- **Regra prática:** quando uma decisão é superada, **atualizar o documento fonte da verdade na hora** (anotar "substitui X") para o próximo agente não reabrir. Aqui: `docs/CORRECOES_MOCKUP.md` item 5 + seção de decisões.
- **Polimento ≠ redesign:** o que mais transmite "fofo/infantil" é o **arredondamento excessivo (pílulas)**, o **brilho glossy** e **emojis coloridos decorativos** — reduzir esses três (raios menores, sombras sóbrias, glifos neutros) profissionaliza sem tocar em layout/fluxo/contraste.

## 2026-06-10 (sessão 10) — Protótipo precisa REAGIR: estado vivo + feedback, não só telas
Após implementar os 17 itens, o Mestre revisou clicando e cobrou comportamento, não aparência: "ao selecionar, tem que tomar cor e os números subirem". Lições da rodada de revisão:
- **Contadores/estados orientados a dados e ao vivo:** marcar um programa deve mudar cor da linha + "Programas"/"Alterações"/escopo dos cards + nota "X de Y marcados" + travar "Executar" se 0 marcados. Guardar valor fixo no card (`prog` no add) quebra isso — calcular ao vivo (`selectedCount()` no `renderSummary`).
- **Alvo de clique generoso:** selecionar pela **linha inteira** (delegação no `#files`), não só no quadradinho. Quadrado desmarcado **precisa de borda** (branco sobre card branco some).
- **Feedback visível (toast)** em cada ação simulada — o Mestre não-técnico precisa ver que "funcionou".
- **Não deixar clique morto:** todo botão faz algo (Biblioteca de Códigos não abria nada; "+ Adicionar programa(s)" só com lista vazia). Modal: abrir limpo+focado, fechar por ✕/Esc/fundo, anti-duplicado.
- **Agrupar por tema, sem redundância:** controles de "configuração" (seletor ativo + salvar + adicionar código) moram no **bloco Configurações**, não no header; seletor ao lado do título dispensa rótulo "Config." repetido. Rótulo solto em cima de **um só** controle numa fileira desalinha.

## 2026-06-11 (sessão refino v4) — Escopo enxuto: não disparar workflow/pesquisa extensa sem o Mestre pedir
O Mestre pediu "resolver as pontas soltas, uma pergunta de cada vez". Em vez disso, disparei um workflow multi-agente (62 agentes, ~1,2M tokens) para mapear TODAS as pendências — estourou o limite de sessão e o Mestre cortou ("não autorizei isso").
- **Regra prática:** trazer só o que foi explicitamente mencionado/pedido; **uma pergunta por vez**, com recomendação em 1º lugar. Não escalar para fan-out/Workflow sem autorização explícita — Ultracode/Workflow **não** é o default deste projeto.
- **Processo de plano:** o pipeline `/plan-*` opera no `PLAN.md` (raiz). Quando o detalhamento vive numa change OpenSpec, definir o **PLAN.md como fonte de verdade** e regenerar o `tasks.md` a partir dele (mantê-los em sincronia).
- **Arquivar change não-implementada polui specs:** usar `openspec archive --skip-specs` guarda o histórico **sem** consolidar os deltas nos specs base (ou descartar a pasta). Foi a escolha do Mestre para a change v2 `redesign-fase2-fidelidade-visual`.
- **Achado:** a "Fase 2" já tinha sido codada uma vez contra o v2 (commit `f28fdb8`) apesar do HANDOFF dizer que não havia começado — sempre conferir o git, não só o HANDOFF. Decisão do Mestre: refazer a UI do zero pro v4, preservando o `core/`.

## 2026-06-12 — Glifos unicode na UI: a fonte empacotada decide, não o sistema
Sintoma: botões "✕"/"✎" e ícones do rail viravam quadradinho ou sumiam no EXE do Mestre.
Causa dupla: (1) a IBM Plex empacotada NÃO tem dingbats/formas (✕ ✎ ⧉ ▦ ▾ ● ⚠ emojis) e o
fallback por glifo do Qt não salvou; (2) o padding global de QPushButton (16px por lado)
esmagava o texto em botões de 32px — botão "vazio".
Regra daqui pra frente: ícone na UI = desenhado via QPainter (`ui/icons.py`) ou caractere
latin-1 comprovado (× ✓ → ↻ ↺). Nunca confiar em dingbat/emoji em texto de widget.
Diagnóstico rápido: QRawFont.supportsCharacter(ord(ch)) com a fonte real carregada.

## 2026-06-15 — Commitar "só estes arquivos": o índice pode já ter coisa staged
Pedi pra commitar 3 docs; o commit saiu com **20 arquivos**. Causa: o índice do git **já tinha ~17 arquivos staged de antes** da sessão; meu `git add <3>` só somou ao que já estava lá, e `git commit` levou tudo. Não foi hook (não há hooks ativos). Correção que funcionou: `git reset --soft HEAD~1` (desfaz o commit sem perder nada) → `git reset` (limpa o stage) → `git add <só os 3>` → `git commit`. Os outros 17 voltaram intactos ao working tree.
- **Regra prática:** antes de "commitar só X", rodar `git status` e conferir o que já está staged; ou usar **commit com escopo de caminho** `git commit -- <arquivos>` (ignora o resto do índice), ou `git reset` antes de adicionar. Nunca assumir índice limpo.
- **PowerShell + git commit multilinha:** `git commit -m @'...'@` (here-string) **quebra** — o git recebe as linhas como pathspecs e falha. Usar **`git commit -F <arquivo>`** com a mensagem escrita num arquivo (ou `-m` de uma linha só, sem aspas internas).

## 2026-06-17 — Mockup novo NÃO se constrói "de cabeça": puxar tudo do contrato
Ao reconstruir o mockup, supus logo (texto "FlowNC" + símbolo azul), cores ad-hoc, emojis coloridos (🗑💾📑🕘🔍…) e um Editor 2D sem a faixa de arquivos. O Mestre rejeitou item por item. Causa: inventei elementos em vez de copiar do **contrato** `mockups/painel_final_aprovado.html`.
- **Regra prática:** todo elemento visual (logo, cores, ícones, layout de tela) deve ser **extraído do contrato** antes de escrever, não suposto. Logo = `flownc/assets/logo/logo_flownc.png` (não recriar). Azul de marca = `#3b82f6` (só na logo). Botões = azul-ardósia `#2B3A4A`. Salvar = verde `#2D6B2D`.
- **Sem emoji colorido no sistema.** O contrato usa só glifos monocromáticos: ✎ editar · ⧉ duplicar · ✕ excluir/remover · ↶ ↷ · ▾ · ⚠ (aviso). Ícones reais do app = QPainter (não dá pra reproduzir em HTML — usar texto no mockup, nunca emoji).
- **Antes de aplicar uma change antiga, sincronizar os artefatos (tasks/spec) com a fonte de verdade mais recente** (`docs/GUIA-INTERACOES.md`): a change `mockup-redesign-lote` (2026-06-16) estava defasada da GUIA v1.8.0 (2026-06-17) e teria gerado o mockup errado.

## 2026-06-19 — Cor de ação laranja: branco NÃO passa no contraste; usar texto escuro
Ao auditar o design system, a cor de ação (laranja) com **texto branco** reprovava no contraste (≈3.3:1; mínimo AA = 4.5:1) em botão, item ativo e check — afetava CTA "Publicar", abas e seleção. Tentar escurecer o laranja o descaracterizaria (afastaria da logo).
- **Regra:** manter o laranja **vibrante da marca** como ação e inverter o texto/ícone para **quase-preto quente** (`--on-accent #21130A`), que dá ≥4.9:1. Branco sobre laranja saturado quase nunca passa AA — é padrão ruim. Vale também p/ vermelho/erro em tema escuro (fill claro → texto escuro `--on-err`).
- **Token de "texto sobre cor" é obrigatório** (`--on-accent/--on-sec/--on-err`): nunca espalhar `color:#fff` literal sobre fundo de estado/ação — quebra a paridade entre temas quando a cor muda.

## 2026-06-23 (sessão revisão mockup WSD v2.0) — Construir o mockup-contrato a partir do DS + app real, e conferir o shell de layout
O build anterior do `FlowNC_painel_final_aprovado.html` tinha erros concretos que o Mestre listou: **sem cabeçalho**, **logo em texto** (proibido — a marca só sai do ativo `logo_flownc.png`), **menu fora do Design System**, campos de código como `input` simples (o app usa `CodeCombo` editável com salvos), **blocos espremidos** sem divisão, e a **barra de resumo montada como coluna** (era filha flex-row de `.app`) em vez de rodapé. Reescrevi puxando header/menu/logo do `design-system.html` e o padrão de dropdown do `code_combo.py`.
- **Regra prática:** todo elemento do mockup (cabeçalho, menu, logo, componentes) vem do **Design System canônico** e do **app real** — nunca suposto. Logo = ativo de imagem, jamais texto recriado. Antes de fechar, conferir o **shell de layout**: rodapé fixo precisa estar dentro da coluna de conteúdo (`flex-direction:column`), não como item de uma linha flex — senão vira faixa vertical.
- **Funções estabelecidas não somem no redesenho:** dropdowns de código salvos + "Salvar modelo/configuração" já existiam e são imprescindíveis — restaurados. Avaliar app real + versões anteriores antes de cortar.
- **Dupla função do painel direito** (decisão do Mestre): mesmo painel, dois modos exclusivos — Editar G-code (lápis) e Importar pasta lembrada ("Adicionar pasta"). Ao aprovar, atualizar decisões 4 e 6 do canônico.

## 2026-06-19 — Design system "de fato" não tem token órfão nem valor "no olho"
A auditoria achou tokens declarados e nunca usados (`--sp-2`, `--surface-2`, `--code-bg`), raios/sombras escritos à mão (`999px`, `0 12px 32px…`) apesar de existir `--radius-pill`/`--shadow`, e `surface = surface-2` no tema claro (camada sem efeito). Um catálogo que prega "tudo nasce de token" mas se contradiz perde autoridade.
- **Regra:** todo token declarado deve aparecer no catálogo E ser consumido por `var()`; nenhum literal onde há token equivalente; elevação/camada precisa funcionar **igual nos dois temas** (se `surface-2` = `surface` num tema, não é camada). Glifos unicode (✓ ⌄ ▶) como "ícone" contradizem a própria regra "sem glifos decorativos" → precisa de um sistema de ícones de verdade (Etapa 2).

## 2026-06-24 — Fonte única do desenho: um mockup, um nome, sem fontes concorrentes
Acumularam-se VÁRIOS artefatos disputando o papel de "contrato visual": `docs/_canonico/FlowNC_painel_final_aprovado.html` (21/06), `docs/operacional/refino-painel/mockup-refinado.html` (24/06, o aprovado) e mockups antigos soltos (`painel_nova_proposta.html`); além disso o `PLAN.md`/glossário diziam "DS vence" enquanto o doc canônico se chamava "contrato visual" — três autoridades para a mesma coisa. `CLAUDE.md` ainda citava `mockups/painel_final_aprovado.html` (nome sem o prefixo `FlowNC_`, que nem existe). Resultado: ambiguidade que permite implementar coisas diferentes do aprovado.
- **Regra prática:** existe **um só** arquivo-contrato (o mockup refinado/aprovado, nome único `docs/_canonico/FlowNC_painel_final_aprovado.html`); o `design-system.html` é a **fonte dos tokens alinhada a ele**; o `PAINEL-LOTE-WSD-v2.md` é **espelho descritivo**. Onde divergir, **o mockup vence**. Tudo o mais (mockups antigos) vai para `_descarte/` e não se consulta.
- **No PLAN.md/docs:** nunca deixar duas frases dando autoridade visual a artefatos diferentes; uma frase-armadilha clássica é "aguarda apply para construir o mockup" sobrevivendo depois do mockup pronto — marcar SUPERADO.
- **Plano de saneamento:** `docs/operacional/refino-painel/PLANO-REALINHAR-DOC-PAINEL.md` (promover mockup → alinhar DS → realinhar canônico → varrer referências → bloco "fonte única" no topo dos contratos).

## 2026-06-25 — Pasta canônica renumerada por importância (mockup = principal)
Numa limpa de documentação, os contratos em `docs/_canonico/` ganharam prefixo numérico por importância e foram movidos pra lá. Mapa: `00-LEIA-ME.md` · **`01-PAINEL-CONTRATO-VISUAL.html`** (era `mockups/FlowNC_painel_final_aprovado.html` — o mockup, contrato principal) · `02-CONTEXTO-FLOWNC.md` · `03-DESIGN-SYSTEM.html` (era `design-system.html`) · `04-DESIGN-SYSTEM.md` · `05-MAPA-ELEMENTOS.md` · `06-PRD.md` · `07-ARQUITETURA.md` · `08-DECISOES.md` · `09-GUIA-INTERACOES.md`.
- **Por que:** o mockup era um `.html` solto em `mockups/` sendo o contrato principal; numerar deixa a ordem de leitura/autoridade óbvia no próprio nome.
- **Feito junto:** `02-CONTEXTO-FLOWNC.md` reescrito refletindo o mockup como contrato **final** (removidas as seções "em descoberta / WSD v2.0 / refino aprovado / gate" e refs a docs apagados na limpa); índices (`00-LEIA-ME`, `docs/README`) e docs ativos (CLAUDE/AGENTS/CONTRIBUTING/PLAN/HANDOFF/08-DECISOES/03-DESIGN-SYSTEM) com os nomes novos.
- **Refs mortas removidas dos vivos:** `MONETIZACAO.md`, `PAGINA-DE-VENDAS.md`, `PLANO-NOVA-PROPOSTA-PAINEL.md`, `guia-design-painel-industrial.md`, `PAINEL-LOTE-WSD-v2.md`, `refino-painel/*`, `PROPOSTA-REDESIGN-LOTE.md`, `DS-PENDENCIAS.md`.

## 2026-06-25 (sessão port painel / FASE 2) — Sincronização de especificações do OpenSpec requer cabeçalho exato

Durante o arquivamento da change `config-edicao-multitipo`, o comando `openspec archive` abortou com erro pois o cabeçalho no arquivo delta spec (`### Requirement: Salvar configuração com nome a partir da aba ativa`) não existia idêntico na especificação principal (`### Requirement: Salvar configuração com nome (acesso rápido)`).
- **Regra prática:** no OpenSpec, os cabeçalhos de requisitos marcados sob `## MODIFIED Requirements` nas delta specs devem ter grafia **exatamente idêntica** aos correspondentes no arquivo de especificação principal (`spec.md`) para que o parser consiga localizá-los e aplicar o diff de sincronização.

