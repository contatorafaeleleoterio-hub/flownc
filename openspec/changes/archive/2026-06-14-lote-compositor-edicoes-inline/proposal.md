## Why

Na tela Lote, dois pontos da interface desperdiçam espaço e quebram a leitura:
a área de configuração da troca de código (aba "Trocar código") ocupa altura
muito além do necessário, e a lista de programas de uma edição abre numa
**caixa flutuante** estreita — desconectada da linha do cartão. O operador
quer ver, por padrão, só a lista de edições com a contagem de programas de
cada uma e, ao expandir, ter a própria linha do cartão crescendo para mostrar
os programas (como uma planilha), em vez de um popup pequeno.

## What Changes

- **Compositor — aba "Trocar código" compacta:** reduzir a altura da área dos
  dois dropdowns (origem / destino) para o mínimo necessário, eliminando o vão
  vertical em excesso e liberando área útil no painel direito.
- **Cartão de edição — lista de programas inline (acordeão):** trocar o popup
  flutuante (`_ProgramasPopup`) por uma área que **expande dentro do próprio
  cartão**, ocupando toda a largura da linha e empurrando os cartões seguintes
  para baixo. Recolher volta a linha ao tamanho original, ocultando a lista.
- Manter o comportamento atual de cada item (✕ risca/restaura com "desfazer",
  remoções efetivadas ao recolher) e a contagem do cartão refletindo o total.
- **Balanceamento dos painéis:** inverter a prioridade de largura na tela Lote
  — o painel direito (Lote de edições), onde acontecem configurações, conferência
  e ações, passa a ser o **mais largo**; o painel esquerdo (Programas), que é
  praticamente estático (só seleção de arquivos), fica **mais compacto**.
- **Configurações salvas (redesenho do fluxo):**
  - **Visual:** o seletor de "Abrir configuração" hoje aparece com fundo preto,
    escondendo os nomes. Corrigir para a lista ficar legível.
  - **Comportamento:** uma configuração salva passa a representar **uma troca de
    código** (origem → destino). Ao selecionar, ela **carrega nos campos do
    compositor** ("Código de origem" e "Trocar por") — e **não** vira um cartão
    na lista de edições. O operador então confere, marca os programas e clica
    "+ Adicionar ao lote". "Salvar configuração" passa a salvar a troca montada
    nos campos do compositor (com um nome).

## Capabilities

### New Capabilities
<!-- nenhuma -->

### Modified Capabilities
- `compositor-v4-abas`: a aba "Trocar código" passa a ter altura compacta,
  sem vão vertical em excesso.
- `lote-programas-por-edicao`: a lista de programas de uma edição passa a
  expandir **inline no cartão** (acordeão de largura total) em vez de abrir
  num popup flutuante; e a tela Lote passa a priorizar a largura do painel
  direito (Edição em Lote) sobre o esquerdo (Programas).
- `lote-configuracoes-salvas`: configuração salva passa a ser **uma troca de
  código** que carrega nos campos do compositor (não vira cartão direto); e o
  seletor de "Abrir configuração" fica legível (corrige fundo preto).

## Impact

- `flownc/ui/components/compositor_v4.py` — `_build_swap()` / ajuste de altura
  da aba ativa.
- `flownc/ui/screens/lote_screen.py` — `_EdicaoCard` e remoção/substituição de
  `_ProgramasPopup` por uma seção expansível no cartão; `_render_lote` se
  necessário para preservar o estado expandido.
- `flownc/ui/theme.py` — QSS dos objectNames novos da área expansível e do
  seletor de configurações (corrigir fundo preto do menu/lista).
- `flownc/core/config_store.py` — passa a salvar/ler **uma troca** (swap único).
- `flownc/ui/components/compositor_v4.py` — getter da troca atual dos campos +
  carregar troca nos campos (já existe `carregar_edicao`).
- Sem mudança na lógica de substituição do `core/` (matcher/replacer).
