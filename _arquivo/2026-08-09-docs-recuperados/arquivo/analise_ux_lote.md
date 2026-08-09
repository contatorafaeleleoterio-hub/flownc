# Análise de UX & Redesenho da Tela de Lote (FlowNC)

Este documento apresenta a análise de usabilidade da tela de **Edição em Lote** do FlowNC, avaliando a hipótese proposta e justificando a solução de design construída no mockup conceitual.

---

## 1. Avaliação da Hipótese de Reorganização
A hipótese sugerida consiste em mover a **configuração das edições para a esquerda (região principal)** e dividir o **painel direito em duas listas empilhadas verticalmente por um divisor móvel (Splitter)**: superior (Arquivos na pasta raiz) e inferior (Arquivos adicionados ao lote).

### Pontos Fortes
1. **Foco Intelectual do Lado Esquerdo:** O cérebro ocidental lê da esquerda para a direita. Colocar as configurações de regras (que exigem raciocínio sobre códigos CNC, abas, inputs e visualização de blocos) na esquerda garante que a primeira área que o usuário visualiza é onde ele irá definir o "coração" da operação.
2. **Separação Conceitual Clara de Arquivos:** No modelo original, a marcação e desmarcação ocorrem na mesma lista. Isso gera medo no operador ("Será que cliquei e marquei aquele arquivo importante sem querer?"). Ter uma lista de **Disponíveis** e uma lista separada de **Lote Ativo (Selecionados)** elimina essa ambiguidade. O usuário tem certeza absoluta de quais arquivos serão editados.
3. **Flexibilidade de Altura (Splitter):** O divisor vertical dinâmico permite que o operador aumente a área dos arquivos originais (para explorar a pasta) ou a área do lote (quando estiver revisando um grande número de arquivos adicionados).

### Limitações da Hipótese e Como Superá-las
1. **Falta de Direcionamento de Fluxo Inicial:** Mesmo reorganizando as colunas, o usuário de primeira viagem ainda pode ficar confuso sobre a ordem das ações se a tela apenas exibir caixas vazias.
   * *Solução:* Implementamos um **Stepper Visual (Guia de Etapas 1, 2, 3)** no topo da interface que acende e se completa conforme o usuário executa as ações.
2. **Restrição de Altura em Telas Pequenas:** Dividir a tela direita ao meio com um Splitter reduz a visualização de listas longas em notebooks de chão de fábrica.
   * *Solução:* Oferecemos suporte para **duplo clique rápido** (para mover arquivos instantaneamente de cima para baixo sem precisar selecionar e clicar no botão) e um design com espaçamento otimizado para maximizar a densidade de informações sem perder a elegância.

---

## 2. Solução Proposta e Implementada (Mockup)
Nossa proposta de design preserva e aprimora a hipótese inicial, adicionando direcionamento visual ativo. O layout foi estruturado com base nas seguintes prioridades de UX:

### A. Fluxo Guiado Linear (Stepper Superior)
Adicionamos um cabeçalho que define e orienta a jornada do operador em 3 passos:
1. **`1. Configurar Edições`** (Painel Esquerdo)
2. **`2. Selecionar Alvos`** (Painel Direito Superior ➔ Inferior)
3. **`3. Conferir & Executar`** (Rodapé de Ação Global)
O estado de cada etapa muda dinamicamente (ativo, inativo, concluído) com base no preenchimento do formulário e adição de arquivos.

### B. Divisão Direita em Lote Ativo ("Carrinho de Compras")
O painel direito funciona de forma intuitiva:
* **Pasta de Origem (Superior):** É a gaveta de arquivos do operador.
* **Lote Ativo (Inferior):** É o carrinho de compras. O operador sabe que tudo que for jogado ali dentro receberá o pipeline de regras definido à esquerda.
* **Mecanismos de Movimentação:**
  * Selecionar vários arquivos ➔ Clicar no botão central **"↓ Incluir Selecionados no Lote"**.
  * **Duplo clique** na linha de qualquer arquivo original joga ele diretamente no lote.
  * Botão de lixeira/remover individual na lista do Lote.

### C. Rodapé com Visibilidade do Status do Processamento
O botão de ação principal **"CONFERIR LOTE"** (em laranja, a cor de execução exclusiva do FlowNC) permanece no rodapé e só é habilitado quando existem:
* **Pelo menos 1 alteração** na receita do lote (esquerda).
* **Pelo menos 1 arquivo** no Lote Ativo (direita inferior).
Enquanto essas condições não são atendidas, o rodapé exibe uma mensagem instrutiva de ajuda ("Defina ao menos 1 alteração e 1 arquivo no lote...").

---

## 3. Como Acessar o Mockup Conceitual
O mockup conceitual interativo em HTML está disponível em:
[novo_lote_UX.html](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/mockups/novo_lote_UX.html)
