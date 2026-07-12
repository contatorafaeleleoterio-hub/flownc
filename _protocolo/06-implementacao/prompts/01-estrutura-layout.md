# Prompt de Implementação — Etapa 01
## Funcionalidade: Estrutura HTML/CSS do Layout e Divisão de Colunas (Item 01)

> **Status:** Pronto para execução.
> **Alvo:** `docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html`

---

## 1. Contexto e Objetivo
O objetivo desta etapa é reestruturar o contêiner `.lote-work` da tela de Edições em Lote (`#sc-lote`) para adotar o layout de duas colunas: uma sub-lateral vertical de coordenadas (Ponto Zero) à esquerda e a tabela do explorer de arquivos à direita, agrupando os programas por suas respectivas coordenadas e incluindo os cabeçalhos/divisores visuais de cada grupo.

---

## 2. Especificação Técnica e Modificações

### 2.1 CSS (Fundações e Layout)
Adicionar as seguintes regras CSS dentro do bloco `<style>` existente no arquivo HTML:

- `.lote-work`: Deve ser configurado como flexbox horizontal (`display: flex; flex-direction: row; gap: 0;`).
- `.offset-sidebar`: Sub-lateral à esquerda com largura de `200px`, fundo `--bg-surface`, borda direita `1px solid var(--border-color)`, preenchimento vertical de `16px 12px` e rolagem vertical independente se necessário.
- `.offset-card`: Elemento de card interativo com altura de `40px` ou `44px`, layout flexbox horizontal para alinhar o nome da coordenada (ex: G54) em negrito e a contagem de arquivos (ex: 15) em pílula neutra. O estado `.active` ganha borda esquerda `3px solid var(--accent)` e fundo leve.
- `.offset-group-hd`: Divisor e cabeçalho de grupo posicionado como `sticky` no topo da tabela, contendo o chevron rotativo para colapso, o título do ponto zero com contagem e os botões rápidos `📁+` e `Adicionar`.

### 2.2 HTML (Estrutura Física)
- Inserir a tag `<aside class="offset-sidebar" id="offset-sidebar">` contendo os cards iniciais de ponto zero (G54, G55, G56, G57) e o botão `+` de adicionar.
- Colocar o `<aside>` dentro de `<div class="lote-work">`, precedendo o contêiner `.file-list-wrap` (que será a coluna da direita com a tabela).

### 2.3 JavaScript (Estado e Renderização de Grupos)
- Ajustar os dados simulados dos arquivos (`files` ou `programs`) para incluir a propriedade `ponto_zero` (ex: `"G54"`, `"G55"`).
- Alterar a função de renderização da lista de arquivos (ex: `renderFiles` ou `renderFileList`) para:
  1. Agrupar os arquivos por seu respectivo `ponto_zero`.
  2. Para cada ponto zero (mesmo os vazios), renderizar um contêiner `.offset-group`.
  3. Dentro do `.offset-group`, renderizar o cabeçalho `.offset-group-hd` contendo as informações do grupo e botões de ação.
  4. Logo abaixo, listar as linhas dos programas correspondentes (`.exprow`), respeitando o grid de 6 colunas do design system.

---

## 3. Critérios de Aceitação e Validação
- [ ] A sub-lateral `.offset-sidebar` aparece de forma correta à esquerda da tabela de arquivos.
- [ ] Os divisores de grupo `.offset-group-hd` são renderizados entre as listas de arquivos de cada ponto zero.
- [ ] O layout permanece perfeitamente responsivo e alinhado ao Design System v4.0.0.
- [ ] Um grupo vazio (ex. G56) exibe de forma clara a mensagem de estado vazio correspondente.
