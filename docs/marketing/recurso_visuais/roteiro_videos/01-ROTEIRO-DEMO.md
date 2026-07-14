# Roteiro de vídeo — Demo do FlowNC

Fonte: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (contrato visual — vence em qualquer divergência) + `docs/_canonico/09-GUIA-INTERACOES.md` v3.0.0 + `docs/_canonico/02-CONTEXTO-FLOWNC.md` (público/uso real). Simula um caso de oficina: uma pasta com **8 programas**, aplicando **3 alterações** e mostrando o **aviso âmbar** ("código não encontrado") em 2 programas antes da gravação atômica.

Uso: gravar a tela seguindo a ordem exata. Cada passo = 1 ação + o que aparece na tela (para narrador/legenda, marcado com "→").

---

## Contexto e objetivo do vídeo
Não é peça de vendas emocional — é **tutorial curto** de como o FlowNC funciona na prática, pra quem nunca usou. Substitui o placeholder da demo em `site/v3/d.html` (modal "Ver a demo").

- **Formato:** captura de tela do **app real** — o FlowNC (`FlowNC.exe`) rodando o contrato `01-PAINEL-CONTRATO-VISUAL.html`. **Não usar** cópia de demonstração (`site/v3/demo.html` descartada como fonte): a gravação tem que ser o app de verdade. Sem apresentador — só cursor + cliques + texto na tela.
- **Tom:** direto e funcional ("olha como se faz"), não institucional.
- **Duração-alvo:** < 3 min. O visitante entende o fluxo sem ler nada além do que já está na tela.
- **O que precisa ficar claro:** (1) importa a pasta **uma vez só**; (2) monta alterações (**Substituir / Remover**) que valem para **vários arquivos de uma vez**; (3) o app **avisa** quando um código não existe naquele programa (aviso âmbar, sem travar); (4) só grava quando o operador **confirma de forma deliberada** (barreira de execução).

---

## O que se demonstra (as 3 alterações)
1. **Substituir `T1` → `T2`** nos **8** programas (troca de ferramenta).
2. **Substituir `G54` → `G55`** nos **8** programas (troca de origem/offset de trabalho).
3. **Remover `M9`** em **3** programas (desliga refrigeração). Em **2 desses 3**, o código `M9` **não existe** → o FlowNC marca **aviso âmbar "M9 não encontrado"** (não bloqueia; é atenção, não erro). Isso mostra a variável real de oficina: a mesma edição aplicada a vários arquivos que nem sempre são idênticos.

> **Por que o aviso é âmbar e não vermelho:** no contrato, âmbar (`.aviso.warn` = `nao_encontrada`/`orfa`) é **atenção** e **não trava** o Executar. Vermelho (`.aviso.err` = `conflito`) é o único que bloqueia. Este roteiro usa só o âmbar — sem banner de bloqueio.

---

## Cenário
Pasta **`C:\CNC\FUROS\`** com 8 programas: `O2500.cnc`, `O2501.cnc`, `O2502.cnc`, `O2503.cnc`, `O2504.cnc`, `O2505.cnc`, `O2506.cnc`, `O2507.cnc`.
Entre eles, `O2501.cnc` e `O2502.cnc` **não contêm `M9`** (é onde nascem os 2 avisos).

---

## Passo a passo (cliques)

### 1. Abrir em "Edições em Lote"
1.1. No boot padrão o FlowNC **já abre nesta tela**. Se estiver em outra, clique em **"Edições em Lote"** na gaveta lateral (`.sbnav__item[data-sc="lote"]`) — item ativo fica com **fundo laranja**.
→ Layout em 3 faixas: **Editor de Lote** no topo, **Área de trabalho** (Explorer) ao centro, **Rodapé de resumo** na base. Com a área vazia, o corpo do editor fica atenuado (estado `await-import`).

### 2. Importar a pasta (uma vez só)
2.1. Na área vazia (`#empty-state`, "Nenhum programa na área de trabalho"), clique em **"Adicionar Programas ao Editor"** (ou no botão **"Adicionar programas"** na toolbar do cartão).
2.2. O **painel direito desliza da borda** (modo Importar, 160 ms) → clique em **"Trocar pasta…"** (`.imp-link`) e selecione `C:\CNC\FUROS\`.
2.3. A lista mostra os 8 programas com checkboxes (`#imp-list`) → clique em **"Selecionar visíveis"** (`#imp-selvis`).
2.4. Clique no botão inferior **"Adicionar à área de trabalho (8)"** (`#imp-add` — mostra a contagem real e só habilita com ≥1 marcado).
→ O painel fecha e o Explorer lista as 8 linhas (`O2500.cnc`…`O2507.cnc`), ainda **sem edições** (`.chip-none`, "—"). Rodapé: **8 programas na área · 0 com edição · 0 alterações · 0 avisos**.

### 3. Alteração 1 — Substituir `T1` → `T2` (todos os 8)
3.1. No cabeçalho da tabela, clique no checkbox mestre (`#chk-all`, tooltip **"Selecionar tudo"**).
→ As 8 linhas ficam marcadas (define o escopo da edição).
3.2. No Editor de Lote, confirme a aba **"Substituir"** ativa (laranja); se não, clique em **Substituir** (`#t-sub`).
3.3. Campo **De** (`#sub-from`): digite `T1`. Campo **Para** (`#sub-to`): digite `T2`. *(Ambos aceitam qualquer valor; o autocomplete CodeCombo `.cc` é opcional.)*
3.4. Clique em **"Adicionar edição aos arquivos"** (`#btn-add`).
→ As 8 linhas ganham um **chip laranja** `Substituir: T1 → T2`. O botão aplica e **desmarca** os arquivos. Rodapé: **8 com edição · 8 alterações · 0 avisos**.

