# Especificação Funcional Consolidada e Adequada ao FlowNC v4.0
## Mockup: Área de Trabalho Agrupada por Ponto Zero (Work Offset)

> **Status:** Especificação unificada e adequada às decisões e ao Design System do FlowNC v4.0.
> **Destino:** `docs/experimento-ponto-zero/ESPECIFICACAO-AREA-TRABALHO-PONTO-ZERO.md`
> **Foco:** Validação de design, interações ricas e animações fluidas no mockup em cópia isolada.

---

## 1. Contexto e Objetivo

### 1.1 O Problema Operacional
O operador do chão de fábrica frequentemente precisa ajustar e preparar programas CNC que rodam em diferentes fixações e coordenadas de trabalho (G54, G55, G56, G57, etc.). Fazer essa adequação alterando manualmente o código no editor de bloco de notas para cada arquivo é um processo manual, lento e altamente suscetível a erros.

### 1.2 Objetivo do Mockup
Eliminar a troca manual de ponto zero na edição em lote. Os programas passam a **pertencer** visualmente e logicamente a um grupo de ponto zero. Qualquer ajuste ou configuração executado no programa ou no grupo é interpretado pelo sistema na execução. 

Este trabalho consiste no desenvolvimento de um **mockup experimental**, com interações simuladas em JavaScript no front-end, desenvolvido em uma **cópia isolada do painel do FlowNC** (`docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html`), sem alterar o painel em produção e sem acoplamento a rotinas reais de G-code ou bridge Python.

---

## 2. Parâmetros de Experiência e Alinhamento com o FlowNC v4.0

Para garantir a coerência visual e de usabilidade, as seguintes diretrizes de UX e restrições operacionais são aplicadas:

| Parâmetro | Diretriz do Mockup |
|---|---|
| **Comando CNC** | Foco exclusivo em regras Fanuc (G54 a G59 e pontos extras). Outros comandos são opcionais/futuros. |
| **Público-alvo** | Operadores e programadores de CNC. A interface deve ser direta, visual e sem interações complexas ocultas. |
| **Resolução e Monitores** | Desenvolvido para monitores $\ge$ 17" com foco na responsividade de layout fechada no padrão de breakpoints 1500px, 1280px e 1080px. |
| **Volume de Arquivos** | Deve suportar grupos extensos. O mockup simulará pelo menos um ponto zero (ex. G54) com **~15 arquivos** para validar a rolagem e o comportamento dos cabeçalhos dos grupos. |
| **Restrição do Mockup** | Interface offline simulada em HTML/CSS/JS nativo. Sem escrita real em disco ou lógica de backend ativa. |

---

## 3. Estrutura Geral da Interface

A interface de Edições em Lote será estruturada em um layout de duas colunas dentro do corpo principal (`.app-body`), mantendo o menu lateral fixo (`.sbnav`) à esquerda e a barra superior (`.topbar`) no topo.

```
┌─────────┬─────────────┬──────────────────────────────────────────────┐
│  MENU   │ PONTOS ZERO │  Área de trabalho (agrupada por ponto zero)   │
│ LATERAL │ (Sub-barra  │  [+ Importar programas]                       │
│ (.sbnav)│  lateral)   │                                                │
│         │  [G54 (15)] │  ▾ G54 (15 programas)    [📁+] [Adicionar]   │
│         │  [G55 (4)]  │     O2500.cnc  ...                           │
│         │  [G56 (0)]  │     O2501.cnc  ...                           │
│         │  [G57 (1)]  │     ── divisor de grupo ──                   │
│         │  [+]        │  ▾ G55 (4 programas)     [📁+] [Adicionar]   │
│         │             │     ...                                      │
└─────────┴─────────────┴──────────────────────────────────────────────┘
```

### 3.1 Sub-barra Lateral — "Pontos Zero"
- Localizada entre a navegação principal (`.sbnav`) e a tabela de arquivos.
- Cards compactados em ~30% na largura comparados aos cartões de arquivos tradicionais do painel, garantindo que o espaço útil da tabela não seja prejudicado.
- Contém a contagem de programas associados ao lado de cada ponto zero (ex: `G54 (15)`).
- Botão **"+"** no final da lista para criar novos pontos zero (ex: G58, G59, etc.).
- Os pontos zero permanecem na lista lateral mesmo se estiverem vazios (sem programas associados).
- **Destaque do Item Selecionado:** Borda ou fundo com a cor de ação do design system (laranja `#E85D04` / `--accent`), texto `--on-accent` (`#21130A`).
- **Navegação Sincronizada Bidirecional:**
  - Clicar em um ponto zero destaca o item e executa rolagem suave (scroll) até o grupo correspondente na área de trabalho.
  - Teclado: Seta para Cima/Baixo navega na lista e atualiza o scroll da tabela.
  - Scroll na área de trabalho: cruzar o cabeçalho/divisor de um grupo de ponto zero atualiza automaticamente o destaque na barra lateral.

