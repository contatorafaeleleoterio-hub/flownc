# Síntese de Orientações UX para Sistemas de Edição em Lote

> Conjunto de diretrizes extraídas de um ciclo completo de análise e refinamento UX.
> Não referencia nenhum sistema específico — serve como fonte de boas práticas reutilizáveis.

---

## 1. Princípio Fundamental: o Fluxo do Operador Guia a Interface

A interface deve espelhar o fluxo de trabalho real do usuário, na ordem em que ele o executa. Antes de qualquer decisão visual, mapear os passos concretos da tarefa e garantir que a UI os conduza sem desorientar nem bloquear o usuário experiente.

**Aplicações práticas:**
- Identificar a sequência real de etapas e torná-la visível na UI.
- Nunca impor passos obrigatórios extras que o operador já executaria naturalmente.
- Distinguir entre orientação para o iniciante e agilidade para o experiente — a interface serve a ambos simultaneamente.

---

## 2. Hierarquia de Decisão em UX: o que Preservar e o que Descartar

Ao herdar ou refatorar um design existente, separar explicitamente:

- **O que é contrato de design** (design system, tokens, navegação estabelecida) — preservar integralmente.
- **O que é bom apenas como ideia de fluxo** — aproveitar o conceito, descartar o visual.
- **O que representa regressão** — documentar e eliminar ativamente.

Regressão de navegação (remover menus, áreas de acesso, atalhos existentes) é sempre o pior resultado possível — o usuário perde capacidade sem ganhar nada.

---

## 3. Modelo de Seleção: Uma Única Fonte de Verdade

Nunca coexistirem dois mecanismos concorrentes para definir "o que vai ser processado". Dois modelos de seleção criam duas verdades — a pior fonte de erro em sistemas que gravam sem backup ou desfazem com dificuldade.

**Regra:** escolher um modelo (checkbox, carrinho, marcação, seleção múltipla) e aplicá-lo consistentemente em todas as telas que compartilham o mesmo escopo de ação.

A seleção deve ser um **estado único e compartilhado** entre todas as telas que dependem dela.

---

## 4. Botão Desabilitado Deve Explicar o Porquê

Botão cinza mudo é uma falha de UX. O usuário precisa saber **o que falta** para habilitar a ação.

**Padrão:** exibir texto visível ao lado do botão (não apenas tooltip) descrevendo o motivo:
- "Falta marcar pelo menos 1 item"
- "A alteração 2 não tem destinos atribuídos"
- "Nome repetido no item 3 bloqueia a execução"

O feedback deve ser imediato, inline e sem necessidade de interação adicional para ser visto.

---

## 5. Barreira Consciente Antes de Operações Irreversíveis

Em sistemas que gravam sem backup ou cujo desfazer é limitado, um toast que some em segundos não é defesa suficiente.

**Padrão recomendado:**
- Separar o botão de confirmação final, deixando-o visualmente destacado e distante da revisão.
- Exigir um clique deliberado **depois** de o usuário visualizar o impacto real.
- Não exigir digitação nem checkbox — basta que o gesto seja separado e consciente.
- Equilibrar segurança com agilidade: a barreira não deve travar o uso diário.

---

## 6. Navegação Lateral: Gaveta vs. Rail Permanente

**Quando usar gaveta (oculta por padrão):**
- Ambientes onde o espaço de trabalho é o foco principal.
- Quando o usuário navega entre seções, não entre ferramentas simultâneas.
- Comportamento: fechada → conteúdo usa largura total; aberta → empurra o conteúdo (push, não overlay).

**Regras da gaveta:**
- Dois estados apenas: aberta (ícone + rótulo) ou fechada (apenas o gatilho de abertura visível).
- Na primeira execução, abrir expandida para que o usuário descubra as seções disponíveis.
- Lembrar o último estado entre sessões.
- Usar ícone reconhecível + tooltip + atalho de teclado para o gatilho.
- Overlay flutuante é sempre a pior opção: esconde o conteúdo de trabalho e tem custo técnico elevado em ambientes nativos.

---

## 7. Indicador de Progresso: Sutil, Sem Números

Para fluxos com etapas sequenciais, preferir indicador visual contínuo a stepper numerado.

**Padrão recomendado:**
- Barra fina (~4 px) que preenche da esquerda para a direita conforme o estado avança.
- Sem rótulos de etapa, sem números — apenas a progressão visual.
- Read-only: informa o estado, não serve como navegação.
- Diferenciação visual clara entre o indicador de progresso e o menu de navegação.

---

## 8. Divisória Móvel Entre Painéis

Em layouts de duas colunas, substituir proporções fixas por divisória arrastável.

**Padrão:**
- Definir qual coluna é o foco visual padrão (maior e mais evidente).
- Estabelecer largura mínima para cada coluna (nenhuma colapsa a zero).
- Duplo-clique na divisória restaura a proporção padrão.
- Posição lembrada entre sessões.

---

## 9. Espelho em Tempo Real como Fonte de Dados

Quando a UI exibe o estado de um diretório ou fonte externa, preferir sincronização automática a importação manual.

**Implicações:**
- Incluir/remover/alterar itens na fonte original reflete imediatamente na interface.
- Arquivo novo entra desmarcado — nunca incluído automaticamente no escopo.
- Item marcado que desaparece da fonte: desmarcar, remover da lista e notificar discretamente.
- Tratar estados de erro explicitamente: fonte indisponível não apaga a seleção existente — exibe faixa de aviso com botão de nova tentativa.

