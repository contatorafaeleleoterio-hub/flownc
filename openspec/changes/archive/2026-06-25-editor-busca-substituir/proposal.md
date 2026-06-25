## Why

O editor do FlowNC possui um layout de busca e substituição fragmentado em três toolbars separadas e controles dispersos, o que causa poluição visual e ineficiência. Além disso, o bug I11 impede que a localização funcione de forma confiável (por inertes de feedback de arquivos grandes ou falhas na recuperação do texto do combo editável) e o bug I1 faz com que avisos de inserção de blocos transbordem por falta de tamanho fixo de aviso e `wordWrap`. Esta alteração redesenha a interface de busca/substituição do editor unificando-a em uma barra única e compacta, além de corrigir esses bugs e organizar melhor as ações de salvar.

## What Changes

- **Redesenho do Painel do Editor**:
  - Consolidação das barras de busca/substituição em uma barra única de busca compacta (campo "Localizar", setas anterior/próxima, contador `n/N`, campo "Substituir por", botão "Substituir" [para a ocorrência atual] e "Substituir todos").
  - Descontinuação do botão "Um a um" separado e de sua stepbar inline complexa. O botão "Substituir" agora assume o papel de substituir a ocorrência atual destacada e avançar para a próxima.
  - Movimentação do botão "➕ Inserir bloco" para uma área separada (fora da barra de busca e substituição).
  - Reposicionamento do botão "Salvar" (`EdSave`) e "Salvar como…" do cabeçalho global (`head`) para uma barra de ferramentas própria, alinhada à esquerda, colada imediatamente acima da caixa de texto do editor. Os botões de Desfazer/Refazer e Voltar permanecem no cabeçalho.
- **Correção do Bug I11 (Localizar não funciona)**:
  - Garantir o correto funcionamento da busca, garantindo que o texto digitado ou selecionado no combo de busca seja corretamente lido (tratando fallbacks de `_combo_code`) e atualizado.
  - Garantir feedback visível e contraste adequado no `OccurrenceHighlighter`.
- **Correção do Bug I1 (Aviso transborda)**:
  - Definir altura mínima/máxima fixas e ativar quebra de linha automática (`wordWrap`) para a caixa de aviso/mensagem no painel de inserção de bloco.

## Capabilities

### New Capabilities
<!-- None -->

### Modified Capabilities
- `localizador-no-editor`: Redesenhar o localizador e a barra de ferramentas em uma barra única e compacta, descontinuar o "Um a um" em favor do botão "Substituir" integrado que avança, e mover "Inserir bloco" para área separada.

## Impact

- `flownc/ui/editor_panel.py`: Redesenho completo de `_build_ui`, atualização de `_on_find_text_changed`, `_navigate_to`, remoção da stepbar inferior inline e implementação do fluxo simplificado de substituição. Ajuste da área de aviso em `_InserirBlocoDialog`.
- `flownc/ui/style.qss`: Ajustar estilos da nova barra única, do botão salvar reposicionado e do realce de ocorrências para melhor contraste.
- `flownc/tests/test_ui_smoke.py`: Atualização de referências de widgets e fluxos de teste afetados pela remoção do botão "Um a um" e mudança de toolbars.