### 4. Alteração 2 — Substituir `G54` → `G55` (todos os 8)
4.1. Clique de novo em **"Selecionar tudo"** (`#chk-all`) — marca os 8.
4.2. Aba ainda em **Substituir**. Campo **De**: `G54`. Campo **Para**: `G55`.
   *(Atalho opcional para mostrar reuso: em "Salvar modelo" já existe o modelo **"Offset G54→G55"** — dá pra selecioná-lo em vez de digitar, demonstrando a biblioteca de modelos.)*
4.3. Clique em **"Adicionar edição aos arquivos"** (`#btn-add`).
→ Cada linha agora tem **2 chips laranja** (`T1 → T2` e `G54 → G55`); quando não cabem, aparece o resumo `+N` (`.chip-more`). Rodapé: **8 com edição · 16 alterações · 0 avisos**.

### 5. Alteração 3 — Remover `M9` (só 3 programas) e os 2 avisos
5.1. Desmarque tudo e selecione **apenas** `O2500.cnc`, `O2501.cnc` e `O2502.cnc` (3 linhas).
5.2. Clique na aba **"Remover"** (`#t-rem`).
5.3. Campo **"Código a remover"** (`#rem-code`): digite `M9`. *(A dica "Regra" explica: token exato `M09` ou só o endereço `S` para remover `S2000`, `S1500`…)*
5.4. Clique em **"Adicionar edição aos arquivos"** (`#btn-add`).
→ Resultado misto, e é aqui que o app mostra a variável real:
   - `O2500.cnc` (tem `M9`) ganha um **chip vermelho** `Remover: M9`.
   - `O2501.cnc` e `O2502.cnc` (**sem `M9`**) ganham um **chip âmbar de aviso** `⚠ M9 não encontrado` (`.aviso.warn`), e um selo **`⚠ 2`** aparece na linha.
   - Rodapé: **8 com edição · 19 alterações · `2` avisos** (o número de avisos fica em âmbar). O **Executar continua habilitado** — aviso não trava.
   → Legenda sugerida: *"O FlowNC lê cada arquivo: onde o código não existe, ele avisa em vez de falhar."*

### 6. Conferir um programa por dentro (expandir a linha)
6.1. Na linha de `O2500.cnc`, clique num dos chips para expandir (`expandChip` / `.exprow-expand`).
→ Abre a gaveta inline sob o programa listando cada alteração planejada — `Substituir: T1 → T2`, `Substituir: G54 → G55`, `Remover: M9` — cada uma com botões **Corrigir dados** (✎) e **Remover** (✕).
6.2. (Opcional) Clique na linha de `O2501.cnc` para mostrar o item **âmbar** `⚠ M9 não encontrado` dentro da gaveta.
6.3. Clique em **"Fechar"** (ou no chip de novo) para recolher.

### 7. Executar — barreira de gravação
7.1. Confira o rodapé de resumo (`#resumo-bar`): **8 programas na área · 8 com edição · 19 alterações planejadas · 2 avisos**. *(Números reais derivados das marcações — P1: nada é estimado.)*
7.2. Clique em **"Selecionar tudo"** (`#chk-all`) para incluir os 8 na gravação.
7.3. Clique no botão **"Executar"** (`#btn-exec`, laranja, canto inferior direito).
→ Abre o **modal de confirmação** (`#modal-confirm`): *"As alterações planejadas serão aplicadas e os arquivos originais sobrescritos. Esta ação não pode ser desfeita."* Botões **Cancelar / Confirmar e executar**.
7.4. Clique **de forma deliberada** em **"Confirmar e executar"** (a barreira P7 — clique consciente, sem digitar confirmação).
→ **Modal de progresso** (`#modal-progress`): barra preenchendo + *"Gravação atômica com verificação SHA-256. Não feche o aplicativo."* (a janela não fecha durante a gravação, evitando arquivo parcial).
7.5. Ao terminar, abre o **modal de relatório** (`#modal-report`, "Relatório de execução") com o resultado **por arquivo**: os que tinham os códigos → sucesso; `O2501`/`O2502` mostram o `M9` como **não aplicado (não encontrado)**, sem falha de gravação.
7.6. Clique em **"Fechar"** (`closeReport()`).
→ Volta ao Explorer: os programas exibem o estado final (badge **`✓ Aplicado`** nas linhas gravadas). Os novos G-codes já estão no disco.

---

## Observações para a gravação
- **Transições instantâneas (P1/P8):** trocar de tela (Painel/Lote) é instantâneo no QWebEngine — corte direto, sem esperar animação. A única peça que **desliza** é o painel direito (`#side-panel`, 160 ms).
- **Hierarquia de cores (contrato + DS `03/04`):** laranja `#E85D04` = ação (Executar, "Adicionar edição aos arquivos", aba ativa) **e** chip **Substituir** (`.sub`); **vermelho** = chip **Remover** (`.rem`); **âmbar** = **aviso** "não encontrado" (`.aviso.warn`); azul só em anel de foco (`--ring`). Verde = Inserir e badge "✓ Aplicado" (não usados neste roteiro, exceto o ✓ final).
- **Cor nunca é o único sinal (P3):** todo aviso é **ícone ⚠ + texto** ("M9 não encontrado"), não só a cor — inclui daltônicos.
- **Sem "Desfazer" após gravar:** o app grava sem backup; a fonte de verdade dos originais é o PC do programador. Não prometer desfazer no vídeo.
- **Ritmo:** seguindo estes 7 passos limpos, o vídeo fica em **~2:00–2:30 min**. Dar 3–4 s de pausa no Passo 5 (avisos âmbar) para o espectador ler `⚠ M9 não encontrado` e o contador "2 avisos".
