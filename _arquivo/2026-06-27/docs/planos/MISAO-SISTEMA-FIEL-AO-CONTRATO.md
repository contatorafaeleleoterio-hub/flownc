# Missão: Sistema Fiel ao Contrato

Este plano detalha o alinhamento da interface de **Edição em Lote** do FlowNC com o contrato visual `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e o Design System.

---

## 1. Contexto e Problemas Encontrados

Após comparar a renderização atual do aplicativo e a especificação do contrato visual:
1. **Divergência Conceitual:** O aplicativo ainda apresenta a metade inferior com a lista de cartões globais de edições (`_EdicaoCard` / "Lote vazio"). No contrato, esse painel inferior **não existe** e a tabela de programas ocupa todo o espaço vertical.
2. **Chips Estáticos:** Os chips na linha de cada programa são renderizados de forma puramente visual, sem comportamento interativo ou expansão para gerenciar as alterações.
3. **Ausência de Gaveta Inline:** O aplicativo não implementou a gaveta `.exprow-expand` que deve se abrir sob o arquivo para mostrar o detalhe de uma edição associada e fornecer botões rápidos para removê-la ou editá-la.
4. **Elementos de Toolbar Antigos:** A listagem de arquivos ainda mantém botões e layouts redundantes (como o botão azul "+ Adicionar" no meio de programas) em vez do layout limpo do contrato.

---

## 2. Objetivo Claro

**Sincronizar a tela de Lote 1:1 com o Contrato Visual.** Isso significa que a lista global de cartões será removida por completo, e todas as ações de edições planejadas passarão a ser representadas, expandidas, editadas e excluídas **dentro de cada linha de programa correspondente na tabela**.

---

## 3. Documentos para Leitura Obrigatória

Para executar este plano com segurança de design, consulte exclusivamente estes arquivos:
* **Mockup-Contrato (Contrato Visual Principal):** [01-PAINEL-CONTRATO-VISUAL.html](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html)
* **Design System e Tokens de Cor/Espaçamento:** [03-DESIGN-SYSTEM.html](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/03-DESIGN-SYSTEM.html) (+ [04-DESIGN-SYSTEM.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/04-DESIGN-SYSTEM.md))
* **Guia de Interações (Fluxos detalhados):** [09-GUIA-INTERACOES.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/09-GUIA-INTERACOES.md) (ver seção 5.2 sobre Chips na Linha e expansão).
* **Contexto do Projeto:** [02-CONTEXTO-FLOWNC.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/_canonico/02-CONTEXTO-FLOWNC.md)

---

## 4. O que deve ser EVITADO (Riscos de Implementação)

* ❌ **"Port aproximado":** É inegociável que estilos de borda, padding, fontes e cores sejam extraídos exatamente do Design System (`theme.py` e `style.qss`).
* ❌ **Manter o "Lote vazio" na metade inferior:** A área de trabalho do app deve se estender verticalmente por completo.
* ❌ **Silenciar ou ignorar conflitos:** Se houver colisões de nomes ou ausência de âncora, o chip correspondente **deve** ficar em âmbar e exibir o aviso detalhado na gaveta inline, exatamente como o mockup estabelece.

---

## 5. Mudanças Propostas no App

### 1. Reestruturação do Layout Central
* **Arquivo:** [lote_screen.py](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/ui/screens/lote_screen.py)
* **Ação:** Remover a `QScrollArea` (`self._scroll` / `self._lista_lay` e `self._cards`) da parte inferior do layout central em `_build_work_zone`.
* Deixar que a tabela de programas (`self.program_list = ProgramListV4()`) ocupe toda a altura restante do painel.
* Sincronizar o método `_render_lote` para:
  - Repassar a lista global de edições (`self._edicoes`) para a tabela de programas (`self.program_list.set_edicoes(self._edicoes)`).
  - Repassar a biblioteca de dados para renderizar avisos de conflitos se necessário.
* Conectar os sinais de Editar, Duplicar e Excluir disparados pela tabela de programas para as ações existentes na `LoteScreen` (`_on_editar`, `_on_duplicar`, `_on_excluir`).

---

### 2. Implementação da Tabela Expansível
* **Arquivo:** [program_list_v4.py](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/ui/components/program_list_v4.py)
* **Ação:** Criar a classe `_FileEntryWidget` (ou expandir a inserção de itens no layout de rolagem) que agrupará:
  1. A linha do arquivo normal (`FileRow`).
  2. A gaveta de detalhe da edição (`_DetailPanel`), que fica oculta por padrão e desliza para baixo (ou apenas surge alternando a visibilidade) quando um chip for clicado.
* Mapear o clique dos chips em `FileRow` para notificar o container e abrir a gaveta de detalhe da edição correspondente.
* Desenhar o `_DetailPanel` contendo a fórmula da edição, avisos de conflito se houver e a barra de ações ("Editar", "Excluir") que encaminha os eventos para a tela pai.

* **Arquivo:** [file_row.py](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/ui/components/file_row.py)
* **Ação:** Tornar os chips de edição clicáveis (emitindo um sinal `chip_clicked(ed_idx: int)` com o índice global da edição).
* Estilizar o estado hover dos chips para indicar que são clicáveis.

---

### 3. Ajustes de Estilo
* **Arquivo:** [style.qss](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/flownc/ui/style.qss)
* **Ação:** Adicionar regras de estilização para o painel de detalhes `.exprow-expand` e seus elementos de acordo com as classes do mockup HTML (`.sub`, `.ins`, `.ren`, `.rem`, `.warn`, `.applied`).

---

## 6. Plano de Verificação

### Testes Automatizados
* Rodar a suíte de testes de fumaça e adaptá-la para a nova estrutura de chips clicáveis e remoção de cartões globais:
  ```powershell
  .venv\Scripts\python.exe -m pytest
  ```

### Verificação Manual
* Rodar o app e certificar de que:
  - A metade inferior não exibe mais a seção "Lote vazio".
  - Adicionar uma edição com programas selecionados cria os chips correspondentes na linha deles.
  - Clicar no chip abre a gaveta de detalhe abaixo da linha.
  - Clicar em Editar foca no compositor em modo de edição, e Excluir apaga a alteração.
