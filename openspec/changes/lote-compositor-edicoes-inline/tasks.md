## 1. Compositor — aba "Trocar código" compacta

- [x] 1.1 Em `compositor_v4.py::_build_swap`, remover o vão vertical (ajustar/remover os `addStretch(1)` das colunas e a política de tamanho da página) para a aba ocupar só a altura dos rótulos + dropdowns.
- [x] 1.2 Revisar `_ajustar_altura_aba` para a aba ativa "Trocar código" encolher de fato, sem herdar a altura da aba "Inserir bloco".
- [x] 1.3 Conferir visual: a área de troca fica compacta e a lista de edições ganha espaço (comparar com mockup v4).

## 2. Cartão de edição — lista de programas inline (acordeão)

- [x] 2.1 Em `lote_screen.py::_EdicaoCard`, adicionar área filha expansível (`QWidget` abaixo da linha principal), `visible=False` por padrão, com a lista de programas (nome monoespaçado + botão ✕/desfazer por linha), largura total.
- [x] 2.2 Trocar `_abrir_programas` por um toggle que alterna `setVisible` da área e o caret (▾/▴); remover a classe `_ProgramasPopup`.
- [x] 2.3 Migrar a lógica de risca/desfazer e `restantes()` para a área inline; efetivar `programas_alterados` ao **recolher** a área.
- [x] 2.4 Em `_render_lote`, preservar o índice do cartão expandido para não fechar o acordeão em re-render (ou evitar re-render completo na remoção inline, só atualizando a contagem).
- [x] 2.5 Atualizar a contagem "N programas ▾" do cartão ao efetivar remoções.

## 3. Balanceamento dos painéis

- [x] 3.1 Em `lote_screen.py::__init__`, inverter o `stretch` dos painéis para favorecer o direito (Lote de edições) — esquerda `stretch=8`, direita `stretch=13`.
- [x] 3.2 Conferir que o painel Programas estreito ainda mostra nome/data/tamanho legíveis (ProgramListV4).

## 4. Configurações salvas (fluxo + visual)

- [x] 4.1 Em `compositor_v4.py`, adicionar `troca_atual() -> Edicao | None` que lê origem/destino/remover dos campos (None se incompleto).
- [x] 4.2 Em `config_store.py`, `save_config(nome, edicao)` salvar **uma** troca (swap); `load_config` retornar a primeira troca, aceitando o formato antigo (lista).
- [x] 4.3 Em `lote_screen.py::_on_salvar_config`, salvar a troca atual do compositor (avisar se não houver troca preenchida) em vez do lote inteiro.
- [x] 4.4 Em `lote_screen.py::_carregar_config`, carregar a troca nos campos do compositor (`compositor.carregar_edicao`), sem inserir cartão na lista; deixar a aba "Trocar código" ativa.
- [x] 4.5 Em `style.qss`, estilizar o `QMenu` de "Abrir configuração" (fundo claro v4, texto escuro, hover) — corrigir o fundo preto que esconde os nomes.

## 5. Estilo (QSS)

- [x] 5.1 Em `style.qss`, estilizar os novos objectNames da área expansível (linhas de programa, botão ✕/desfazer) para combinar com o cartão (sem visual de popup).

## 6. Verificação

- [x] 6.1 Rodar `ruff` e `mypy` (core: testes de `config_store` ajustados ao novo contrato) sem regressões.
- [x] 6.2 Rodar `pytest` no venv `flownc/.venv` (suite verde — 186 testes).
- [ ] 6.3 Smoke manual: expandir/recolher cartão (riscar/desfazer + contagem); aba de troca compacta; painel direito mais largo; salvar uma troca, abrir e ver os campos preenchidos; seletor de configurações legível.
