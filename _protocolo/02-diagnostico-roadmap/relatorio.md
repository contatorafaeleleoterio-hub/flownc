# Diagnóstico e Roadmap (Fase 2)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Diagnóstico e Roadmap estruturados, aguardando gate de validação.
> **Objetivo:** Definir as prioridades de design, interação e simulação para o mockup experimental.

---

## 1. Severidade dos Problemas Mapeados

Identificamos os pontos necessários de alteração e as lacunas a preencher na cópia do painel visual (`docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html`) para atender à especificação.

### Classe de Severidade:
- **Crítica:** Funcionalidades de layout estrutural ou interface que definem o fluxo principal da feature.
- **Alta:** Interações fundamentais de manipulação (drag-and-drop, importação, modais de fechamento).
- **Média:** Ações de produtividade e facilidades (reuso, replicação em lote).
- **Baixa:** Detalhes estéticos, micro-animações acessórias ou textos de apoio.

---

## 2. Roadmap de Implementação

Abaixo estão detalhados os 8 itens identificados para a refatoração do painel agrupado, classificados por severidade, esforço e risco.

### Item 01 — Nova Estrutura de Layout e Divisão de Colunas (`.lote-work`)
- **Problema:** A área de trabalho atual do explorer exibe apenas uma tabela plana e linear de arquivos.
- **Impacto:** Impossibilita o agrupamento e a divisão dos programas de acordo com seus respectivos pontos zero.
- **Solução proposta:** Refatorar a `.lote-work` para incluir uma sub-barra lateral `.offset-sidebar` (esquerda, largura de ~200px) e uma área de tabela à direita contendo os grupos de pontos zero delimitados por cabeçalhos `.offset-group-hd` e divisores visuais claros.
- **Prioridade:** Crítica.
- **Esforço estimado:** Médio.
- **Risco:** Baixo.

### Item 02 — Gaveta Inline de Configurações (`.exprow-expand` / Detalhe)
- **Problema:** Ausência de controles específicos de configuração individual por arquivo adequados à especificação do Ponto Zero.
- **Impacto:** O operador não consegue ajustar ferramenta (T), compensação (H), RPM, refrigeração e rotação do programa.
- **Solução proposta:** Reconstruir o conteúdo da gaveta inline `.exprow-expand` sob a linha do arquivo contendo um formulário baseado nos tokens de UI do DS (botões de ponto zero, inputs numéricos compactos, radio buttons M7/M8/M9 e toggle de rotação).
- **Prioridade:** Crítica.
- **Esforço estimado:** Alto.
- **Risco:** Baixo.

### Item 03 — Sincronização de Scroll e Navegação Lateral
- **Problema:** Falta de integração de navegação entre a sub-lateral de pontos zero e os grupos de arquivos correspondentes na visualização.
- **Impacto:** Dificuldade de se orientar e navegar em lotes longos com muitos arquivos.
- **Solução proposta:** Implementar em JavaScript a sincronização bidirecional: clicar em um ponto zero rola a tabela até o cabeçalho do grupo; rolar a tabela atualiza automaticamente o destaque do ponto zero ativo na lateral usando IntersectionObserver ou cálculo de scroll.
- **Prioridade:** Alta.
- **Esforço estimado:** Baixo.
- **Risco:** Baixo.

### Item 04 — Importação de Programas (Fluxo Rápido e Geral)
- **Problema:** O painel em produção usa bridge Python para carregar arquivos. No mockup de front-end estático, o import deve ser simulado.
- **Impacto:** Sem simulação de import, não é possível testar o layout de grupos vazios ou em crescimento.
- **Solução proposta:** Desenvolver lógica em JS para simular a importação de novos programas ao clicar em `📁+` (direto no grupo) ou arrastar arquivos do painel direito de importação, injetando novos arquivos mockados.
- **Prioridade:** Alta.
- **Esforço estimado:** Médio.
- **Risco:** Baixo.

### Item 05 — Drag-and-Drop de Arquivos (Movimentação e Reordenação)
- **Problema:** Não há suporte para mover programas entre pontos zero de forma direta na tabela.
- **Impacto:** Mudar um programa de ponto zero exigiria sempre abrir a gaveta e interagir com formulário, gerando fricção.
- **Solução proposta:** Implementar a API de Drag-and-Drop do HTML5 nas linhas `.exprow` para permitir que o usuário arraste um arquivo de um grupo e o solte em outro grupo (atualizando o estado visual e os contadores), com feedback visual de drop-zone ativa.
- **Prioridade:** Alta.
- **Esforço estimado:** Alto.
- **Risco:** Médio (pode introduzir instabilidades no scroll/layout se não for muito bem calibrado).

### Item 06 — Coreografia e Fluxo do Botão Executar (Modais)
- **Problema:** O botão "Executar" no rodapé e seus modais associados de confirmação, progresso e relatório precisam ser adaptados para a simulação dos grupos.
- **Impacto:** Falta de feedback do resultado e quebra da percepção de integridade.
- **Solução proposta:** Alterar o clique de "Executar" para abrir o modal de confirmação onde o operador seleciona quais grupos aplicar. O modal de progresso rodará uma simulação e o relatório final listará os resultados, atualizando os badges de conclusão (`.done` / `.partial`) nas linhas ao fechar.
- **Prioridade:** Alta.
- **Esforço estimado:** Médio.
- **Risco:** Baixo.

### Item 07 — Criação Dinâmica de Pontos Zero
- **Problema:** Os pontos zero estão estáticos e restritos aos iniciais.
- **Impacto:** Restringe o uso operacional se o operador precisar de uma coordenada extra.
- **Solução proposta:** Adicionar comportamento ao botão `[+]` na sub-lateral e na gaveta inline para criar dinamicamente novos pontos zero (G58, G59, etc.) que aparecem na lista lateral e criam um grupo vazio correspondente na tabela.
- **Prioridade:** Média.
- **Esforço estimado:** Baixo.
- **Risco:** Baixo.

### Item 08 — Replicação "Aplicar em Todos" nos Parâmetros
- **Problema:** Falta de atalho para replicar configurações em arquivos vizinhos do mesmo grupo.
- **Impacto:** Fricção no setup se o operador tiver que ajustar 15 programas manualmente de forma idêntica.
- **Solução proposta:** Desenvolver em JS a ação do botão "Aplicar em todos" ao lado de cada parâmetro na gaveta inline, copiando o valor correspondente para todos os programas no mesmo grupo de ponto zero.
- **Prioridade:** Média.
- **Esforço estimado:** Baixo.
- **Risco:** Baixo.

---

## Checklist de Saída da Fase 2
- [x] Severidade de cada item classificada claramente.
- [x] Roadmap possui todos os 6 campos estruturados para cada um dos 8 itens.
- [ ] Confirmação do usuário/mestre do roadmap de priorização para prosseguir.
