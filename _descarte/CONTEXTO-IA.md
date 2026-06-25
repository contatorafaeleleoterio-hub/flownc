# FlowNC — Documento Central de Contexto (para qualquer agente de IA)

> ⚠ **ATENÇÃO — seções parcialmente desatualizadas:**
> As **seções 5 (Tela Lote) e 4 (estrutura geral)** descrevem o estado anterior ao redesign de 2026-06-16.
> O **painel está em (re)definição** na FASE 1 (desenho do zero) — ver `PLAN.md` + `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md`. Use as seções desatualizadas só como **retrato do app atual a diagnosticar**, nunca como base de design.
> As seções 1–3, 6–15 seguem válidas.

> **Para que serve este documento:** entregue este arquivo a qualquer ferramenta/agente de IA
> (pesquisa, análise de mercado, copywriting, ideação de funções, UX, aprimoramentos em geral)
> como base única e suficiente sobre o produto. Ele reflete **exatamente o design aprovado**:
> o mockup `docs/_canonico/FlowNC_painel_final_aprovado.html` (o v4 aprovado pelo dono do projeto).
> Atualizado por último em: 2026-06-15.
>
> **Processo — MOCKUP PRIMEIRO:** o mockup é o contrato de design e decisões. Toda alteração
> de interface nasce primeiro no mockup e só depois é portada para o app; o app reflete o mockup.

---

## 1. O que é o FlowNC (resumo de 1 parágrafo)

