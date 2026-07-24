# Crítica de Workflow e Design — Explorador + Área de Trabalho
### Experimento `01-MOCKUP-EXPLORER.html` · análise contra os princípios (§10), os 5 pilares de UX (§11) e a intenção do Mestre ("o operador não precisar de mais nada, e gostar de estar aqui")

**Data:** 10/07/2026 · **Autor:** análise crítica da própria construção, sem complacência.
Legenda: 🔴 problema conceitual (decidir antes de portar ao app) · 🟡 melhoria forte (vale entrar no mockup) · 🟢 ideia/futuro (registrar, não travar).

---

## A — Críticas ao WORKFLOW

### 🔴 A1. O agrupamento por ponto zero é *intenção* ou *fato*? (a crítica mais importante)
Hoje o mockup mistura os dois. Quando o programa é **enviado pelo Explorador** para o grupo G55, ele aparece em G55 **sem nenhuma edição planejada** — se o operador clicar Executar, **nada muda no arquivo**: o G-code continua G54. Quando ele troca o ponto zero pelo painel Setup, aí sim nasce um chip `G54→G55`. Ou seja: **o mesmo gesto (pôr o programa em G55) ora gera edição, ora não** — e a lista "mente" sobre o estado do arquivo até a execução.

Isso fere de frente **"Uma verdade por número"** e **"Nome do botão = efeito do botão"** (§10). O operador de chão de fábrica vai confiar no grupo visual — e mandar para a máquina um programa com o ponto zero errado. É exatamente o tipo de erro que o FlowNC existe para eliminar.

**Recomendação (decisão de produto, precisa do Mestre):** definir que **grupo = destino declarado**. O programa pertence ao grupo, e na Conferência/Execução o sistema **gera automaticamente** a troca "ponto zero encontrado no arquivo → ponto zero do grupo" e mostra isso no relatório ("O2500: G54 encontrado → será G55"). Aí o gesto de arrastar/enviar tem sempre o mesmo significado, e a verdade aparece no Conferir — coerente com o motor real (varredura antes de gravar). O chip explícito `G54→G55` deixa de ser necessário para ponto zero.

### 🔴 A2. Duas seleções que não conversam = retrabalho imediato
O operador marca 10 programas no Explorador, envia… e eles chegam **desmarcados** na Área de Trabalho. Para configurar o setup, precisa marcar os mesmos 10 de novo. É fricção no exato momento em que o fluxo deveria ser contínuo (Pilar 2 — Eficiência).
**Recomendação:** programas recém-enviados chegam **já marcados** (a intenção "trabalhar nestes" acabou de ser declarada) e com o pulso laranja de chegada. A gaveta de Configuração pode até abrir sozinha na primeira chegada.

### 🔴 A3. Seleção fantasma entre pastas no "Preparar lote"
A seleção é global, mas invisível: marco 3 na pasta FUROS, navego para CAVIDADES, o contador segue "3 selecionados" — só que não vejo *quem*. Preparar peças com programas em mais de uma pasta é caso real; hoje o mockup nem limpa, nem mostra.
**Recomendação:** manter seleção multi-pasta (o caso real merece), mas com **visibilidade**: o contador vira um botão "3 selecionados ▾" que abre a listinha (com pasta de origem e ✕ para remover). Alternativa mais simples e previsível: limpar seleção ao trocar de pasta. Decidir na homologação.

### 🔴 A4. Três caminhos para a mesma decisão de ponto zero
Dá para definir ponto zero (1) no envio do Explorador, (2) arrastando entre grupos, (3) no bloco do Setup. Três mecanismos para uma decisão viola **"Um caminho, uma lista"** — e cria a chance de intenções contraditórias (enviou como G55, depois no Setup marca G54 e nasce um chip contrário ao grupo).
**Recomendação:** com A1 resolvido (grupo = única verdade do ponto zero), o bloco "Ponto Zero" do Setup deixa de criar chip e passa a ser só um **atalho para mover de grupo** (mesmo efeito do drag). Envio, drag e Setup viram três *gestos* para o **mesmo e único** mecanismo — aí sim os três podem existir.