### 3.2 Tabela de Arquivos e Divisores de Grupo
A área de trabalho agrupa os programas sob cabeçalhos de grupos visuais limpos para cada ponto zero.
- Cada grupo possui um cabeçalho contendo: o nome do Ponto Zero, a quantidade de programas, botão de importação rápida (`📁+`) e botão de ação `Adicionar`.
- A lista de arquivos respeita estritamente o grid CSS oficial do Explorer do FlowNC v4.0.0 (6 colunas com larguras fixas):
  ```css
  .exphead, .exprow {
    display: grid;
    grid-template-columns: 28px minmax(0,1fr) 60px 80px 116px 76px;
    gap: 10px;
    align-items: center;
  }
  ```
  *Ordem:* `[☑ Seleção] [Nome, Badges e Chips] [Tipo] [Ações Rápidas] [Modificado] [Tamanho]`
- **Responsividade:**
  - Em larguras $\le 1280px$, a coluna de Tamanho (`.sz`) é ocultada.
  - Em larguras $\le 1080px$, a coluna de Modificação (`.dt`) também é ocultada.

---

## 4. Importação e Movimentação de Arquivos

### 4.1 Pontos de Entrada de Importação
1. **Botão Rápido por Grupo (`📁+`):** Clicar no ícone de pasta com mais no cabeçalho do grupo simula a seleção nativa de arquivos do Windows e insere os programas diretamente naquele grupo, sem pop-ups.
2. **Botão Geral "Importar programas":** Localizado acima dos grupos. Ao clicar, abre o painel deslizante direito (`.side-panel`) no modo Importar.
   - O operador arrasta arquivos da lista do painel lateral e os solta (drop) diretamente sobre o grupo de ponto zero desejado na área de trabalho.
   - Fallback: se soltar em área neutra, os programas são associados ao ponto zero selecionado na lateral.

### 4.2 Arrastar e Soltar (Drag-and-Drop)
- **Drag-and-Drop Interno:** Permite mover arquivos entre os grupos de pontos zero arrastando a linha do arquivo. Ao soltar no novo grupo, a associação é atualizada instantaneamente e a contagem dos grupos recalculada.
- **Reordenação:** Permite reordenar linhas de arquivos dentro de um mesmo grupo por arrasto vertical.
- **Feedback de Drop Zone:** Ao arrastar um arquivo sobre a área de trabalho, o grupo sob o cursor ganha uma borda tracejada ou fundo destacado (`rgba(232, 93, 4, 0.08)`) indicando que está pronto para receber a queda.

---

## 5. Gaveta de Configurações do Programa (`.exprow-expand`)

Clicar na seta de expansão na linha do arquivo abre um accordion animado (`.exprow-expand`) diretamente abaixo da linha correspondente, deslocando os itens de baixo suavemente.

> ⚠️ **DECISÃO DE UX V4.0:** Apenas uma gaveta inline pode ficar aberta por vez na área de trabalho para evitar ruído visual. Os campos de configuração salvam e aplicam alterações de forma reativa e imediata (**on-blur** ou **no clique**). O botão no rodapé da gaveta atua exclusivamente como **"Fechar"** (toggle), e não como salvar/confirmar.

### 5.1 Campos e Controles da Gaveta
A ordem e os componentes seguem os padrões do Design System:

1. **Seletor de Ponto Zero (Barra de Botões):**
   - Grupo de botões horizontais compactos: `[G54] [G55] [G56] [G57] [+]`.
   - O botão correspondente ao grupo atual fica ativo em laranja.
   - Clicar em outro botão move o programa imediatamente para o respectivo grupo na área de trabalho, fechando a gaveta e focando no item no novo local.
2. **Ferramenta (T) e Compensação (H):**
   - Campos de formulário lado a lado.
   - Escolher um número de ferramenta (ex: `T5`) define automaticamente a compensação respectiva (ex: `H5`). O operador pode reescrever ou apagar o H depois, se necessário.
3. **RPM (Rotação por Minuto):**
   - Campo numérico interativo. O sistema identifica e pré-preenche a rotação original. Se houver múltiplos RPMs diferentes detectados no mesmo arquivo, exibe um aviso de conflito de RPM com ação para unificar.
