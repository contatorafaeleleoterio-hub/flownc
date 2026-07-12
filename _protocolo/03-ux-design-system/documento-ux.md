# Documento de Experiência do Usuário (Fase 3)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Especificação de fluxos e interações de UX consolidada.
> **Foco:** Produtividade do operador, prevenção de erros e clareza de estado no chão de fábrica.

---

## 1. Mapeamento de Fluxos e Redesenho de Interação

### 1.1 Fluxo de Associação e Organização de Arquivos
No modelo tradicional, o operador edita o G-code de cada arquivo para ajustar o ponto zero (G54, G55, etc.). No novo fluxo, a estrutura de pastas e a própria área de trabalho realizam essa divisão.

```mermaid
graph TD
    A[Importar Programas] --> B{Origem?}
    B -->|Botão Geral Importar| C[Abre Painel Lateral Direito]
    B -->|Botão Rápido de Grupo 📁+| D[Seletor de Arquivos do Windows]
    C -->|Arrastar e Soltar| E[Soltar no Grupo de Ponto Zero Desejado]
    C -->|Clique Duplo / Fallback| F[Adiciona ao Ponto Zero Selecionado na Lateral]
    D --> G[Importa direto para o Grupo correspondente]
    E --> H[Visualização Atualizada com Chips e Contadores]
    F --> H
    G --> H
```

#### Justificativa de UX:
Redução drástica na quantidade de cliques. Ao arrastar e soltar diretamente no grupo desejado, o operador executa em um único movimento duas ações: importação e classificação. O botão rápido `📁+` elimina a necessidade de qualquer diálogo extra, pois a intenção de destino já está expressa pelo botão clicado.

---

## 2. Comportamentos de Drag-and-Drop (Mecanismo de Interação)

### 2.1 Drag-and-Drop Interno (Mover entre grupos)
- O usuário clica e segura na linha do programa (`.exprow`), especificamente no nome ou no ícone de arrasto (se houver).
- A linha ganha um estado semitransparente (`opacity: 0.5`) e acompanha o cursor.
- **Feedbacks Visuais de Drop Zone:**
  - Quando a linha arrastada paira sobre a área de outro grupo de Ponto Zero, a borda do cabeçalho ou o contêiner do grupo ganha um contorno laranja tracejado com fundo em opacidade sutil (`rgba(232, 93, 4, 0.08)`).
- Ao soltar a linha:
  - O programa é removido visualmente do grupo original e inserido no grupo de destino.
  - As contagens de programas na barra lateral e nos cabeçalhos dos grupos são recalculadas instantaneamente.
  - A gaveta de configurações correspondente é atualizada (se estivesse aberta, o botão de Ponto Zero ativo muda).

---

## 3. Comportamento da Gaveta Inline de Configuração (`.exprow-expand`)

A gaveta abre em accordion deslizante vertical (`slideDown`, 160ms) abaixo da linha do programa.

### 3.1 Regras de Fricção e Salvamento
- **Não há botão "Salvar" ou "Confirmar" geral na gaveta.** Toda alteração de parâmetro (digitar um número de ferramenta, alterar RPM, clicar em M8 ou ativar rotação) é persistida no estado local do programa imediatamente ao perder o foco (**on-blur**) ou no clique.
- **Feedback Imediato:** Assim que o valor é modificado, a tag/chip correspondente (ex: chip laranja de "Substituir" ou chip verde de "Inserir") aparece na linha do programa na tabela, sinalizando ao operador que há uma alteração planejada ativa para aquele arquivo.
- **Botão "Fechar":** Localizado no rodapé da gaveta. Ele serve exclusivamente para recolher o painel de configurações.

### 3.2 Lógica Inteligente de Preenchimento Automático (T para H)
- Ao digitar um valor no campo **Ferramenta (T)** (ex: `T8`), ao desfocar ou teclar Enter, o sistema preenche automaticamente o campo **Compensação (H)** com o respectivo valor (ex: `H8`).
- O operador é livre para apagar ou alterar o valor do campo H manualmente após o autopreenenchimento (ex: mudando para `H98` ou removendo). O autopreenenchimento só ocorre se o campo H estiver em branco.

---

## 4. Estados de Interface e Tratamento de Erros/Exceções

### 4.1 Estado de Ponto Zero Vazio
Quando um grupo de Ponto Zero (ex. G56) não possui nenhum programa importado, ele não desaparece. Ele permanece listado na lateral e na tabela de arquivos com uma área interna contendo:
- Ícone de pasta aberta desaturado.
- Texto: *"Nenhum programa associado a este ponto zero."*
- Botões de ação direta: `[📁 Importar arquivos]` ou área demarcada para Drag-and-Drop.

### 4.2 Estado de Conflito de RPM
- **Ocorrência:** Quando o sistema varre o arquivo original (simulado) e detecta múltiplos comandos `S` de rotações diferentes.
- **UX Solução:** Dentro da gaveta, exibe um banner de alerta âmbar: *"Aviso: Foram detectadas múltiplas rotações (S) neste arquivo."* acompanhado de um botão de ação `[Unificar Rotação]`. Clicar neste botão define um valor único de RPM que substituirá todas as ocorrências na execução.

### 4.3 Estado de Colisão / Erro de Nome
- **Ocorrência:** Se dois programas no mesmo ou em diferentes grupos forem configurados para serem renomeados com nomes idênticos no disco (ex: ambos como `PECA_01.cnc`).
- **UX Solução:** Um banner vermelho fixo `.blocker-banner` desliza no topo da tabela de arquivos informando a colisão. O botão principal "Executar" no rodapé é desabilitado e recebe um estado opaco indicando o impedimento.