### 🔴 A5. Dois regimes de gravação convivendo sem aviso
O **Editor rápido** do Explorador salva direto (no app real: grava no disco na hora). A **Área de Trabalho** tem o ritual Conferir → Publicar. O operador pode acreditar que "tudo no FlowNC passa pela conferência" — e não passa. Além disso, tecnicamente o mockup tem **dois controles de rascunho separados** (Editor rápido × Editor 2D do Lote) para o mesmo arquivo — no port real isso precisa ser **um único modelo de estado**, senão nasce o bug clássico de "salvei ali, revirou aqui".
**Recomendação:** (a) deixar o regime explícito no próprio painel ("Salvar grava imediatamente" — o side-panel antigo já dizia isso; o Editor rápido deve herdar a frase); (b) no port, unificar rascunho/dirty por arquivo, independente de qual editor abriu.

### 🟡 A6. O ciclo não tem fim declarado
O dia do operador termina com "programas na máquina". Depois do Executar, a Área de Trabalho fica cheia de programas com ✓ — e daí? Não há gesto de fechamento ("limpar concluídos", "voltar ao Explorador", futuramente "enviar para a pasta da máquina/pendrive/DNC"). Para "viciar", o fluxo precisa dar a sensação de ciclo completo — inclusive é onde nasce a métrica de alívio (§8).
**Recomendação:** após execução bem-sucedida, oferecer no relatório: "Limpar concluídos da área" + "Voltar ao Explorador". Registrar "copiar para pasta de destino" como candidata natural de próxima versão (casa com a ideia futura do Sequenciador).

### 🟡 A7. Calculadora e Tabelas presas ao Explorador
O momento de *maior* necessidade da calculadora é preenchendo **RPM no Setup** — que fica na outra tela, onde o trilho não oferece a calculadora. As ferramentas de apoio devem seguir o operador (Pilar 2: "funções complementares perto do momento de uso").
**Recomendação:** os 3 utilitários (Editor rápido, Calculadora, Tabelas) disponíveis no trilho das **duas** telas. Toque fino: um botãozinho 🖩 dentro do campo RPM que abre a calculadora e devolve o resultado para o campo.

### 🟡 A8. O Setup não mostra o que vai gerar antes do clique
"Adicionar ao setup dos selecionados" cria chips — mas o operador só descobre *o quê* depois. Pilar 1 (Clareza): comunicar o que será afetado **antes** de executar.
**Recomendação:** uma linha viva acima do CTA: *"Vai criar 3 edições em 2 programas: T→T05 · S→S3000 · M08 no início"*. Barato, e transforma o painel num "contrato" legível da intenção — reforça a mágica do humanizado.

### 🟡 A9. "Replicar no grupo" age sem dizer o alcance
O doc original já pedia cuidado com ações de grupo. O undo de 5s ajuda, mas o operador não vê **quantos** programas serão atingidos antes de clicar (podem ser 30).
**Recomendação:** o link mostrar o alcance no próprio rótulo: "Replicar no grupo (14)". Com número visível + undo, dispensa modal de confirmação.

### 🟡 A10. A troca de tela no envio é abrupta e as telas são parecidas
Enviar → a tela vira Área de Trabalho num piscar. Duas telas com listas de programas quase iguais = "onde eu estou?" (risco alto para não-técnico).
**Recomendação:** além dos enviados chegarem marcados/pulsando (A2), diferenciar a identidade visual das telas — por exemplo, o cabeçalho de grupos (wo-head) só existe na Área, e a Área pode ganhar uma faixa-título com ícone e cor próprios. Avaliar também uma transição suave (respeitando reduced-motion).

---

## B — Críticas ao DESIGN

### 🔴 B1. O Explorador ainda é genérico demais — o "CNC" está escondido
A promessa é "explorador feito para CNC", mas a lista mostra Nome/Tipo/Modificado/Tamanho — **igual ao Windows Explorer** (e a coluna Tipo repetindo "Programa CNC" é ruído puro). O que faria o operador **preferir** o FlowNC ao Explorer é a lista contar o que o Windows não conta: **ponto zero detectado no arquivo, ferramentas usadas (T), rotação máxima, nº de linhas** — os metadados que hoje ele só descobre abrindo o Bloco de Notas.
**Recomendação:** trocar a coluna "Tipo" por uma coluna de **insights CNC** (badges: `G54` · `T01 T05` · `S2500`), extraídos por varredura leve. É a alma do produto aplicada à navegação — e o maior gatilho de "vício" disponível. *(No mockup dá para simular com os dados fictícios.)*

