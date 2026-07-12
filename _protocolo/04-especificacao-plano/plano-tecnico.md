# Plano Técnico (Fase 4)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Plano técnico estruturado e mapeado em etapas granulares de desenvolvimento.
> **Foco:** Implementação das interações ricas e do design na cópia isolada do painel visual.

---

## 1. Módulos e Arquivos Envolvidos

Toda a alteração será contida em:
- [01-PAINEL-CONTRATO-VISUAL.html](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html)

Os estilos CSS e as rotinas JavaScript de simulação de estado serão implementados de forma incorporada/injetada no próprio arquivo HTML para preservar sua portabilidade offline e o carregamento simples no navegador/QWebEngine.

---

## 2. Tarefas e Etapas de Execução

### Etapa 1 — HTML/CSS da Sub-lateral e Tabela Agrupada
- **Objetivo:** Adicionar os contêineres HTML para a sub-barra lateral `.offset-sidebar` (esquerda) e adaptar a área `.lote-work` para ter duas colunas, criando a divisão de grupos `.offset-group` na tabela.
- **Implementação:**
  - Inserir a tag `<aside class="offset-sidebar">` dentro do `.lote-work` antes do `.file-list-wrap`.
  - Criar cards estáticos iniciais para G54-G57.
  - No `#file-rows`, reestruturar o contêiner para suportar subgrupos de arquivos associados a cada ponto zero.
- **Ordem de Execução:** 1 (Fundações).
- **Critério de Conclusão:** Barra lateral visível ao lado esquerdo da tabela com a listagem de coordenadas G54 a G57, mantendo o menu lateral principal `.sbnav` recolhível sem quebra de layout.

### Etapa 2 — Estilização Visual dos Componentes e Controles da Gaveta
- **Objetivo:** Adicionar regras CSS no bloco de estilos interno do HTML para a sub-lateral, divisores de grupo e o formulário reestruturado na gaveta inline `.exprow-expand`.
- **Implementação:**
  - Adicionar estilos para `.offset-sidebar`, `.offset-card`, `.offset-group-hd`.
  - Estilizar a barra de botões `.offset-btn-group`, os inputs numéricos de T/H compactos, o segmentado de rádio da refrigeração `.radio-segb` e os campos deslizantes de rotação do programa.
- **Ordem de Execução:** 2 (Fundações).
- **Critério de Conclusão:** Componentes com aparência 100% fiel ao Design System v4.0.0 (tipografia, espaçamentos, bordas, cores de hover, active e foco).

### Etapa 3 — Sincronização de Navegação e Scroll (JavaScript)
- **Objetivo:** Implementar em JavaScript a sincronização bidirecional entre o clique nos cards laterais e a rolagem da tabela de arquivos.
- **Implementação:**
  - Mapear os cliques nos cards de ponto zero para disparar um `scrollIntoView` suave no cabeçalho do grupo correspondente.
  - Adicionar um observador de interseção (`IntersectionObserver`) ou ouvinte de scroll no contêiner da tabela para detectar qual cabeçalho de grupo está cruzando o topo, aplicando a classe `.active` no card da barra lateral correspondente.
- **Ordem de Execução:** 3 (Interações).
- **Critério de Conclusão:** Clicar em um ponto zero move a tabela até o grupo respectivo; rolar a tabela atualiza o destaque da lateral de forma ágil e silenciosa.

### Etapa 4 — Gaveta Inline Interativa e Atualização de Parâmetros
- **Objetivo:** Implementar o formulário da gaveta inline `.exprow-expand` e a lógica de modificação reativa de parâmetros.
- **Implementação:**
  - Mapear os eventos de input/mudança nos controles da gaveta.
  - Implementar regra de preenchimento automático de H ao digitar T (on-blur).
  - Implementar atalhos de unificação de RPM no caso de conflito.
  - Ao alterar qualquer dado, atualizar o objeto em memória do programa e instanciar/exibir imediatamente o chip correspondente (`.chip`) ou aviso (`.aviso`) na linha da tabela, respeitando as cores e estados do DS v4.0.
- **Ordem de Execução:** 4 (Interações).
- **Critério de Conclusão:** Abrir a gaveta, editar um dado (ex. T5) gera a compensação H5 de forma automática e anexa a tag laranja na linha do programa; fechar a gaveta recolhe o accordion sem perdas de estado.

### Etapa 5 — Movimentação de Grupo por Gaveta e Coordenadas Dinâmicas
- **Objetivo:** Lógica para mover arquivos de grupo de forma imediata na gaveta e criação de novas coordenadas.
- **Implementação:**
  - Mapear clique na fileira de botões de ponto zero dentro da gaveta inline para alterar o grupo do arquivo no estado JavaScript e redesenhar a tabela movendo a linha para a área do novo grupo de forma suave.
  - Mapear clique no botão `[+]` (na lateral e na gaveta) para abrir um campo de texto rápido e criar uma nova coordenada, adicionando-a à sub-lateral e criando um grupo vazio correspondente na tabela.
- **Ordem de Execução:** 5 (Interações).
- **Critério de Conclusão:** Mudar a coordenada do programa na gaveta remove-o do grupo atual e insere-o no novo grupo na tabela na mesma hora. Clicar em `+` adiciona uma nova coordenada.

### Etapa 6 — Drag-and-Drop de Arquivos (Linhas e Importador)
- **Objetivo:** Adicionar comportamento de arrastar e soltar nativo nas linhas da tabela de arquivos e no importador lateral.
- **Implementação:**
  - Adicionar atributos `draggable="true"` nas linhas `.exprow`.
  - Mapear eventos `dragstart`, `dragover`, `dragleave` e `drop` no JS.
  - Adicionar efeito visual de drop-zone ativa (`rgba(232, 93, 4, 0.08)` com borda tracejada) nos grupos quando um item paira sobre eles.
  - Mover o programa de grupo ao soltar e recalcular contagens.
  - Permitir arrastar itens do painel direito de importação para os grupos da mesma forma.
- **Ordem de Execução:** 6 (Interações).
- **Critério de Conclusão:** Arrastar e soltar uma linha muda o arquivo de grupo de forma estável; a zona de drop reage ao pairar do mouse com a borda tracejada laranja.

### Etapa 7 — Fluxo Completo de Execução e Atualização de Status
- **Objetivo:** Integrar o botão "Executar" do rodapé com a coreografia dos três modais de processamento e a consolidação de status dos badges na conclusão.
- **Implementação:**
  - Mapear o clique de "Executar" para abrir o modal de confirmação com checkboxes de pontos zero.
  - Mapear confirmação para abrir o modal de progresso simulado (1.5s).
  - Exibir relatório de gravação com sucesso/avisos.
  - Ao fechar o relatório, limpar os chips de alterações planejadas e aplicar os badges correspondentes de conclusão (`.done` ou `.partial`) nas linhas dos arquivos processados.
- **Ordem de Execução:** 7 (Simulação de Negócio).
- **Critério de Conclusão:** Executar simula o processo atômico com barra de progresso e consolida o estado visual final com os badges verdes/âmbares adequados.
