## Why

O aplicativo FlowNC apresenta algumas divergências visuais e comportamentais em relação ao mockup final aprovado (`painel_final_aprovado.html`), como a edição inline de substituições nos cartões (que adiciona complexidade e diverge do mockup), a falta de um padrão visual unificado para botões de ação (Editar/Duplicar/Excluir) e inconsistências na lista de programas e telas de biblioteca. Esta mudança resolve essas inconsistências, alinhando a experiência do usuário 100% com o mockup e melhorando a usabilidade.

## What Changes

- **Componente de Ação Único:** Implementação de um componente/classe de botão de ação padronizado com ícone + texto (Editar / Duplicar / Excluir) estilizado via QSS, aplicável a cartões de edição, lista de programas e biblioteca de códigos.
- **Cartão de Edição Read-only:** Modificação de `_EdicaoCard` para exibir um resumo puramente de leitura para os três tipos de edição (Swap/Block/Rename). Remoção da edição inline de origem e destino nos cartões de troca de código.
- **Feedback "Em Edição":** Inclusão de um banner superior de feedback "editando", destaque visual do cartão sendo editado e botão "Atualizar" no compositor. O escopo dos programas da edição deve permanecer visível.
- **Lista de Programas (ProgramListV4):** Mudança da ação "Abrir" para "Editar" nos itens de arquivo, remoção definitiva do botão "Excluir" da lista de arquivos (só limpa do lote/lote-scan), e formatação de colunas no estilo Windows Explorer.
- **Biblioteca de Códigos:** Utilização do mesmo botão de lixeira unificado para a ação "Excluir".
- **Contagem de Renomeações no Histórico:** Garantir que o histórico registre e exiba corretamente o número de renomeações realizadas.

## Capabilities

### New Capabilities
- `botao-acao-padrao`: Criação de um componente único de botão de ação com ícone + texto e estilização dedicada via QSS.

### Modified Capabilities
- `lote-programas-por-edicao`: Fim da edição inline nos cartões, adição do feedback de edição com banner/destaque, escopo sempre visível.
- `tela-lote-layout`: Modificações na `ProgramListV4` ("Abrir" -> "Editar", remoção de "Excluir", estilo Explorer).
- `tela-codigos-biblioteca`: Uso da lixeira padronizada para exclusão na biblioteca.
- `tela-historico-restauracao`: Contagem e exibição do histórico de renomeações.

## Impact

- Afeta `flownc/ui/lote_screen.py` (cartões e compositor).
- Afeta `flownc/ui/codigos_screen.py` (botão excluir).
- Afeta `flownc/ui/components/` ou classes utilitárias de botões.
- Afeta `flownc/ui/style.qss`.
- Afeta `flownc/ui/historico_screen.py` (ou onde o histórico é montado/contado).