### 🟡 B2. Trilho só com ícones enterra as ferramentas novas
Decisão antiga do projeto deixou o trilho icon-only (rótulo no title). Para funções conhecidas (Editor) ok; para **novidades** (Calculadora, Tabelas), um operador não-técnico pode nunca descobrir. O CSS até já tem o rótulo pronto (`.dt-lbl`, hoje display:none).
**Recomendação:** reativar o rótulo curto sob o ícone no trilho (72px comporta "Editor / Calc. / Tabelas") ou incluir os utilitários no modo guiado existente. Descoberta > minimalismo aqui.

### 🟡 B3. Quatro gavetas, quatro larguras
Editor 2D (35vw), side-panel (50vw), gaveta do Explorador (44vw), Configuração (36vw). Cada uma nasceu num momento, mas o resultado é um painel direito que muda de tamanho conforme a função — inconsistência silenciosa (Pilar 3).
**Recomendação:** padronizar 2 larguras tokenizadas (ex.: `--drawer-md` para painéis de formulário, `--drawer-lg` para editores) e registrar no DS quando o experimento for aprovado.

### 🟡 B4. O cabeçalho de grupo trabalha pouco
`G54 · 2 programas` está correto, mas o doc original previa mais: **import rápido por grupo** (📁+), e o grupo é o lugar natural de mostrar **estado agregado** ("2 programas · 5 edições · 1 aviso"). Também é o alvo ideal para "configurar o grupo inteiro" (abrir o Setup já com todos do grupo marcados).
**Recomendação:** enriquecer o wo-head com contadores de edições/avisos e um botão discreto "marcar grupo" — poderoso e barato.

### 🟡 B5. Executar ainda não entende grupos
O doc §7 manda o modal de confirmação permitir **escolher quais grupos** participam da execução (padrão: todos). O modal atual segue plano (todos os programas).
**Recomendação:** adicionar checkboxes por grupo no `#modal-confirm` na próxima rodada do mockup.

### 🟡 B6. Vocabulário dos dois formatos precisa do aval do Mestre
"Setup" | "4 funções" foram escolhas minhas. "Setup" é chão de fábrica e parece certo; "4 funções" é rótulo interno (o operador não conta funções). Candidatos: "Por código", "Manual", "Avançado".
**Recomendação:** decidir na homologação — é uma palavra, mas é a porta do painel.

### 🟡 B7. Risco de aperto em 1366×768 (o monitor real do público)
Gaveta de Configuração (36vw ≈ 490px) + trilho 72px deixam ~800px para a lista; com as colunas fixas do lote (Modificado 116 + Tamanho 76 + ações 176), o nome + chips espremem. O modo "4 funções" na gaveta estreita também deixa "Modelos salvos/Salvar modelo" apertados.
**Recomendação:** smoke test dedicado em 1366×768 antes da homologação final (o DS já tem tradição nisso — §4.5) e, se preciso, ocultar colunas Modificado/Tamanho quando a gaveta estiver aberta (o Editor 2D já faz isso).

### 🟢 B8. Recentes: programas ou pastas?
Hoje Recentes = últimos programas abertos. O hábito real inclui "volto sempre à mesma pasta". Favoritos cobre parte disso, mas exige gesto de favoritar (que ainda nem existe na UI — os favoritos são fixos no mockup!).
**Recomendação:** (a) incluir a ⭐ de favoritar/desfavoritar pasta (hoje falta o gesto); (b) considerar Recentes em dois blocos (pastas | programas) ou recentes só de pastas.

### 🟢 B9. Falta o "placar" que vicia
A métrica nº 1 do produto é alívio + tempo poupado (§8). Nada na interface devolve essa sensação. Um contador discreto no rodapé do Explorador — *"Hoje: 14 programas preparados · ~18 min poupados"* — cria o pequeno prazer diário que fideliza (e vira argumento de venda na renovação da assinatura).
**Recomendação:** registrar como candidata pós-aprovação; não custa quase nada no app real (os eventos já existem).