O **FlowNC** é um aplicativo desktop para Windows que permite a operadores de máquinas CNC
**corrigir e padronizar códigos G/M em dezenas de programas NC de uma vez**, com segurança:
nada é gravado sem antes uma **conferência com números reais** ("o que vai mudar, onde, quantas
vezes"), e a gravação é **atômica com conferência dupla SHA-256** (o arquivo nunca fica parcial).
O app **não guarda cópia de backup** dos originais — a fonte de verdade é o PC dos programadores;
o Histórico é só registro do que foi publicado. Ele substitui o processo manual de abrir arquivo
por arquivo no bloco de notas — lento, repetitivo e sujeito a erro humano que pode quebrar ferramenta ou peça.

## 2. Público e problema

- **Usuário-alvo:** operador/programador de CNC em oficinas e usinagens (chão de fábrica),
  **não-técnico em informática**. Idioma do produto: **português do Brasil**.
- **Cenário típico:** a oficina troca um padrão (ex.: todo `M8` deve virar `M08`; todo programa
  precisa de um bloco de rotação depois do `G54`) e isso precisa ser aplicado em 10, 50, 200
  programas `.NC` espalhados numa pasta.
- **Dores que o produto ataca:**
  1. Editar em massa no "localizar e substituir" comum é perigoso: `M8` casa dentro de `M80`,
     `T1` dentro de `T1.0` — o FlowNC usa **borda CNC** (regra de fronteira que impede isso).
  2. Medo de gravar errado: o FlowNC **nunca grava no lote sem conferência prévia** e a gravação
     é **atômica com conferência dupla SHA-256** (o arquivo nunca fica parcial/corrompido).
  3. Falta de rastro: o **Histórico** registra cada publicação (data/hora, edições, programas).

## 3. Princípios de design (a "constituição" do produto)

Estes 5 princípios guiam toda decisão de interface (herdados do redesign v3 e mantidos no v4):

1. **Uma verdade por número** — nenhum contador estimado/inventado. Números só aparecem após
   varredura real dos arquivos. (No v4 isso foi reforçado: a contagem da conferência simula
   exatamente o mesmo encadeamento da publicação — número conferido = número gravado.)
2. **Um caminho, uma lista** — a edição montada cai direto no lote; não há estágios
   intermediários nem botões duplicados.
3. **Nome do botão = efeito do botão** — "Conferir lote" só confere (nada grava);
   "Publicar" grava (atômico + SHA-256).
4. **Lugares, não modos** — navegação por 4 telas fixas (Lote · Editor · Códigos · Histórico)
   numa barra lateral, em vez de janelas/modos que se sobrepõem.
5. **Gravação segura, sem backup no app** — a publicação grava de forma atômica com conferência
   dupla SHA-256 (o arquivo nunca fica parcial). O app **não guarda cópia dos originais** (a fonte
   de verdade é o PC dos programadores); o Histórico é só registro. No editor (salva direto, sem
   cópia), há "Desfazer" imediato após salvar.

## 4. Estrutura geral da interface (mockup v4)

```
┌──────┬──────────────────────────────────────────────────────┐
│ RAIL │ TOPO: FlowNC · Editor de Lotes ·············· 🛈     │
│ Lote ├──────────────────────────────────────────────────────┤
│ Edit │                                                      │
│ Cód. │                ÁREA DA TELA ATIVA                    │
│ Hist │                                                      │
└──────┴──────────────────────────────────────────────────────┘
```

- **Rail (barra lateral escura):** 4 botões-lugar — **Lote** (tela principal), **Editor**,
  **Códigos** (biblioteca), **Histórico**. O item ativo tem filete laranja; o item Editor
  ganha **bolinha laranja** quando há alteração não salva.
- **Topo (visível em todas as telas):** marca **FlowNC · Editor de Lotes** e o botão **🛈 Anotações**.
  Não há mais seletor de configuração nem chip de backup no topo — configuração agora mora no
  painel "Editar Lote" (ver 5.3) e o app não usa backup.
- **Paleta visual:** "Precisão Laranja" — fundo claro acinzentado, painéis em cinza-azulado,
  topo/rail em azul-ardósia escuro, **laranja (#E85D04) como cor de ação principal (CTA)**,
  verde para sucesso/confirmação, âmbar para avisos, vermelho para perigo/remoção.
  Tipografia: **IBM Plex Sans** (interface) e **IBM Plex Mono** (códigos, nomes de arquivo,
  números) — fontes embutidas localmente, app 100% offline.

## 5. Tela LOTE (principal) — dinâmica completa

Duas colunas: **Programas** (esquerda, ~40%) e **Editar Lote** (direita, ~60% — é a área de
interação principal, por isso ganha mais espaço).

### 5.1 Painel Programas
- Lista de arquivos NC carregados, em linhas com: checkbox, nome (fonte mono), data de
  modificação, tamanho, botão **"✎ Abrir"** (abre o arquivo na tela Editor) e **✕** (remove da lista).
- **Marcar/desmarcar:** clique em qualquer ponto da linha alterna a marcação; linha marcada fica
  com fundo verde-claro e filete verde; desmarcada fica esmaecida. Chip mostra "N de M marcados".
  Cabeçalho com 4 ações: **↻ Atualizar**, **Marcar todos**, **Desmarcar selecionados** e
  **+ Adicionar** (este botão e o CTA grande do estado vazio usam o **azul da marca**
  `#2563EB` — exceção pontual à regra de cor, ver `docs/DECISOES.md` #13).
- **Adicionar programas:** botão "+ Adicionar programa(s)…" ou **arrastar-e-soltar** arquivos
  na lista (a área ganha contorno tracejado ao arrastar por cima). Estado vazio tem ícone,
  texto-guia e botão grande de adicionar.

### 5.2 Compositor de edições (com abas — novidade do v4)
Um único compositor com **três abas** e **um único botão "+ Adicionar ao lote"**:

- **Aba "Trocar código":** dois dropdowns pesquisáveis — **Código de origem** e **Trocar por**.
  - Os dropdowns abrem com campo de busca, seção **"★ Frequentes"** e a lista completa da
    biblioteca; mostram **só o código** (a descrição aparece em tooltip ao passar o mouse).
  - **Remover código:** no dropdown de destino existe a opção explícita
    **"✕ Remover (sem código)"** — escolhida, o botão de destino fica vermelho ("✕ remover").
  - **Proteção (v4):** o botão "+ Adicionar ao lote" só habilita com origem **e** destino
    escolhidos **e ao menos 1 programa marcado**. Esquecer o destino **não** cai no fluxo de
    remoção (no passado, vazio = remover por padrão — perigoso). Não há modal de confirmação para
    remover: a escolha explícita + o cartão vermelho "→ remover" + a Conferência são as travas.
  - **Programas por edição:** ao adicionar, a edição **captura os programas marcados** como seu
    escopo (cada edição tem sua própria lista de programas).
- **Aba "➕ Inserir bloco":** monta a inserção de um bloco de linhas em todos os programas
  marcados, **inline** (sem modal):
  - Textarea "Bloco a inserir (uma instrução por linha)";
  - **Posição em cada programa:** "Abaixo da 1ª ocorrência de [código ▾]" (recomendado) ou
    "Abaixo da linha Nº [n]" (com aviso de que a linha pode variar entre programas);
  - **Modelos salvos:** chips com blocos reutilizáveis vindos da biblioteca de códigos;
  - **Prévia real:** mostra o trecho exato do primeiro programa marcado que receberia o bloco,
    com as linhas novas destacadas (`+ ▶`).
- **Aba "✎ Renomear programa":** muda o **nome do arquivo no disco** (extensão preservada,
  conteúdo intocado), **1 programa por vez**:
  - Campos **Prefixo** (texto livre, opcional) + **Começar em Nº** (inteiro) + programa
    selecionado + **Novo nome do arquivo** (pré-preenchido com `prefixo+número`, com a extensão
    original exibida ao lado, fixa).
  - **Dinâmica:** marca 1 programa → confirma o nome → "+ Adicionar ao lote"; o número
    **incrementa sozinho** e o programa **sai da seleção** (auto-desmarcar). Se o nome digitado
    terminar em dígitos, o próximo número continua a partir dele. O botão só habilita com
    **exatamente 1** programa marcado e nome válido (sem `\ / : * ? " < > |`).
  - **Trava de nome repetido:** dois cartões com o mesmo nome final = conflito âmbar que
    **bloqueia a publicação**; colisão com arquivo já existente no disco também bloqueia.

### 5.3 Editar Lote (a lista de edições)
- Cabeçalho com chip de estado + botões **"Abrir configuração"** e **"Salvar configuração"**.
  **Configuração = uma troca** (origem→destino): *Salvar* guarda a troca montada no compositor
  com um nome (sem os programas); *Abrir* mostra um menu e **carrega a troca nos campos do
  compositor** (não vira cartão — o operador então marca programas e adiciona).
- Cada edição vira um **cartão numerado**. Troca: dropdowns **origem → destino editáveis inline**
  no próprio cartão. Bloco: fórmula `➕ bloco · 2 linhas após G54` + ✎ editar.
  Renomear: fórmula `✎ atual.nc → novo.ext` + ✎ editar e ✕ excluir (**sem** duplicar nem
  seletor de escopo — é 1 nome único).
- Cada cartão tem **"N programas ▾"** — um **acordeão inline**: expande dentro do cartão a lista
  de programas daquela edição; cada item tem **✕** que risca (vira "desfazer"); ao recolher, os
  riscados são removidos da edição. Mais **⧉ duplicar** e **✕ excluir**.
- **Sem programas:** se uma edição fica sem programas, o cartão avisa (âmbar) e o CTA bloqueia.
- **Aplicar aos marcados:** botão que atribui os programas marcados às edições que estão sem programas.
- **Conflito:** se duas edições alteram o mesmo código de origem, **ou** se duas renomeações
  geram o mesmo nome final, os cartões ficam âmbar e o chip do painel mostra "⚠ N conflitos".
- Rodapé: facts "N edições · M programas no total" + **CTA laranja grande "Conferir lote →"**
  ("varre os programas e mostra os números reais — nada é gravado"). Desabilitado se não houver
  edições ou se alguma edição estiver sem programas (tooltip explica o que falta).

## 6. Conferência e Publicação — o coração do produto

### 6.1 Modal "Conferência do lote — números reais"
Abre ao clicar em "Conferir lote". Conteúdo, de cima para baixo:

1. **Resumo da decisão (v4):** faixa verde com **número grande** — total de alterações — e
   o texto "alterações em **X de Y** programas do lote · N trocas · bloco em M programas ·
   **K programas serão renomeados** · nada foi gravado ainda". Se total = 0 e não há renomeações,
   a faixa fica âmbar ("nenhuma alteração encontrada").
2. **Avisos:** conflitos ("▲ Conflito: M8 é alterado por mais de uma edição") e edições sem
   efeito ("⚠ M5 não aparece em nenhum programa desta edição").
3. **Um cartão por edição:** fórmula no cabeçalho + total ("11 trocas em 4 programas"),
   lista **apenas dos programas afetados** com a contagem de cada um; os programas com zero
   ocorrência ficam **recolhidos numa única linha** ("+ 2 programas sem M8 — nada muda").
   Cada cartão de troca mostra um **exemplo real**: a linha original riscada → a linha nova,
   com arquivo e número da linha.
4. **Linha de gravação:** "🛡 Ao publicar: gravação **atômica** na pasta original, com
   **conferência dupla SHA-256** — o arquivo nunca fica parcial. Sem cópia de backup no app."
5. **Rodapé fixo (não rola — v4):** repete o veredito. Sem problemas → botão laranja
   **"Publicar — 11 trocas · bloco em 4 programas"** (inclui "· N renomeados" quando há
   renomeações). Com conflito de troca → o aviso aparece no rodapé e o botão vira âmbar
   **"Publicar mesmo assim — …"**. **Nome de renomeação repetido/colisão → botão bloqueado**
   ("Corrija os nomes para publicar"). Total 0 e sem renomeações → "Nada a publicar".

**Honestidade da contagem (v4):** a varredura simula **exatamente o mesmo encadeamento** da
publicação (as edições rodam em sequência, por programa — uma troca anterior pode mudar a
âncora de um bloco posterior). O número que o operador confere é o número que será gravado.

### 6.2 Publicação
- Modal "Publicando…" com barra de progresso e etapa: **gravação atômica na pasta original →
  conferência dupla SHA-256**.
- Ao concluir: "Publicado ✓", resumo do que foi feito, e botões **"Ver no Histórico"** e
  **"OK — novo lote"** (limpa o lote para a próxima tarefa).

## 7. Tela EDITOR — dinâmica completa

Para ajustes finos num arquivo individual. Duas áreas: **faixa de arquivos** (esquerda, estreita)
e o **editor** (restante da tela — linhas de NC são longas, o editor é tela cheia).

- **Faixa de arquivos:** todos os programas carregados; clicar troca o arquivo aberto sem sair
  da tela. Arquivo com alteração não salva ganha **bolinha laranja** (a mesma aparece no item
  "Editor" do rail). Trocar de arquivo com alteração pendente abre confirmação:
  **Cancelar / Descartar / Salvar e continuar**.
- **Cabeçalho do arquivo (v4):** "Editando `O1001_FLANGE.NC`" + aviso permanente
  **"⚠ salva direto, sem cópia"** + botões **"Salvar como…"** e **"Salvar"** (verde) à direita —
  salvar é decisão sobre o arquivo, por isso mora no cabeçalho, não na barra de ferramentas.
- **Toolbar em 3 grupos** (localizar · substituir · inserir):
  - **Localizar:** dropdown de código (mesma biblioteca pesquisável) + contador
    **"N encontrados"** + posição "i/N" + setas ↑ ↓ para navegar entre ocorrências
    (a atual fica com realce mais forte).
  - **Contagem automática (v4):** escolher o código, abrir o arquivo ou digitar **já reconta**
    as ocorrências — não existe botão de varredura nem estado "— encontrados" parado.
  - **Substituir:** "por [código ▾]" + **"Substituir todos"** + **"Um a um"** (abre barra
    inferior com "Ocorrência i/N — substituir M8 → M08?" e botões Substituir / Pular → / Concluir).
  - **➕ Inserir bloco:** modal com modelos salvos, textarea, posição (abaixo da linha Nº /
    abaixo da 1ª ocorrência de um código) e prévia do resultado.
    **Proteção (v4):** se o código-âncora não existe no arquivo, a prévia avisa
    ("não aparece neste arquivo — nada será inserido") e o botão fica bloqueado
    (antes inseria silenciosamente no fim do arquivo).
- **Área de edição:** numeração de linhas, fonte mono, realce amarelo das ocorrências.
- **Salvar:** grava direto na pasta de origem, sem cópia (decisão de produto, para não poluir
  as pastas das máquinas) — compensado por **toast com botão "Desfazer"** logo após salvar
  (1 clique restaura o conteúdo anterior).
- **"Salvar como…":** modal para salvar uma cópia escolhendo **extensão** (.nc/.txt/.tap/.iso/
  .min/.mpf), **codificação** (UTF-8, UTF-8 c/ BOM, ANSI) e **quebra de linha** (CRLF/LF),
  com prévia do resultado. O Salvar normal sempre **preserva** o formato original do arquivo.

## 8. Tela CÓDIGOS (biblioteca)

- Página (não modal) com a biblioteca de códigos: **código + descrição** (ex.: `M8 — Liga
  refrigeração`). Busca por código ou descrição; contador de cadastrados.
- **"+ Adicionar código":** código, descrição e — opcional — um **bloco de linhas**; com bloco,
  o código vira **modelo reutilizável** nos "Inserir bloco" (tela Lote e Editor), marcado com
  a tag "bloco" na lista.
- Os códigos alimentam **todos os dropdowns** do app (origem, destino, localizar, substituir,
  âncoras de bloco). No app real a biblioteca tem ~250 códigos.

## 9. Tela HISTÓRICO

- Uma linha por publicação: **quando**, resumo ("2 edições · 11 trocas em 5 programas") e qual
  **configuração** estava ativa. É só **registro** do que foi publicado — sem backup nem
  "restaurar" (o app não guarda cópia dos originais).

## 10. Comportamentos transversais de interação

- **Modais:** fecham com ✕, clique fora ou tecla **Esc** (exceto o modal de publicação em
  andamento, que não fecha). Botão primário à direita; perigo em âmbar/vermelho.
- **Dropdowns pesquisáveis:** abrem com a busca focada; clique fora fecha; seleção fecha.
- **Toasts (avisos passageiros):** confirmações curtas no rodapé ("Edição adicionada ao lote"),
  verde para sucesso, âmbar para alerta; podem carregar **um botão de ação** (ex.: "Desfazer").
- **Feedback de inclusão:** ao adicionar uma edição, o cartão novo pisca brevemente e a lista
  rola até ele.
- **Estados vazios:** toda lista vazia tem ícone + título + texto-guia + ação (nunca tela morta).
- **Responsividade:** janela fluida de ~1180 a 1800 px de largura; painéis com rolagem interna;
  abaixo de 1440 px os espaçamentos compactam.

## 11. Regras de negócio essenciais (para qualquer análise/ideação)

1. **Borda CNC:** um código só casa quando isolado — `M8` **não** casa em `M80`, `M81`, `T1.0`.
   É a regra de segurança nº 1 de qualquer substituição.
2. **Conferir ≠ Publicar:** conferir nunca grava; publicar grava de forma **atômica** e verifica
   com soma de verificação (SHA-256) dupla — o arquivo nunca fica parcial.
3. **Edições rodam em cadeia, na ordem do lote** — e a conferência conta nessa mesma ordem.
4. **Remover = trocar por vazio**, sempre por escolha explícita; linhas que ficarem vazias após
   a remoção são apagadas.
5. **Lote** = lista de edições (troca, bloco ou renomear; cada edição com seu próprio escopo de
   programas); **Configuração** = uma troca (origem→destino) salva com nome para reutilizar.
7. **Renomear** muda só o nome do arquivo no disco (extensão preservada, conteúdo intocado),
   1 por vez; nomes finais repetidos bloqueiam a publicação.
6. **Sem backup no app:** a segurança é a gravação atômica + SHA-256; a fonte de verdade dos
   originais é o PC dos programadores. No editor, "Desfazer" no toast logo após salvar.

## 12. Glossário rápido

| Termo | Significado |
|---|---|
| Programa NC | Arquivo de texto com instruções para máquina CNC (`.NC`, `.tap`, `.iso`…) |
| Código G/M | Instruções padrão CNC (`G54` origem de peça, `M8` liga refrigeração, `M30` fim) |
| Lote | Conjunto de edições; cada edição carrega seu próprio escopo de programas |
| Edição | Uma troca de código (origem → destino/remover), uma inserção de bloco **ou** uma renomeação de programa |
| Bloco | Grupo de linhas de instrução inserido numa posição ancorada |
| Conferir | Varredura real que mostra o que mudaria, sem gravar |
| Publicar | Gravar as edições com gravação atômica + conferência dupla SHA-256 |
| Configuração | Uma troca (origem→destino) salva com nome, reutilizável no compositor |
| Borda CNC | Regra que impede `M8` de casar dentro de `M80`/`T1.0` |

## 13. Estado do projeto e stack (resumo técnico honesto)

- **Design:** mockup **v4 aprovado** (`docs/_canonico/FlowNC_painel_final_aprovado.html`) = **contrato visual**.
  É um HTML interativo autocontido (abre no navegador, offline) com anotações explicativas
  embutidas. A interatividade do mockup é real: a conferência varre arquivos de exemplo de verdade.
- **App:** Python 3.11+ / PySide6 (Qt), desktop Windows, com CLI auxiliar. O **núcleo está
  pronto e testado**: motor de substituição com borda CNC, contagem, publicação com gravação
  atômica + SHA-256 (in-place, sem backup), renomeação segura de arquivo (`core/rename_file.py`,
  duas fases), gravação preservando codificação/BOM/quebra de linha, biblioteca de códigos.
- **Interface v4:** **portada e aprovada pelo Mestre** — rail + 4 telas, compositor com **três
  abas** (trocar/inserir/renomear), conferência com números reais, publicação com progresso,
  editor com contagem automática.
- **Renomear programa:** **implementado e aprovado (2026-06-15)** — change OpenSpec
  `renomear-programa-lote` arquivada; 203 testes verdes, mypy/ruff limpos.
- **Distribuição:** **EXE portátil para Windows já gerado** (PyInstaller, onedir); sem
  instalador, sem internet.

## 14. O que o FlowNC NÃO é (limites de escopo)

- Não é CAM/CAD: não gera nem simula trajetórias, não desenha peças.
- Não transmite programas para a máquina (sem DNC/rede industrial).
- Não interpreta a semântica completa do G-code: trabalha com **texto estruturado + borda CNC**.
- Não é multiusuário/nuvem: é local, offline, um operador por vez.

## 15. Direções já aventadas para evolução (insumo para ideação — não compromissos)

- Semear a biblioteca com códigos padrão Fanuc (e depois outros controles: Siemens, Haas…).
- Perfis por máquina/controle, com receitas associadas.
- Mais validações pré-publicação (ex.: detectar programas sem `M30`).
- Relatório/etiqueta de publicação para rastreabilidade da qualidade.
