## MODIFIED Requirements

### Requirement: Editor de texto integrado por programa

O sistema SHALL oferecer, para cada programa carregado, a ação **"✎ Editar"** que abre o arquivo na tela Editor. O editor MUST exibir **numeração de linha** e usar **fonte monoespaçada**, permitindo **edição direta**. O conteúdo MUST ser lido com `read_file`, preservando codificação/EOL do original. Ao carregar o conteúdo do arquivo no editor, o cursor SHALL ser movido para o início (topo) do texto e os scrolls horizontal e vertical SHALL ser redefinidos para zero. Ao tornar o widget do editor visível, o sistema SHALL forçar a atualização de sua geometria e margens de viewport para que a numeração de linha e o texto fiquem perfeitamente alinhados na primeira renderização.

#### Scenario: Abrir um programa redefine o cursor e scroll

- **WHEN** o usuário abre um programa no editor
- **THEN** o cursor está na primeira linha e as barras de rolagem horizontal e vertical estão na posição inicial (zero)

#### Scenario: Visualização correta na primeira abertura

- **WHEN** o editor é exibido pela primeira vez na tela
- **THEN** a numeração de linha e a margem esquerda são renderizadas de forma correta e sem cortes horizontais

### Requirement: Cabeçalho do arquivo com aviso e botões de salvar

O sistema SHALL exibir no cabeçalho do editor: "Editando `NOME.NC`" (fonte mono), o selo visual "● alterações não salvas" em laranja e em peso médio (visível somente quando houver alterações pendentes), o aviso permanente **"⚠ salva direto, sem cópia"** e os botões **"↶"** (Desfazer), **"↷"** (Refazer), **"Salvar como…"** e **"Salvar"** (verde) à direita. Os botões de Desfazer e Refazer SHALL responder nativamente ao histórico de modificações do editor, sendo habilitados e desabilitados de acordo com a disponibilidade das ações no histórico.

#### Scenario: Cabeçalho exibe selo e botões de desfazer/refazer

- **WHEN** um arquivo modificado é exibido no editor
- **THEN** o cabeçalho mostra o selo "● alterações não salvas" visível, e os botões "↶" e "↷" habilitam/desabilitam de acordo com o histórico de edições
