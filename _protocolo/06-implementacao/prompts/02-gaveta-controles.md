# Prompt de Implementação — Etapa 02
## Funcionalidade: Estilização e Componentes da Gaveta Inline (Item 02)

> **Status:** Pronto para execução.
> **Alvo:** `docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html`

---

## 1. Contexto e Objetivo
Esta etapa consiste em reestruturar a gaveta inline `.exprow-expand` que desliza sob a linha do arquivo na tabela do explorer. Atualmente, ela exibe apenas o detalhe dos chips de alteração. Vamos adaptá-la para exibir o painel completo de configuração de coordenadas e parâmetros do programa (Ponto Zero, T/H, RPM, Refrigeração e Rotação do G68) seguindo o Design System v4.0.0.

---

## 2. Especificação Técnica e Modificações

### 2.1 CSS (Controles do Formulário)
Adicionar no bloco `<style>` do HTML os seguintes estilos para os controles de formulário da gaveta:

- `.offset-btn-group`: Grupo de botões de ponto zero `[G54] [G55] [G56] [G57] [+]`. Devem ser botões pequenos (`32px` ou `36px` de altura/largura), fonte mono, espaçamento mínimo de `4px`. O botão selecionado recebe a classe `.on` (laranja).
- `.radio-segb`: Container de seleção exclusiva para refrigeração `[M7] [M8] [M9]`. Fundo `--surface-3` ou borda `--border`, com botões internos `.radio-segb__btn` que alternam a classe `.active` (laranja) no clique.
- `.rotation-fields`: Container oculto por padrão (`display: none` ou `height: 0; overflow: hidden;`) para os campos de ângulo e sentido. Deve abrir com transição deslizante curta (`slideDown`) quando o toggle de rotação for ativado.
- **Estrutura de Linha de Campos:** Usar layout flexbox horizontal (`display: flex; gap: var(--sp-16); align-items: flex-start; flex-wrap: wrap;`) para dispor os blocos de campos com rótulos (`.flbl`) discretos acima de cada controle.

### 2.2 JavaScript (HTML da Gaveta)
Na função `renderFiles()`, onde a gaveta inline `detail.innerHTML` é gerada:
- Substituir o conteúdo HTML interno para renderizar o formulário completo de parâmetros.
- O formulário deve ler os valores correspondentes de cada arquivo:
  - **Ponto Zero:** Barra de botões `[G54] [G55] [G56] [G57] [+]`.
  - **Ferramenta & Compensação:** Inputs numéricos compactos preenchidos com os valores ativos no arquivo (ex: `f.t_value` e `f.h_value` no estado do objeto do arquivo, ou valores padrão se vazios).
  - **RPM:** Input numérico preenchido com a rotação ativa (`f.rpm_value`). Se houver conflito simulado, exibir a faixa de aviso âmbar.
  - **Refrigeração (M7/M8/M9):** Botões segmentados estilizados refletindo a seleção ativa (`f.m_value` - padrão `M9`).
  - **Rotação:** Toggle switch (checkbox estilizado) e campos de Ângulo (`f.rot_angle`) e Sentido (`f.rot_dir`).
  - **"Aplicar em todos":** Links discretos `.linkbtn` para replicar o parâmetro específico em outros programas do grupo.
- Manter o botão "Fechar" no rodapé para fechar o accordion.

---

## 3. Critérios de Aceitação e Validação
- [ ] Clicar no chevron ou na linha do programa abre a gaveta inline exibindo o formulário de parâmetros completo.
- [ ] O layout dos botões e inputs segue rigorosamente o Design System do FlowNC ( IBM Plex Sans/Mono, cores coerentes, gaps corretos).
- [ ] O toggle de rotação exibe/oculta dinamicamente os campos de ângulo e sentido.