4. **Refrigeração (M7 / M8 / M9):**
   - Grupo exclusivo (radio-buttons estilizados) com as opções:
     - `M7` (Ar comprimido)
     - `M8` (Fluido)
     - `M9` (Desligado)
5. **Rotação de Programa (G68 Abstraído):**
   - Toggle switch para ligar/desligar a rotação.
   - Quando ligado, exibe campo numérico para Ângulo e botões de Sentido (Direita / Esquerda).
6. **"Aplicar em todos":**
   - Cada uma das seções (T/H, RPM, Refrigeração e Rotação) possui um botão de texto discreto "Aplicar em todos".
   - Ao ser clicado, aplica aquela configuração específica para **todos os programas pertencentes ao mesmo grupo de Ponto Zero**.

---

## 6. Indicadores, Chips e Badges de Status (Padrão v4.0)

As alterações planejadas e os estados de integridade são refletidos na coluna horizontal de chips e badges da linha do programa (`.nm-line`), usando estritamente o modelo de 5 estados da alteração e badges de conclusão do FlowNC v4.0.

### 6.1 Chips de Alteração (`.chip` / `.aviso`)
As edições geram chips com altura de 24px com ícone correspondente e rótulo truncado em até 20 caracteres:
- **Substituir:** Laranja (`--accent`)
- **Inserir:** Verde (`--ok`)
- **Renomear:** Azul (`--info`)
- **Remover:** Vermelho (`--err`)
- **Aviso (`.aviso.warn` / `.aviso.err`):** Tons de amarelo/âmbar ou vermelho. Substituem o chip correspondente no caso de anomalia (ex: código de busca não encontrado ou conflitos). O aviso herda as ações rápidas ✎ (corrigir) e ✕ (remover) do chip.
- **Overflow Controlado (`+N`):** Caso o espaço horizontal seja limitado, os chips colapsam em um botão de contagem `.chip-more` (`+N`), que ao ser clicado abre um popover vertical com os chips ocultados. Avisos críticos de erro nunca colapsam.

### 6.2 Badges de Conclusão por Programa (`.edited-mark`)
- **`.planned` (Neutro):** Mostra a quantidade de alterações configuradas pendentes (ex: `3 alt`).
- **`.done` (Verde com ✓):** Exibido nos programas que participaram da execução bem-sucedida, sem erros.
- **`.partial` (Âmbar com `n/m`):** Exibido se a execução foi concluída, mas com avisos de não-conformidade (ex: bloco não encontrado).
- **`.warn-badge` (Vermelho/Âmbar):** Badge circular com a contagem de avisos graves (ex: `⚠ 1`) colocado logo antes do nome do programa na linha.

---

## 7. Execução e Fluxo de Confirmar

### 7.1 Botão Executar
O botão principal **"Executar"** no rodapé (`.resumo-bar`) fica desabilitado até que haja pelo menos uma alteração planejada. Ao clicar:
1. **Modal de Confirmação (`#modal-confirm`):** Exibe um resumo do impacto ("X alterações serão aplicadas em Y programas"). O modal possui checkboxes para selecionar quais grupos de Ponto Zero devem ser aplicados (padrão: todos marcados).
2. **Modal de Progresso (`#modal-progress`):** Simula a gravação atômica por 1.5s, exibindo barra de progresso e o status "Gravando e verificando integridade...".
3. **Modal de Relatório (`#modal-report`):** Exibe o resultado da gravação por arquivo. Ao fechar o relatório:
   - Os programas continuam na área de trabalho.
   - As tags de alteração pendente somem.
   - Os badges `.edited-mark` correspondentes mudam para o estado `.done` (✓ verde) ou `.partial` (âmbar).

---

## 8. Estados Visuais Obrigatórios

O mockup HTML deve simular obrigatoriamente os seguintes estados de interface para fins de avaliação de UX:

1. **Ponto Zero Vazio:** Quando o grupo não tem programas, exibe uma mensagem centralizada: *"Nenhum programa neste ponto zero. Arraste arquivos aqui ou use os botões de importação."*
2. **Carregando/Importando:** Exibe linhas em estado de skeleton loader ou com spinner discreto durante a adição de arquivos.
3. **Conflito de RPM:** Na gaveta, quando múltiplos RPMs são achados no arquivo original, exibe uma mensagem em âmbar com um botão de ação rápida "Unificar Rotação".
4. **Conflito de Nome / Colisão:** Quando um programa é configurado para ser renomeado para um nome que colide com outro, exibe um banner de alerta vermelho bloqueante (`.blocker-banner`) e desabilita o botão Executar.
