# Proposta de teste: Painel Explorer Otimizado (MVP)

> Documento de contexto e intenção — não é uma especificação para implementação imediata. Serve de entrada para a próxima etapa: investigação, cruzamento com documentação e produção de um plano de execução (ver prompt de encaminhamento associado a este documento).

## 1. Tarefa

Usar como base o mockup **[01-MOCKUP-EXPLORER.html](01-MOCKUP-EXPLORER.html)** (nesta mesma pasta). Copiar esse painel para uma pasta nova, dedicada a este teste — *"Painel Explorer Otimizado"* — e trabalhar sobre essa cópia, sem alterar o original.

**Referência complementar:** existe uma segunda versão do painel de configuração, mais completa, com todas as variações de código possíveis, organizadas por categoria em ordem alfabética (arquivo de referência externo: `01-MOCKUP-EXPLORER_completo.html`). Dessa segunda versão, usar **apenas** a parte de configuração por intenção — o formato **"Setup"** (ligar/desligar rotação, fluido, ferramenta, rotação de peça etc.). Todo o restante desse arquivo deve ser desconsiderado; ele serve só para completar a seção de Setup, que no mockup base ainda está simplificada (estava em fase de teste).

A partir desses dois materiais, propor uma ideia de **painel interativo mínimo e prático** — um MVP simples, viável de construir em um dia, já funcional para executar a função central de alteração de códigos.

## 2. Contexto do painel atual

O painel Explorer tem uma aba de exploração (nos moldes do Explorer do Windows, mas mais inteligente), que lista os programas e destaca funções relevantes, incluindo pré-visualização de código. Tem também calculadora, menus laterais e outras ferramentas de apoio.

Quando o operador precisa alterar um código, ele vai para uma segunda sessão — a Área de Trabalho — onde há dois formatos de edição:

1. **Setup** — o operador escolhe, por meio de opções específicas, a intenção que quer aplicar ao programa (ex.: ligar/desligar rotação, ligar fluido, trocar ferramenta, rotação de peça), e o painel converte essa escolha em código — sem precisar digitar ou substituir nada manualmente.
2. **Por código** — edição manual, com quatro funções: **Substituir código**, **Inserir bloco**, **Renomear programa** e **Remover código**.

Além disso, existe uma sessão que replica um bloco de notas — o **Editor 2D** — com o funcionamento básico de qualquer editor de texto padrão (essa função já é validada no mercado e não precisa ser recriada, apenas replicada), acrescida de recursos que aumentam a velocidade de edição (realce de sintaxe, pesquisa rápida, ir para linha, desfazer, vigia de alteração externa). As funções básicas de um editor de texto são obrigatórias; os recursos extras do Editor 2D são desejáveis, mas não indispensáveis.

Hoje o sistema, como um todo, é bastante complexo: várias telas, menus ainda não implementados, ferramentas de suporte diversas (calculadora etc.) que agregam ao produto de forma geral.

## 3. Objetivo do MVP

Criar um **Editor CNC** — ferramenta voltada ao setor de usinagem (máquinas fresadoras CNC), para tratar programas gerados que precisam de ajuste antes de rodar na máquina. A prioridade, em ordem, é:

1. **Velocidade** — agilizar a edição e a verificação dos programas.
2. **Clareza** — o operador entende o que está fazendo.
3. **Redução de erros** — consequência direta dos dois pontos acima.

O Editor 2D não deve ter a "trava" de um bloco de notas comum: precisa ser mais rápido, e seu diferencial é permitir configurar por intenção (Setup) em vez de só digitar/substituir código.

## 4. O que é obrigatório no MVP

Levando em conta todo o contexto e decisões já tomadas no sistema, o MVP deve remover toda a complexidade e retirar funções, menus e ferramentas que não sirvam diretamente ao objetivo acima. O resultado deve ter o **mínimo possível de telas**, priorizando velocidade e clareza.

**Três funções são obrigatórias e não podem ficar de fora:**

1. **Lista/visualizador de programas** — nos moldes de um explorador de arquivos, com pré-visualização de código (diferencial já decidido, que nenhum concorrente conhecido oferece).
2. **Editor 2D básico** — com as ferramentas padrão de qualquer editor de texto/bloco de notas.
3. **Setup (configuração por intenção)** — o operador escolhe a intenção e o painel converte isso em código.

Qualquer outro elemento que apoie o funcionamento dessas três funções pode ser incluído, desde que da forma mais simples possível. Tudo o que não contribuir diretamente para essas três funções e para o objetivo do MVP deve ser retirado e listado como **fora de escopo** desta primeira versão.
