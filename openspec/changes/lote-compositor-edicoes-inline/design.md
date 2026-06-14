## Context

Tela Lote (`flownc/ui/screens/lote_screen.py`) + compositor
(`flownc/ui/components/compositor_v4.py`). Hoje a aba "Trocar código" usa
`QHBoxLayout` com dois `LibDropdown` e a aba é dimensionada por
`_ajustar_altura_aba()`, que ainda deixa um vão vertical visível. A lista de
programas de cada edição abre via `_ProgramasPopup` (um `QFrame` `Qt.Popup`
flutuante de largura fixa 260px), aberto em `_EdicaoCard._abrir_programas`.

## Goals / Non-Goals

**Goals:**
- Aba "Trocar código" com altura mínima (sem vão vertical sobrando).
- Lista de programas da edição expandindo **dentro do cartão**, largura total,
  empurrando os cartões seguintes — recolher volta ao tamanho original.
- Preservar o comportamento de remoção com "desfazer" e a efetivação ao
  recolher; contagem do cartão e botão refletem o total.

**Non-Goals:**
- Mudar a lógica de dados das edições (`Edicao`, escopo de programas).
- Alterar a aba "+ Inserir bloco" ou outros cartões/telas.
- Refatorar `core/`.

## Decisions

1. **Acordeão no cartão (substitui o popup).** `_EdicaoCard` ganha uma área
   filha (`QWidget` "ProgExpand") abaixo da linha principal, `visible=False`
   por padrão. O botão "N programas ▾" passa a alternar `setVisible` dessa área
   (caret ▾/▴) em vez de instanciar `_ProgramasPopup`. Como a área é filha do
   cartão e o cartão está num `QVBoxLayout` vertical, expandir aumenta a altura
   do cartão e empurra os de baixo naturalmente. `_ProgramasPopup` é removido.
2. **Construir a lista uma vez.** As linhas de programa (nome + ✕/desfazer) são
   montadas na construção do cartão dentro da área expansível; o toggle só
   mostra/esconde. As remoções (riscado) são efetivadas no
   `programas_alterados` ao **recolher** (ou ao re-render), mantendo a semântica
   atual de "efetiva ao fechar".
3. **Preservar estado expandido no re-render.** `_render_lote` recria os
   cartões; para não fechar o acordeão que o usuário abriu ao editar um
   programa, guardar o índice expandido e reabrir após o re-render (ou evitar
   re-render completo na remoção inline, atualizando só a contagem).
5. **Balanceamento dos painéis.** Hoje `LoteScreen.__init__` usa `stretch=11`
   (esquerda/Programas) e `stretch=9` (direita/Lote). Inverter para favorecer a
   direita (ex.: 8 / 13). Mudança só nos `addWidget(..., stretch=)`, sem mexer
   na estrutura dos painéis.

6. **Configurações salvas = uma troca, carregada nos campos.**
   - `config_store.save_config(nome, edicao)` passa a receber **uma** `Edicao`
     de troca (swap) e gravar só ela; mantém `schema_version` e o campo
     `edicoes` como lista de 1 para compat de leitura.
   - `config_store.load_config(nome)` retorna a primeira troca (swap); aceita
     formato antigo (lista) pegando a primeira `swap`.
   - `LoteScreen._on_salvar_config`: lê a troca atual do compositor (novo getter
     `CompositorV4.troca_atual() -> Edicao | None`) e salva; avisa se não houver
     troca preenchida.
   - `LoteScreen._carregar_config`: chama `compositor.carregar_edicao(swap)`
     (já existe) em vez de `set_edicoes`; não mexe na lista de edições.
   - **Menu legível:** o `QMenu` de "Abrir configuração" hoje herda fundo preto.
     Estilizar `QMenu`/itens no `theme.py` (fundo claro v4, texto escuro, hover),
     ou trocar por um seletor já estilizado. Decisão: estilizar o `QMenu`.

4. **Compositor compacto.** No `_build_swap`, remover o `addStretch(1)` das
   colunas que infla a altura e/ou fixar a página de troca à altura natural dos
   dropdowns; revisar `_ajustar_altura_aba` para a aba ativa encolher de fato.

## Risks / Trade-offs

- **Re-render fechando o acordeão:** mitigado pela decisão 3 (preservar índice
  expandido) — risco de piscar; aceitável.
- **Altura do scroll de edições:** com várias edições expandidas a lista fica
  alta; o `QScrollArea` existente já cobre isso (rolagem vertical).
- **QSS:** novos objectNames ("RcProgExpand", linhas) precisam de estilo no
  `theme.py` para não herdarem visual de popup; baixo risco.
