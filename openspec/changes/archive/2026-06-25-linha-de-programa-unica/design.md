## Context

O aplicativo exibe informações de arquivos (nome, data, tamanho) no painel de programas do Lote e no acordeão de programas em cada cartão de edição. Atualmente, a renderização dessas linhas é duplicada, o que pode levar a inconsistências visuais e comportamentais.

## Goals / Non-Goals

**Goals:**
- Criar um componente unificado `FileRow` herdando de `QFrame` em um módulo dedicado `ui/components/file_row.py`.
- Suportar a parametrização de elementos visíveis (checkbox, chips, tipo de ação como editar/remover/nenhuma) para atender aos diferentes consumidores.
- Substituir a implementação no painel de programas (`ProgramListV4`) e no acordeão dos cartões de edição (`_EdicaoCard`).

**Non-Goals:**
- Não alterar a lógica de persistência de arquivos ou dados de edição.
- Não alterar o design visual estabelecido no mockup, mantendo a responsividade existente.

## Decisions

- **Localização do componente:** Criar o arquivo `flownc/ui/components/file_row.py` para isolar a definição do componente `FileRow` e suas funções auxiliares de formatação de tamanho e data, promovendo o reúso.
- **Parametrização:** A classe `FileRow` aceitará parâmetros de inicialização:
  - `checkbox_visible: bool = True`
  - `chips_visible: bool = True`
  - `action_type: str = "edit"` (valores: `"edit"`, `"delete"`, `"none"`)
- **Estilo QSS:** O componente continuará a usar o `ObjectName("FileRow")` para manter a compatibilidade com os estilos existentes definidos em `style.qss`.

## Risks / Trade-offs

- **[Risco] Inconsistência de layout no acordeão** → O acordeão do cartão hoje exibe apenas o nome e o botão de remover. A introdução de `FileRow` com colunas de data/tamanho pode ocupar muito espaço horizontal se as colunas não forem ocultadas.
- **[Mitigação]** Configurar o `FileRow` no acordeão com `checkbox_visible=False`, `chips_visible=False` e `action_type="delete"`, e também garantir que possamos ocultar as colunas de data/tamanho se necessário através de `set_cols_visible(False)`.