### 🟢 B10. Primeira execução real
O mockup nasce com pastas povoadas. No app, o Explorador vai precisar do momento "escolher a pasta raiz" (rede, permissões, pasta lembrada) e de entrar no **modo guiado** existente (hoje o tutorial cobre só o fluxo do Lote).
**Recomendação:** registrar para o plano de port; nada a fazer no mockup.

---

## DECISÕES DO MESTRE — rodada de análise item a item (11/07/2026)

| Item | Decisão |
|---|---|
| **B10** | ✅ **Raízes de trabalho definidas:** no primeiro uso o operador aponta as pastas raiz (quantas quiser, inclusive rede); o Explorador vive dentro delas. Modo guiado recomeça pelo Explorador (registro para o plano de port). |
| **B9** | ✅ **Placar só de fatos** ("Hoje: 14 programas preparados · 32 edições aplicadas") — contáveis, sem estimativa (respeita §10.1). Registrado para o app real (pós-aprovação), fora do mockup. |
| **B8** | ✅ **⭐ de favoritar pasta (gesto novo, obrigatório) + dois blocos de recentes:** "Pastas recentes" e "Programas recentes" (3 itens cada), Favoritos acima de tudo. |
| **B7** | ✅ **Compactação automática:** gaveta aberta em ≤1366px oculta colunas Modificado/Tamanho da lista (voltam ao fechar) — padrão do Editor 2D. Compromisso: smoke test dedicado em 1366×768 antes da homologação final. |
| **B6** | ✅ **Vocabulário: "Setup" \| "Por código"** — intenção humanizada × trabalho nos códigos crus. |
| **B5** | ✅ **Modal do Executar com checkboxes por grupo** (padrão: todos marcados), com contadores por grupo — conforme spec §7. |
| **B4** | ✅ **Cabeçalho de grupo ganha contadores agregados** ("2 programas · 5 edições · 1 aviso") **+ gesto de marcar o grupo inteiro**. Import rápido por grupo (📁+) registrado como opção pós-homologação. |
| **B3** | ✅ **2 tokens de largura de gaveta:** `--drawer-md` (~36vw, formulários/ferramentas: Configuração, Calculadora, Tabelas) e `--drawer-lg` (~44–50vw, editores: Editor rápido, Editar rápido, Importar). Editor 2D do Lote documentado como exceção (coreografia própria). Entram no DS na aprovação do experimento. |
| **B2** | ✅ **Rótulo curto permanente sob cada ícone do trilho** (Editor / Calc. / Tabelas / Configurar) — reverte conscientemente a decisão icon-only (Item 4 da auditoria de 06/07), pois o trilho passou de 2 para 5 funções e o público é não-técnico. |
| **B1** | ✅ **Coluna "Tipo" → coluna "Códigos"** com badges detectados no arquivo: ponto zero (G54) + ferramentas (T01 T05) + rotação (S2500), overflow `+N`. Multi-WCS aparece com ⚠ já na navegação. Motor = a mesma varredura leve do Conferir (só leitura). |
| **A10** | ✅ **Considerada resolvida pela A2** (chegada marcada + pulso + gaveta aberta). Revalidar na homologação; faixa de contexto/transição ficam como opções se houver desorientação. |
| **A9** | ✅ **Alcance no rótulo:** "Replicar no grupo (14)" — número sempre visível antes do clique; proteção final é o desfazer de 5s. Sem modal. |
| **A8** | ✅ **Linha viva de resumo amigável** acima do CTA do Setup ("Vai criar 3 edições em 2 programas: T→T05 · S→S3000 · M08 no início"), atualizada ao preencher; CTA mostra o número. |
| **A7** | ✅ **Utilitários nas duas telas + atalho no RPM.** Trilho idêntico (Editor rápido/Calculadora/Tabelas) no Explorador e na Área de Trabalho; campo RPM do Setup ganha botão de calculadora com "Usar no campo" devolvendo o resultado. |
| **A6** | ✅ **Relatório com saídas.** O relatório de execução bem-sucedida ganha "Limpar concluídos da área" + "Voltar ao Explorador". Nada automático. Destino físico (pasta da máquina/pendrive/DNC) fica para o Sequenciador (futuro). |
| **A5** | ✅ **Frase permanente + Desfazer no toast.** Subtítulo do Editor rápido diz sempre "Salvar grava direto no arquivo"; o toast de salvamento oferece "Desfazer" (aplica o §10.5 ao novo contexto). **Regra de engenharia (sem decisão):** no port, rascunho/dirty é um modelo único por arquivo, compartilhado entre Editor rápido e Editor 2D. |
| **A4** | ✅ **Resolvida em cascata pela A1** — enviar/arrastar/Setup viram três gestos do mesmo mecanismo (mover de grupo); o bloco Ponto Zero do Setup deixa de criar chip. |
| **A3** | ✅ **Carrinho com popover.** Seleção multi-pasta permanece válida; o contador da barra de preparação vira botão "N selecionados ▾" com popover listando nome + pasta de origem + ✕ para remover. Auditoria completa antes do envio. |
| **A2** | ✅ **Chegam marcados + pulso laranja + gaveta de Configuração já aberta no Setup.** Enviar declara "quero trabalhar nestes agora"; Esc fecha a gaveta para quem só quis agrupar. Seguro por construção ("seleção não comanda alteração", §10.6). |
| **A1** | ✅ **Grupo = destino declarado**, com 5 regras Fanuc (manual do projeto): (1) Conferência varre G54–G59 e G54.1 Px; (2) WCS único (mesmo repetido) → troca automática de todas as ocorrências, relatório "encontrado G54 (2×) → será G55"; (3) **dois WCS distintos no arquivo → aviso de conflito, nunca troca cega** (padrão do RPM múltiplo); (4) nenhum WCS → aviso "sem ponto zero declarado" + opção de inserir no bloco de inicialização; (5) G92/G10 L2 no arquivo → aviso de atenção (alteram offsets). Consequência: arrastar/enviar/Setup viram o mesmo mecanismo (resolve A4); o chip explícito G54→G55 deixa de existir para ponto zero. |