---

## 10. Estados Explícitos do Painel de Dados

Todo painel que exibe dados de uma fonte externa deve tratar explicitamente:

| Estado | Comportamento |
|---|---|
| Fonte não configurada | CTA para configurar |
| Fonte vazia | Mensagem informativa, sem bloqueio |
| Fonte inacessível | Faixa de erro + "Tentar novamente" + preservar seleção atual |
| Muitos itens | "Voltar ao topo" + densidade compacta |

---

## 11. Busca vs. Navegação por Digitação: Dois Comportamentos Distintos

Coexistem e não se substituem:

- **Campo de busca (filtro):** reduz os itens visíveis aos que correspondem ao termo.
- **Digitação direta (type-ahead):** pula para o item sem filtrar — estilo explorador de arquivos.

O campo de busca visível no cabeçalho torna o type-ahead descobrível para novos usuários.

---

## 12. Acessibilidade: Cor Nunca é o Único Sinal

Nenhuma informação crítica deve ser comunicada exclusivamente por cor.

**Padrões:**
- Seleção: caixinha marcada (+ cor de apoio).
- Estado de erro/atenção: ícone ⚠ + texto descritivo + ação inline — não apenas mudança de cor do elemento.
- Reservar a cor de ação principal (destaque, CTA) exclusivamente para a ação de maior peso na tela.
- Ações secundárias usam estilo neutro/ghost — nunca a cor de destaque.

---

## 13. Foco Visual e Ordem de Tabulação

- Foco visível em todos os controles interativos — sem exceção.
- Ordem de tabulação lógica seguindo o fluxo de trabalho do usuário (da configuração para a execução).
- Atalhos de teclado para as ações mais frequentes, sempre com equivalente por botão visível.

---

## 14. Vocabulário Único na UI

Escolher um termo para cada conceito e mantê-lo em toda a interface visível ao usuário. Sinônimos criam ambiguidade — o usuário não sabe se são a mesma coisa ou coisas diferentes.

Termos técnicos internos (código, identificadores) não precisam seguir a mesma regra — aplicável apenas ao vocabulário da UI.

---

## 15. Cartões de Item: Read-Only com Ações Explícitas

Evitar edição inline em cartões de lista. Preferir:

- Cartão exibindo resumo read-only.
- Ações disponíveis como botões explícitos (Editar / Duplicar / Excluir).
- Editar reabre o compositor com o item carregado — mantém o formulário de edição em local fixo e previsível.
- Excluir usa estilo de perigo diferenciado dos demais botões.

---

## 16. Itens Órfãos Bloqueiam a Execução

Quando um item de configuração perde seus alvos (ex.: uma tarefa sem nenhum destino atribuído), ele não deve ser silenciado.

**Padrão:**
- Destacar o item com cor de atenção + ícone + texto explicativo.
- Exibir dois botões de ação inline: resolver atribuindo alvos OU remover o item.
- Bloquear o CTA principal enquanto houver itens órfãos — com motivo visível ao lado do botão.

---

## 17. Regra do Mockup Primeiro

Nenhum elemento de UI vai ao código sem passar por mockup aprovado.

O mockup de alta fidelidade de uma tela deve cobrir:
- Todos os estados (vazio, carregado, erro, em progresso, desabilitado com motivo).
- Todos os componentes compartilhados entre telas.
- O esqueleto das demais telas em fidelidade suficiente para travar navegação e tokens de design.

O GATE de aprovação é obrigatório antes de qualquer implementação.

---

## 18. Contador de Escopo no Rodapé

Em operações em lote, exibir no rodapé um contador fixo e legível (fonte monoespaçada, tamanho adequado) mostrando quantos itens estão no escopo atual.

- É **escopo**, não previsão de impacto — números honestos.
- O impacto real só é calculado e exibido na etapa de revisão, antes de gravar.

---

## 19. Persistência de Estado entre Sessões

Lembrar entre sessões:
- Tamanho e posição da janela.
- Estado da navegação lateral (aberta/fechada).
- Posição da divisória entre painéis.
- Última aba ou seção ativa.

---

## 20. Ícones: Nunca Emoji nem Fonte de Ícone Não Garantida

Em ambientes nativos (especialmente Windows), emoji e glifos de fontes externas podem não renderizar.

**Padrão:** desenhar ícones via código (ex.: QPainter em Qt, SVG inline em web) — nunca depender de glifo externo para informação funcional.

---

## 21. Microcopy Contextual em Vez de Tutoriais

Textos de orientação devem aparecer no lugar e no momento certos, não em modais de ajuda ou telas de boas-vindas.

**Exemplos de padrão:**
- "Monte a primeira configuração para liberar esta ação."
- "Nenhum item nesta pasta — adicione arquivos para começar."

Curtos, no contexto, dispensáveis após o aprendizado.

---

## 22. Alvo de Tela e Responsividade

Definir explicitamente o alvo de resolução antes do GATE de mockup.

**Para ambientes desktop (1280–1920 px):**
- Em 1280 px: indicadores de progresso viram faixas finas, densidade compacta, rodapé fixo.
- Testar o layout no limite inferior antes de aprovar.

---

*Fim da síntese — 22 orientações reutilizáveis.*
