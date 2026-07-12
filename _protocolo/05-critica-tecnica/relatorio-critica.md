# Relatório de Crítica Técnica (Fase 5)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Crítica Técnica concluída.
> **Foco:** Avaliação de viabilidade, usabilidade e simplificação de rotinas de desenvolvimento do mockup.

---

## 1. Avaliação Crítica das Perguntas de Controle

### 1.1 Quais decisões são discutivelmente ruins?
A implementação de reordenação fina de arquivos *dentro* do mesmo grupo via Drag-and-Drop nativo do HTML5. Em tabelas dinâmicas longas sem bibliotecas externas de movimentação complexas (como SortableJS), o Drag-and-Drop nativo do navegador para ordenação fina de elementos de tamanhos variáveis costuma apresentar falhas visuais de repintura e exige escrita excessiva de JavaScript para cálculo de posições.

### 1.2 Onde existem riscos técnicos ou de produto?
**Risco de Espaço Útil de Tela (Responsividade):** Em telas menores ($\le 1080px$), a adição da sub-lateral de Offsets `.offset-sidebar` (mesmo compactada em ~200px de largura) espremerá o espaço horizontal útil da tabela de arquivos. O grid de 6 colunas do explorer poderá sofrer quebra de texto ou truncamento excessivo.

### 1.3 Onde há complexidade desnecessária?
- O suporte a drag-and-drop direto do Windows Explorer para o navegador é complexo no mockup estático e exige manipulação do evento de drop de arquivos, o que não agrega valor crítico à simulação de usabilidade que o usuário quer homologar nesta etapa de design e interações.
- A reordenação de arquivos dentro do mesmo grupo. Na vida real, a ordem de execução segue a ordem de fixação das peças e o operador dificilmente precisa mudar a sequência fina na hora, apenas o Ponto Zero associado.

### 1.4 O usuário final pode ficar confuso em algum ponto?
**Deslocamento Súbito ao Mudar de Grupo:** Quando o operador clica em um botão de Ponto Zero dentro da gaveta inline (ex. alterando de G54 para G55), a linha do arquivo some de seu grupo original e aparece no grupo de destino. Se o grupo de destino estiver fora da área visível da tela, o operador terá a sensação de que o arquivo "desapareceu" ou foi excluído acidentalmente.

### 1.5 Existe alternativa mais simples ou mais robusta?
- **Para a Navegação:** Em vez de arrasto de linha para reordenação fina dentro do grupo, o drag-and-drop interno será limitado estritamente a **mover arquivos entre grupos de ponto zero**. O movimento será feito arrastando a linha do arquivo sobre o cabeçalho de outro grupo de ponto zero.
- **Para a Perda de Foco:** Ao trocar o ponto zero do programa na gaveta, o JavaScript executará um fade-out curto na linha, moverá o item de grupo no estado da memória e fará uma rolagem suave automática da tabela (`scrollIntoView`) até a nova posição do arquivo no grupo de destino, aplicando um brilho temporário `--accent` de 1s para o operador reatar o foco visual no item.

### 1.6 Existem padrões melhores (bibliotecas, arquiteturas) disponíveis?
Nenhuma biblioteca adicional será introduzida. Toda simulação de movimentação usará JavaScript puro (Vanilla JS) minimalista com listeners de drag HTML5 padrão. Isso reduz o peso e garante que o painel continue 100% offline-first sem dependências de rede.

### 1.7 Existe automação possível que reduz trabalho manual?
O preenchimento automático inteligente do campo de Compensação (H) com base na Ferramenta (T) (ex. digitar T5 preenche H5) e o botão "Aplicar em todos" escopado pelo grupo contêm o maior valor de automação para o operador.

---

## 2. Versão Refinada do Plano e Especificações (O que mudou)

1. **[Mudança] Drag-and-Drop Simplificado:** O drag-and-drop de arquivos será restrito para a ação de mover linhas `.exprow` **entre grupos** (soltando o item sobre o cabeçalho `.offset-group-hd` ou contêiner de outro grupo). A reordenação fina dentro do próprio grupo está **descontinuada** do escopo deste mockup para evitar excesso de código frágil em JS puro.
2. **[Mudança] Responsividade da Sub-lateral:** Em larguras de tela $\le 1080px$, a barra lateral `.offset-sidebar` se recolhe automaticamente em formato de aba estreita de ícones ou é oculta, e um dropdown seletor de ponto zero ativo aparece na barra superior da tabela como alternativa de navegação.
3. **[Mudança] Prevenção de Desorientação:** Ao mudar a coordenada do arquivo através dos botões na gaveta, o sistema fará a rolagem automática suave até a nova posição do arquivo no grupo de destino, aplicando uma animação de pulso laranja para guiar o olhar do operador.
4. **[Mudança] Limitação de Drop Externo:** O drag-and-drop de arquivos vindos do Windows Explorer fica restrito a uma simulação simples (soltar qualquer arquivo do Windows adiciona arquivos mockados genéricos no grupo correspondente).