## C — Síntese

O esqueleto está certo e cumpre a intenção: o ciclo Explorador → preparar → agrupar → configurar → executar existe de ponta a ponta, com as ferramentas de apoio dentro de casa. As três fragilidades que **precisam de decisão antes de qualquer port** são conceituais, não visuais:

1. **A1 — o significado do grupo** (intenção declarada × edição explícita): é a decisão-mãe; arrasta A4 junto.
2. **A2/A3 — continuidade da seleção** entre as duas telas e entre pastas.
3. **A5 — um único modelo de rascunho/gravação** para os dois editores.

No design, a jogada de maior retorno é **B1 (colunas de insights CNC no Explorador)** — é o que transforma "um clone do Windows Explorer" no "explorador que entende de CNC", e é onde mora o vício que o Mestre pediu.

## D — Próxima rodada de mockup (com as 20 decisões tomadas em 11/07/2026)

Tudo decidido — nenhuma pendência aberta. Ordem sugerida de aplicação no `01-MOCKUP-EXPLORER.html`:

1. **A1/A4** — semântica "destino declarado": remover chip de ponto zero do Setup; badge de WCS detectado; Conferir/relatório mostrando "encontrado G54 → será G55"; conflitos multi-WCS/sem-WCS/G92 — **avançado**
2. **B1** — coluna "Códigos" no Explorador (badges G54 · T · S com ⚠ multi-WCS) — **avançado**
3. **A2/A10** — envio chega marcado + pulso + gaveta Setup aberta — **pequeno**
4. **A3** — carrinho "N selecionados ▾" com popover multi-pasta — **intermediário**
5. **A8/A9** — linha viva de resumo no Setup + "Replicar no grupo (N)" — **pequeno**
6. **B4/B5** — cabeçalho de grupo com contadores + marcar grupo; modal Executar por grupo — **intermediário**
7. **A5/A7** — frase+desfazer no Editor rápido; utilitários nas 2 telas + calculadora no campo RPM — **intermediário**
8. **B2/B6/B8** — rótulos no trilho; "Setup | Por código"; ⭐ favoritar + 2 blocos de recentes — **pequeno**
9. **A6 + B7** — relatório com saídas; compactação ≤1366px + smoke test 1366×768 — **intermediário**

Registrados para o app real (fora do mockup): A5-engenharia (rascunho único por arquivo), B3 (tokens `--drawer-md/lg` no DS), B9 (placar de fatos), B10 (raízes de trabalho + modo guiado do Explorador).
