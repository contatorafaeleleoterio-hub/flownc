"""Smoke tests da GUI (headless / offscreen) — estrutura v4 (rail + 4 telas).

Cobrem o maestro do v4: topo global (`TopBar`) + barra lateral (`RailWidget`) +
`QStackedWidget` com as 4 telas-lugar (Lote, Editor, Códigos, Histórico) e a
navegação entre elas. Os fluxos de cada tela são cobertos por testes próprios à
medida que cada tela é construída (Blocos 3+).
"""
from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6")

from PySide6.QtWidgets import QApplication  # noqa: E402

from ui.components import RailWidget, TopBar  # noqa: E402
from ui.components.program_list_v4 import ProgramListV4  # noqa: E402
from ui.main_window import (  # noqa: E402
    TELA_CODIGOS,
    TELA_EDITOR,
    TELA_HISTORICO,
    TELA_LOTE,
    TELA_VERIFICACAO,
    MainWindow,
)
from ui.screens import (  # noqa: E402
    CodigosScreen,
    EditorScreen,
    HistoricoScreen,
    LoteScreen,
    VerificacaoScreen,
)


@pytest.fixture(scope="module")
def app() -> QApplication:
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        return existing
    return QApplication([])


@pytest.fixture()
def win(app: QApplication) -> MainWindow:
    w = MainWindow()
    w.resize(1200, 700)
    w.show()
    app.processEvents()
    return w


# ============ estrutura / componentes ============


def test_componentes_v4_instanciam_isolados(app: QApplication) -> None:
    """Cada peça do v4 importa e instancia sem depender das demais."""
    assert RailWidget() is not None
    assert TopBar() is not None
    assert LoteScreen() is not None
    assert EditorScreen() is not None
    assert CodigosScreen() is not None
    assert HistoricoScreen() is not None


def test_icon_flowmark_renderiza(app: QApplication) -> None:
    """A marca FlowNC do rail desenha sem erro em tamanhos pequenos (18–24px)."""
    from ui.icons import icon_pixmap

    for size in (18, 20, 24):
        pm = icon_pixmap("flowmark", size, "#5AA9E6")
        assert not pm.isNull()
        assert pm.size().width() == size and pm.size().height() == size


def test_rail_instancia_com_marca(app: QApplication) -> None:
    """O rail monta com os 3 lugares ativos do contrato (Edição), sem exceção.

    Códigos e Histórico saíram do menu (decisão 2026-06-25): acessam-se de dentro
    da tela de Lote, não pelo rail.
    """
    rail = RailWidget()
    assert rail is not None
    assert set(rail._botoes) == {TELA_LOTE, TELA_EDITOR, TELA_VERIFICACAO}


def test_maestro_monta_estrutura_v4(win: MainWindow) -> None:
    """Topo + rail + pilha de 5 telas na ordem fixa; Lote ativa por padrão."""
    assert isinstance(win._top, TopBar)
    assert isinstance(win._rail, RailWidget)
    assert win._stack.count() == 5
    assert win._stack.currentIndex() == TELA_LOTE
    assert isinstance(win._stack.widget(TELA_LOTE), LoteScreen)
    assert isinstance(win._stack.widget(TELA_EDITOR), EditorScreen)
    assert isinstance(win._stack.widget(TELA_CODIGOS), CodigosScreen)
    assert isinstance(win._stack.widget(TELA_HISTORICO), HistoricoScreen)
    assert isinstance(win._stack.widget(TELA_VERIFICACAO), VerificacaoScreen)


# ============ navegação pelo rail ============


def test_rail_sinal_troca_tela(win: MainWindow) -> None:
    """Emitir tela_mudou troca o widget central (conexão maestro)."""
    win._rail.tela_mudou.emit(TELA_HISTORICO)
    assert win._stack.currentIndex() == TELA_HISTORICO
    win._rail.tela_mudou.emit(TELA_LOTE)
    assert win._stack.currentIndex() == TELA_LOTE


def test_rail_clique_nos_botoes_troca_tela(win: MainWindow) -> None:
    """Clicar em cada lugar ativo do rail (3 do contrato) leva à tela certa."""
    for idx in (TELA_LOTE, TELA_EDITOR, TELA_VERIFICACAO):
        win._rail._botoes[idx].click()
        assert win._stack.currentIndex() == idx


def test_lote_abre_codigos_e_historico(win: MainWindow) -> None:
    """Códigos e Histórico são acessados pelos botões da tela de Lote."""
    win._lote.abrir_codigos.emit()
    assert win._stack.currentIndex() == TELA_CODIGOS
    win._lote.abrir_historico.emit()
    assert win._stack.currentIndex() == TELA_HISTORICO


def test_rail_bolinha_editor_liga_desliga(win: MainWindow) -> None:
    """A bolinha de alteração não salva no botão Editor liga e desliga."""
    win._rail.set_editor_dirty(True)
    assert win._rail._dot.isVisible()
    win._rail.set_editor_dirty(False)
    assert not win._rail._dot.isVisible()


# ============ tela Lote · painel Programas ============


def _criar_programas(tmp_path, n: int = 2) -> list:
    paths = []
    for i in range(n):
        p = tmp_path / f"O{i}.nc"
        p.write_text("M8\n", encoding="utf-8")
        paths.append(p)
    return paths


def test_program_list_estado_vazio(app: QApplication) -> None:
    """Sem programas: mostra o estado vazio e esconde a lista; nada marcado."""
    pl = ProgramListV4()
    assert not pl._empty.isHidden()
    assert pl._scroll.isHidden()
    assert pl.get_marcados() == []


def test_program_list_renderiza_linhas(app: QApplication, tmp_path) -> None:
    pl = ProgramListV4()
    pl.set_programs(_criar_programas(tmp_path, 2))
    assert len(pl._rows) == 2
    assert pl._empty.isHidden()
    assert not pl._scroll.isHidden()
    assert pl._chip.text() == "0 de 2 marcados"


def test_program_list_marcar_atualiza_chip(app: QApplication, tmp_path) -> None:
    pl = ProgramListV4()
    pl.set_programs(_criar_programas(tmp_path, 2))
    pl._rows[0].toggled.emit()  # clique na primeira linha
    assert {p.name for p in pl.get_marcados()} == {"O0.nc"}
    assert pl._chip.text() == "1 de 2 marcados"


def test_program_list_marcar_todos(app: QApplication, tmp_path) -> None:
    pl = ProgramListV4()
    pl.set_programs(_criar_programas(tmp_path, 3))
    pl._toggle_all()
    assert len(pl.get_marcados()) == 3
    assert pl._btn_all.text() == "Desmarcar todos"
    pl._toggle_all()
    assert pl.get_marcados() == []
    assert pl._btn_all.text() == "Marcar todos"


def test_program_list_add_nao_duplica(app: QApplication, tmp_path) -> None:
    pl = ProgramListV4()
    progs = _criar_programas(tmp_path, 2)
    pl.add_programs(progs)
    assert len(pl._rows) == 2
    pl.add_programs(progs)  # mesmos arquivos
    assert len(pl._rows) == 2


def test_lote_screen_integra_program_list(win: MainWindow) -> None:
    lote = win._stack.widget(TELA_LOTE)
    assert isinstance(lote, LoteScreen)
    assert isinstance(lote.program_list, ProgramListV4)


# ============ tela Lote · compositor com abas (Bloco 4) ============


def test_compositor_tem_quatro_abas_e_botao_unico(app: QApplication) -> None:
    """Compositor: 4 abas do contrato + 1 botão desabilitado de início."""
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    assert c.tabs.count() == 4
    assert c.tabs.tabText(0) == "Substituir"
    assert c.tabs.tabText(1) == "Inserir"
    assert c.tabs.tabText(2) == "Renomear"
    assert c.tabs.tabText(3) == "Remover"
    assert not c.btn_add.isEnabled()  # sem campos preenchidos


def test_compositor_swap_habilita_so_com_origem_e_destino(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.set_marcados([Path("O1.nc")])  # ≥1 programa marcado é pré-requisito
    c.drop_origem.set_value("M8")
    assert not c.btn_add.isEnabled()  # falta destino
    c.drop_destino.set_value("M08")
    assert c.btn_add.isEnabled()


def test_compositor_sem_programa_marcado_nao_habilita(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.drop_origem.set_value("M8")
    c.drop_destino.set_value("M08")
    assert not c.btn_add.isEnabled()  # campos ok, mas nenhum programa marcado
    assert c.btn_add.toolTip() == "Marque ao menos 1 programa"
    c.set_marcados([Path("O1.nc")])
    assert c.btn_add.isEnabled()


def test_compositor_remover_aba_propria_emite_swap_vazio(app: QApplication) -> None:
    """A aba Remover (índice 3) emite um swap com destino vazio + remover=True."""
    from ui.components.compositor_v4 import CompositorV4, Edicao

    c = CompositorV4()
    c.set_marcados([Path("O1.nc")])
    c.tabs.setCurrentIndex(3)
    c.drop_remover.set_value("M9")
    assert c.btn_add.isEnabled()
    recebidas: list[Edicao] = []
    c.adicionar.connect(recebidas.append)
    c._emit_add()
    assert len(recebidas) == 1
    ed = recebidas[0]
    assert ed.tipo == "swap" and ed.remover and ed.origem == "M9" and ed.destino == ""


def test_compositor_emite_edicao_com_programas_e_limpa(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4, Edicao

    c = CompositorV4()
    c.set_marcados([Path("O1.nc"), Path("O2.nc")])
    recebidas: list[Edicao] = []
    c.adicionar.connect(recebidas.append)
    c.drop_origem.set_value("M8")
    c.drop_destino.set_value("M08")
    c._emit_add()
    assert len(recebidas) == 1
    assert recebidas[0].tipo == "swap"
    assert (recebidas[0].origem, recebidas[0].destino) == ("M8", "M08")
    # snapshot dos programas marcados no momento de adicionar
    assert {Path(p).name for p in recebidas[0].programas} == {"O1.nc", "O2.nc"}
    assert c.drop_origem.value() == ""  # compositor limpa após adicionar


def test_compositor_aba_inserir_exige_texto(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.set_marcados([Path("O1.nc")])
    c.tabs.setCurrentIndex(1)
    assert not c.btn_add.isEnabled()  # textarea vazia
    c.ins_texto.setPlainText("G68 R90.\nG54")
    assert c.btn_add.isEnabled()  # texto + âncora G54 (padrão)


def test_compositor_inserir_posicoes_combo(app: QApplication) -> None:
    """Verifica se as 3 opções de inserção (início, fim e após código) geram as edições corretas."""
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.set_marcados([Path("O1.nc")])
    c.tabs.setCurrentIndex(1)  # Inserir
    c.ins_texto.setPlainText("G68")

    # 1. No início (index 0)
    c.ins_pos.setCurrentIndex(0)
    assert c.btn_add.isEnabled()
    ed1 = c._montar_edicao()
    assert ed1 is not None
    assert ed1.tipo == "ins" and ed1.modo == "line" and ed1.linha == 0

    # 2. No final (index 1)
    c.ins_pos.setCurrentIndex(1)
    assert c.btn_add.isEnabled()
    ed2 = c._montar_edicao()
    assert ed2 is not None
    assert ed2.tipo == "ins" and ed2.modo == "line" and ed2.linha == 999999

    # 3. Após um código (index 2)
    c.ins_pos.setCurrentIndex(2)
    c.drop_ancora.set_value("G54")
    assert c.btn_add.isEnabled()
    ed3 = c._montar_edicao()
    assert ed3 is not None
    assert ed3.tipo == "ins" and ed3.modo == "code" and ed3.codigo == "G54"

    # Após um código - limpando a âncora (deve desabilitar)
    c.drop_ancora.set_value("")
    assert not c.btn_add.isEnabled()


def test_compositor_rename_exige_exatamente_um_marcado(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.tabs.setCurrentIndex(2)  # aba Renomear
    assert not c.btn_add.isEnabled()  # 0 marcados
    c.set_marcados([Path("1234.nc"), Path("5678.nc")])
    assert not c.btn_add.isEnabled()  # 2 marcados
    c.set_marcados([Path("1234.nc")])
    assert c.btn_add.isEnabled()  # exatamente 1 + nome sugerido válido


def test_compositor_rename_nome_invalido_bloqueia(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.tabs.setCurrentIndex(2)
    c.set_marcados([Path("1234.nc")])
    c.rn_nome.setText("a/b")
    c._refresh_add()
    assert not c.btn_add.isEnabled()


def test_compositor_rename_monta_edicao_e_auto_incrementa(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4, Edicao

    c = CompositorV4()
    c.tabs.setCurrentIndex(2)
    c.set_marcados([Path("1234.nc")])
    assert c.rn_nome.text() == "1"          # prefixo vazio + contador inicial 1
    recebidas: list[Edicao] = []
    c.adicionar.connect(recebidas.append)
    c._emit_add()
    assert len(recebidas) == 1
    ed = recebidas[0]
    assert ed.tipo == "rename"
    assert ed.novo_nome == "1"
    assert {Path(p).name for p in ed.programas} == {"1234.nc"}
    assert c._rn_counter == 2               # auto-incremento


def test_compositor_rename_continua_de_numero_customizado(app: QApplication) -> None:
    from ui.components.compositor_v4 import CompositorV4

    c = CompositorV4()
    c.tabs.setCurrentIndex(2)
    c.set_marcados([Path("X.nc")])
    c.rn_nome.setText("100")
    c._emit_add()
    assert c._rn_counter == 101             # deriva do nome usado (termina em dígitos)


def test_lote_screen_adicionar_cria_cartao(app: QApplication) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    lote._on_adicionar(Edicao(tipo="swap", origem="M8", destino="M08"))
    assert len(lote.get_edicoes()) == 1
    assert lote._chip.text() == "1 edição"


def test_lote_screen_conflito_mesma_origem(app: QApplication) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    lote._on_adicionar(Edicao(tipo="swap", origem="M8", destino="M08"))
    lote._on_adicionar(Edicao(tipo="swap", origem="M8", destino="M09"))
    assert lote._chip.text() == "! 1 conflito"
    assert lote._chip.property("estado") == "warn"


def test_lote_screen_rename_conflito_nome_repetido(app: QApplication) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    lote._on_adicionar(Edicao(tipo="rename", novo_nome="1", programas=("a/1234.nc",)))
    lote._on_adicionar(Edicao(tipo="rename", novo_nome="1", programas=("a/5678.nc",)))
    assert lote._chip.property("estado") == "warn"


def test_lote_screen_excluir_renumera(app: QApplication) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    lote._on_adicionar(Edicao(tipo="swap", origem="M8", destino="M08"))
    lote._on_adicionar(Edicao(tipo="swap", origem="G54", destino="G55"))
    lote._on_excluir(0)
    assert len(lote.get_edicoes()) == 1
    assert lote.get_edicoes()[0].origem == "G54"


def test_lote_screen_duplicar_preserva_tipo(app: QApplication) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    lote._on_adicionar(Edicao(tipo="ins", texto="G54", modo="code", codigo="G54"))
    lote._on_duplicar(0)
    assert len(lote.get_edicoes()) == 2
    assert all(e.tipo == "ins" for e in lote.get_edicoes())


def test_lote_screen_cta_regra_habilitacao(app: QApplication) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    assert not lote._cta.isEnabled()  # sem edição
    # edição SEM programas no conjunto: continua desabilitado
    lote._on_adicionar(Edicao(tipo="swap", origem="M8", destino="M08"))
    assert not lote._cta.isEnabled()
    # uma segunda edição com programas não basta: a primeira ainda está vazia
    lote._on_adicionar(
        Edicao(tipo="swap", origem="G54", destino="G55", programas=("O1.nc",)))
    assert not lote._cta.isEnabled()
    lote._on_excluir(0)  # remove a edição sem programas
    assert lote._cta.isEnabled()  # toda edição restante tem ≥1 programa


def test_lote_card_mostra_contagem_de_programas(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    progs = _criar_programas(tmp_path, 2)
    lote.program_list.set_programs(progs)
    lote._on_adicionar(
        Edicao(tipo="swap", origem="M8", destino="M08",
               programas=(str(progs[0]), str(progs[1]))))
    assert lote.program_list._entry_widgets[0].row._chips_lay.count() > 0
    assert lote.program_list._entry_widgets[1].row._chips_lay.count() > 0


def test_lote_card_remover_programa_via_popup(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    progs = _criar_programas(tmp_path, 1)
    lote.program_list.set_programs(progs)
    lote._on_adicionar(
        Edicao(tipo="swap", origem="M8", destino="M08", programas=(str(progs[0]),)))
    
    entry = lote.program_list._entry_widgets[0]
    entry.row.chip_clicked.emit(0)
    entry.detail.btn_del.click()
    assert len(lote.get_edicoes()) == 0


def test_lote_card_edicao_compositor_atualiza(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    paths = _criar_programas(tmp_path, 1)
    lote.program_list.set_programs(paths)
    lote._on_adicionar(
        Edicao(tipo="swap", origem="M8", destino="M08", programas=(str(paths[0]),)))
    
    entry = lote.program_list._entry_widgets[0]
    entry.row.chip_clicked.emit(0)
    entry.detail.btn_edit.click()
    assert lote._editing_idx == 0
    assert lote.compositor.btn_add.text() == "Atualizar"
    # Altera no compositor
    lote.compositor.drop_origem.set_value("G54")
    # Clica em atualizar (simula clique)
    lote.compositor.btn_add.click()
    assert lote.get_edicoes()[0].origem == "G54"
    assert lote._editing_idx is None


def test_program_list_botao_desmarcar_habilitacao(app: QApplication, tmp_path) -> None:
    pl = ProgramListV4()
    pl.set_programs(_criar_programas(tmp_path, 2))
    assert not pl._btn_clear.isEnabled()  # nada marcado
    pl._rows[0].toggled.emit()
    assert pl._btn_clear.isEnabled()
    pl._btn_clear.click()
    assert pl.get_marcados() == []
    assert not pl._btn_clear.isEnabled()


def test_lote_screen_cta_emite_conferir(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    disparos: list[bool] = []
    lote.conferir_solicitado.connect(lambda: disparos.append(True))
    lote._on_adicionar(Edicao(tipo="swap", origem="M8", destino="M08"))
    p = tmp_path / "O1.nc"
    p.write_text("M8\n", encoding="utf-8")
    lote.program_list.set_programs([p])
    lote.program_list._rows[0].toggled.emit()
    lote._cta.clicado.emit()
    assert disparos == [True]


# ============ varredura do lote + modais (Blocos 5/6) ============


def test_scan_lote_encadeia_e_conta(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao
    from ui.lote_scan import scan_lote
    from ui.modals.conferencia_modal import programas_texto

    p1 = tmp_path / "O1.NC"
    p1.write_text("N10 G54\nN20 M8\nN30 M8\nN40 M30\n", encoding="utf-8")
    p2 = tmp_path / "O2.NC"
    p2.write_text("N10 G55\nN20 M9\nN30 M30\n", encoding="utf-8")
    edic = [
        Edicao(tipo="swap", origem="M8", destino="M08"),
        Edicao(tipo="ins", texto="G68 R90.", modo="code", codigo="G54"),
    ]
    scan = scan_lote(edic, programas_texto([p1, p2]))
    assert scan.total_trocas == 2
    assert scan.programas_com_bloco == 1
    assert scan.programas_afetados() == 1  # só O1 muda
    assert scan.sem_efeito() == []


def test_scan_lote_escopo_por_edicao(app: QApplication, tmp_path) -> None:
    """Cada edição só atinge os programas do seu próprio conjunto."""
    from ui.components.compositor_v4 import Edicao
    from ui.lote_scan import scan_lote
    from ui.modals.conferencia_modal import programas_texto

    p1 = tmp_path / "O1.NC"
    p1.write_text("N10 M8\n", encoding="utf-8")
    p2 = tmp_path / "O2.NC"
    p2.write_text("N10 M8\n", encoding="utf-8")
    # a edição só vale para O1.NC, embora O2.NC também tenha M8
    edic = [Edicao(tipo="swap", origem="M8", destino="M08", programas=(str(p1),))]
    scan = scan_lote(edic, programas_texto([p1, p2]))
    assert scan.total_trocas == 1  # só O1 conta
    assert scan.finais["O1.NC"] == "N10 M08\n"
    assert scan.finais["O2.NC"] == "N10 M8\n"  # fora do escopo: intocado
    # denominador "por programa" reflete o escopo (1 programa), não a união
    assert len(scan.resultados[0].por_programa) == 1


def test_publicacao_respeita_escopo_por_edicao(app: QApplication, tmp_path) -> None:
    """A gravação só altera os programas do conjunto de cada edição."""
    from ui.components.compositor_v4 import Edicao
    from ui.lote_scan import scan_lote
    from ui.modals.conferencia_modal import programas_texto
    from ui.modals.publicacao_modal import PublicacaoModal

    p1 = tmp_path / "O1.NC"
    p1.write_text("N10 M8\n", encoding="utf-8")
    p2 = tmp_path / "O2.NC"
    p2.write_text("N10 M8\n", encoding="utf-8")
    edic = [Edicao(tipo="swap", origem="M8", destino="M08", programas=(str(p1),))]
    scan = scan_lote(edic, programas_texto([p1, p2]))
    modal = PublicacaoModal(scan, edic, [p1, p2], "cfg")
    entrada, erros = modal._publicar()
    assert erros == []
    assert entrada is not None
    assert entrada.programas == 1  # só O1 gravado
    assert "M08" in p1.read_text(encoding="utf-8")
    assert p2.read_text(encoding="utf-8") == "N10 M8\n"  # O2 intocado


def test_conferencia_modal_botao_por_estado(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao
    from ui.modals.conferencia_modal import ConferenciaModal, programas_texto

    p = tmp_path / "O1.NC"
    p.write_text("N10 M8\nN20 M8\n", encoding="utf-8")
    edic = [Edicao(tipo="swap", origem="M8", destino="M08")]
    modal = ConferenciaModal(edic, programas_texto([p]))
    assert modal._btn_pub.isEnabled()
    assert "Publicar — 2 trocas" in modal._btn_pub.text()


def test_conferencia_modal_total_zero_desabilita(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao
    from ui.modals.conferencia_modal import ConferenciaModal, programas_texto

    p = tmp_path / "O1.NC"
    p.write_text("N10 G54\n", encoding="utf-8")
    edic = [Edicao(tipo="swap", origem="M8", destino="M08")]  # M8 não existe
    modal = ConferenciaModal(edic, programas_texto([p]))
    assert not modal._btn_pub.isEnabled()
    assert modal._btn_pub.text() == "Nada a publicar"


def test_publicacao_modal_grava_sem_backup(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao
    from ui.lote_scan import scan_lote
    from ui.modals.conferencia_modal import programas_texto
    from ui.modals.publicacao_modal import PublicacaoModal

    p = tmp_path / "O1.NC"
    p.write_text("N10 M8\nN20 M8\n", encoding="utf-8")
    edic = [Edicao(tipo="swap", origem="M8", destino="M08")]
    scan = scan_lote(edic, programas_texto([p]))
    modal = PublicacaoModal(scan, edic, [p], "cfg")
    entrada, erros = modal._publicar()
    assert erros == []
    assert entrada is not None
    assert entrada.trocas == 2
    assert entrada.programas == 1
    assert "M08" in p.read_text(encoding="utf-8")
    assert "M8\n" not in p.read_text(encoding="utf-8")
    # gravação atômica + SHA-256, sem nenhuma pasta de backup criada
    assert not hasattr(entrada, "backup")
    assert list(tmp_path.glob("_backup_orig_*")) == []


def test_config_store_round_trip(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core import config_store
    from ui.components.compositor_v4 import Edicao

    monkeypatch.setattr(app_paths, "configs_dir", lambda: tmp_path / "configs")
    # Configuração = UMA troca de código (sem programas).
    edic = Edicao(tipo="swap", origem="G54", destino="G55", programas=("X.nc",))
    config_store.save_config("Mudar ponto zero", edic)
    assert config_store.list_configs() == ["Mudar ponto zero"]
    assert config_store.config_exists("Mudar ponto zero")
    carregada = config_store.load_config("Mudar ponto zero")
    assert carregada.tipo == "swap"
    assert (carregada.origem, carregada.destino) == ("G54", "G55")
    assert carregada.programas == ()  # programas nunca persistem


def test_config_store_sobrescrever(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core import config_store
    from ui.components.compositor_v4 import Edicao

    monkeypatch.setattr(app_paths, "configs_dir", lambda: tmp_path / "configs")
    config_store.save_config("cfg", Edicao(tipo="swap", origem="M8", destino="M9"))
    config_store.save_config("cfg", Edicao(tipo="swap", origem="G54", destino="G55"))
    carregada = config_store.load_config("cfg")
    assert carregada.origem == "G54" and carregada.destino == "G55"
    assert config_store.list_configs() == ["cfg"]  # não duplica arquivo


def test_config_store_nome_invalido(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core import config_store
    from ui.components.compositor_v4 import Edicao

    monkeypatch.setattr(app_paths, "configs_dir", lambda: tmp_path / "configs")
    with pytest.raises(config_store.ConfigError):
        config_store.save_config(
            "../escapar", Edicao(tipo="swap", origem="G54", destino="G55"))


def test_config_store_multitipo_round_trip(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core import config_store
    from ui.components.compositor_v4 import Edicao

    monkeypatch.setattr(app_paths, "configs_dir", lambda: tmp_path / "configs")

    # 1. Bloco (ins)
    edic_ins = Edicao(tipo="ins", texto="G68 R90.", modo="code", codigo="G54", linha=10)
    config_store.save_config("Modelo Bloco", edic_ins)
    carregada_ins = config_store.load_config("Modelo Bloco")
    assert carregada_ins.tipo == "ins"
    assert carregada_ins.texto == "G68 R90."
    assert carregada_ins.modo == "code"
    assert carregada_ins.codigo == "G54"
    assert carregada_ins.linha == 10

    # 2. Renomear (rename)
    edic_rn = Edicao(tipo="rename", novo_nome="O1234")
    config_store.save_config("Modelo Nome", edic_rn)
    carregada_rn = config_store.load_config("Modelo Nome")
    assert carregada_rn.tipo == "rename"
    assert carregada_rn.novo_nome == "O1234"


def test_config_store_migracao_leve(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core import config_store
    import json

    monkeypatch.setattr(app_paths, "configs_dir", lambda: tmp_path / "configs")
    configs_dir = tmp_path / "configs"
    configs_dir.mkdir(parents=True, exist_ok=True)

    # Caso A: Lista JSON crua na raiz (legado antigo)
    legado_lista = [
        {
            "tipo": "swap",
            "origem": "M3",
            "destino": "M5",
            "remover": False
        }
    ]
    with open(configs_dir / "cfg_lista.json", "w", encoding="utf-8") as f:
        json.dump(legado_lista, f)

    carregada_lista = config_store.load_config("cfg_lista")
    assert carregada_lista.tipo == "swap"
    assert carregada_lista.origem == "M3"
    assert carregada_lista.destino == "M5"

    # Caso B: Dicionário sem schema_version (objeto antigo)
    legado_obj = {
        "nome": "cfg_obj",
        "edicoes": [
            {
                "tipo": "swap",
                "origem": "G54",
                "destino": "G55",
                "remover": False
            }
        ]
    }
    with open(configs_dir / "cfg_obj.json", "w", encoding="utf-8") as f:
        json.dump(legado_obj, f)

    carregada_obj = config_store.load_config("cfg_obj")
    assert carregada_obj.tipo == "swap"
    assert carregada_obj.origem == "G54"
    assert carregada_obj.destino == "G55"


def test_historico_screen_estado_vazio_e_linhas(app: QApplication) -> None:
    from core.history_store import PublicacaoEntrada
    from ui.screens import HistoricoScreen

    h = HistoricoScreen()
    assert not h._empty.isHidden()
    h.set_historico([PublicacaoEntrada("12/06 10:00", "fanuc", 2, 3, 2, 1)])
    assert len(h._rows) == 1
    assert h._empty.isHidden()


# ============ tela Editor (Bloco 7) ============


def test_editor_screen_abre_arquivo(app: QApplication, tmp_path) -> None:
    p = tmp_path / "O1.NC"
    p.write_text("N10 G54\nN20 M8\n", encoding="utf-8")
    ed = EditorScreen()
    ed.set_programs([p])
    assert len(ed._rows) == 1
    ed.abrir(p)
    assert ed._atual == p
    assert not ed.panel.isHidden()
    assert ed._empty.isHidden()


def test_editor_screen_dirty_emite_sinal(app: QApplication, tmp_path) -> None:
    p = tmp_path / "O1.NC"
    p.write_text("N10 M8\n", encoding="utf-8")
    ed = EditorScreen()
    estados: list[bool] = []
    ed.dirty_changed.connect(estados.append)
    ed.abrir(p)
    ed.panel.editor.setPlainText("N10 M08\n")
    assert ed.tem_alteracao()
    assert estados and estados[-1] is True


def test_editor_screen_toast_desfazer_restaura(app: QApplication, tmp_path) -> None:
    p = tmp_path / "O1.NC"
    p.write_text("N10 M8\n", encoding="utf-8")
    ed = EditorScreen()
    ed.abrir(p)
    ed.panel.editor.setPlainText("N10 M08\n")
    assert ed.panel.salvar() is True
    assert "M08" in p.read_text(encoding="utf-8")
    ed._on_desfazer()  # restaura o conteúdo anterior ao save no buffer
    assert ed.panel.editor.toPlainText() == "N10 M8\n"


def test_editor_screen_scroll_dirty_undo_redo(app: QApplication, tmp_path) -> None:
    p = tmp_path / "O1.NC"
    p.write_text("N10 G54\nN20 M8\n", encoding="utf-8")
    ed = EditorScreen()
    ed.abrir(p)

    # Reset do scroll e cursor ao abrir
    assert ed.panel.editor.textCursor().position() == 0
    assert ed.panel.editor.horizontalScrollBar().value() == 0
    assert ed.panel.editor.verticalScrollBar().value() == 0

    # Selo de dirty e botões de desfazer/refazer começam desabilitados/ocultos
    assert ed.panel.lbl_dirty.isHidden()
    assert not ed.panel.btn_undo.isEnabled()
    assert not ed.panel.btn_redo.isEnabled()

    # Editando o texto deve habilitar undo e mostrar o selo de alterações não salvas
    ed.panel.editor.insertPlainText("N30 M9\n")
    assert not ed.panel.lbl_dirty.isHidden()
    assert ed.panel.btn_undo.isEnabled()
    assert not ed.panel.btn_redo.isEnabled()

    # Clicar no botão undo deve reverter o texto e desabilitar undo, habilitando redo
    ed.panel.btn_undo.click()
    assert ed.panel.editor.toPlainText() == "N10 G54\nN20 M8\n"
    assert ed.panel.lbl_dirty.isHidden()
    assert not ed.panel.btn_undo.isEnabled()
    assert ed.panel.btn_redo.isEnabled()

    # Clicar no botão redo deve aplicar de novo a alteração
    ed.panel.btn_redo.click()
    assert ed.panel.editor.toPlainText() == "N30 M9\nN10 G54\nN20 M8\n"
    assert not ed.panel.lbl_dirty.isHidden()
    assert ed.panel.btn_undo.isEnabled()
    assert not ed.panel.btn_redo.isEnabled()


# ============ tela Códigos (Bloco 9) ============


def test_codigos_screen_adiciona_e_filtra(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core.library_store import CodeEntry
    from ui.screens import CodigosScreen

    monkeypatch.setattr(app_paths, "library_path", lambda: tmp_path / "library.json")
    cs = CodigosScreen()
    cs.set_library([CodeEntry(find="G54", replace="", label="Origem 1")])
    assert len(cs._rows) == 1
    cs._busca.setText("zzz")
    assert len(cs._rows) == 0
    cs._busca.setText("")
    assert len(cs._rows) == 1


def test_codigos_screen_modelos_de_bloco(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from core.library_store import CodeEntry
    from ui.screens import CodigosScreen
    from ui.screens.codigos_screen import TAG_BLOCO

    monkeypatch.setattr(app_paths, "library_path", lambda: tmp_path / "library.json")
    cs = CodigosScreen()
    cs.set_library([
        CodeEntry(find="G54", replace="", label="Origem 1"),
        CodeEntry(find="REFRIG", replace="M8\nG43 H01", label="Liga refrig", tags=[TAG_BLOCO]),
    ])
    modelos = cs.get_modelos()
    assert modelos == [("REFRIG", "Liga refrig", "M8\nG43 H01")]


# ============ topo · sem seletor + configurações na tela Lote ============


def test_topo_so_marca(app: QApplication) -> None:
    """O topo perdeu o seletor de receita e o chip de backup (migraram p/ Lote)."""
    bar = TopBar()
    assert not hasattr(bar, "cb_receita")
    assert not hasattr(bar, "set_receitas")
    assert not hasattr(bar, "btn_backup")
    assert not hasattr(bar, "set_backup_path")


def test_lote_sem_controle_de_backup(app: QApplication) -> None:
    """A tela Lote não tem mais controle nem estado de backup."""
    lote = LoteScreen()
    assert not hasattr(lote, "_btn_backup")
    assert not hasattr(lote, "set_backup_path")
    assert not hasattr(lote, "backup_dir")


def test_conferir_abre_sem_pedir_backup(
    win: MainWindow, tmp_path, monkeypatch) -> None:
    """Sem backup no app, "Conferir" abre a conferência direto (sem seletor)."""
    import ui.main_window as mw
    from unittest.mock import MagicMock

    from ui.components.compositor_v4 import Edicao

    p = tmp_path / "O1.nc"
    p.write_text("M8\n", encoding="utf-8")
    win._lote.set_edicoes(
        [Edicao(tipo="swap", origem="M8", destino="M08", programas=(str(p),))])
    fake_modal = MagicMock()
    monkeypatch.setattr(mw, "ConferenciaModal", fake_modal)
    win._on_conferir()
    assert fake_modal.called  # abriu direto, sem guarda de backup
    assert not hasattr(win, "_backup_dir")  # estado de backup removido


def test_lote_salvar_e_abrir_config(app: QApplication, tmp_path, monkeypatch) -> None:
    import app_paths
    from PySide6.QtWidgets import QInputDialog

    monkeypatch.setattr(app_paths, "configs_dir", lambda: tmp_path / "configs")
    lote = LoteScreen()
    # Configuração salva = a troca montada nos campos do compositor.
    lote.compositor.drop_origem.set_value("G54")
    lote.compositor.drop_destino.set_value("G55")
    monkeypatch.setattr(
        QInputDialog, "getText", staticmethod(lambda *a, **k: ("Mudar ponto zero", True)))
    lote._on_salvar_config()
    assert lote.config_nome() == "Mudar ponto zero"

    # Abrir carrega a troca NOS CAMPOS — não vira cartão na lista.
    lote.compositor.drop_origem.clear()
    lote.compositor.drop_destino.clear()
    lote._carregar_config("Mudar ponto zero")
    assert lote.compositor.drop_origem.value() == "G54"
    assert lote.compositor.drop_destino.value() == "G55"
    assert lote.get_edicoes() == []  # nada entra na lista automaticamente


def test_lote_aplicar_aos_marcados(app: QApplication, tmp_path) -> None:
    from ui.components.compositor_v4 import Edicao

    lote = LoteScreen()
    lote._on_adicionar(Edicao(tipo="swap", origem="G54", destino="G55"))  # 0 programas
    assert len(lote.get_edicoes()) == 1

    # Sem programas marcados, chamar atribuir não associa nada
    lote._on_atribuir_marcados(0)
    assert len(lote.get_edicoes()[0].programas) == 0

    progs = _criar_programas(tmp_path, 3)
    lote.program_list.set_programs(progs)
    lote.program_list._toggle_all()

    # Com programas marcados, atribuir associa os programas
    lote._on_atribuir_marcados(0)
    nomes = {Path(p).name for p in lote.get_edicoes()[0].programas}
    assert nomes == {p.name for p in progs}


# ============ editor · inserir bloco (Bloco 8.7) ============


def test_editor_ponto_insercao_ancora() -> None:
    from ui.editor_panel import ponto_insercao

    texto = "N10 G54\nN20 M8\nN30 M30\n"
    assert ponto_insercao(texto, "code", "G54", 1) == 1  # abaixo da linha do G54
    assert ponto_insercao(texto, "code", "G99", 1) == -1  # âncora ausente
    assert ponto_insercao(texto, "line", "", 2) == 2


def test_program_list_atualizar_remove_apagados(app: QApplication, tmp_path) -> None:
    """↻ Atualizar descarta arquivos apagados do disco e preserva a marcação."""
    pl = ProgramListV4()
    progs = _criar_programas(tmp_path, 3)
    pl.set_programs(progs)
    pl._rows[0].toggled.emit()  # marca o primeiro
    progs[2].unlink()           # apaga o terceiro fora do app
    pl.atualizar_lista()
    assert len(pl._rows) == 2
    assert {p.name for p in pl.get_marcados()} == {"O0.nc"}


def test_program_list_desmarcar_todos(app: QApplication, tmp_path) -> None:
    pl = ProgramListV4()
    pl.set_programs(_criar_programas(tmp_path, 2))
    pl._toggle_all()
    assert len(pl.get_marcados()) == 2
    pl.desmarcar_todos()
    assert pl.get_marcados() == []


def test_editor_banner_alteracao_externa(app: QApplication, tmp_path) -> None:
    """Arquivo alterado fora do app: banner aparece; Recarregar atualiza o buffer."""
    p = tmp_path / "O1.NC"
    p.write_text("N10 M8\n", encoding="utf-8")
    ed = EditorScreen()
    ed.abrir(p)
    assert ed._banner_ext.isHidden()
    p.write_text("N10 M08\n", encoding="utf-8")  # mudança externa
    ed._on_arquivo_mudou_fora(str(p))            # (gatilho direto: watcher é assíncrono)
    assert not ed._banner_ext.isHidden()
    ed._recarregar_do_disco()
    assert ed.panel.editor.toPlainText() == "N10 M08\n"
    assert ed._banner_ext.isHidden()


def test_publicacao_fechar_pelo_x_apos_sucesso_limpa_lote(app: QApplication, tmp_path) -> None:
    """Publicou e fechou pelo ✕ (sem clicar OK): o lote ainda assim é limpo."""
    from ui.components.compositor_v4 import Edicao
    from ui.lote_scan import scan_lote
    from ui.modals.conferencia_modal import programas_texto
    from ui.modals.publicacao_modal import PublicacaoModal

    p = tmp_path / "O1.NC"
    p.write_text("N10 M8\n", encoding="utf-8")
    edic = [Edicao(tipo="swap", origem="M8", destino="M08")]
    scan = scan_lote(edic, programas_texto([p]))
    modal = PublicacaoModal(scan, edic, [p], "cfg")
    recebidos: list = []
    modal.novo_lote.connect(recebidos.append)
    entrada, erros = modal._publicar()
    modal._publicando = False
    modal._entrada = entrada
    modal.reject()  # fechar pelo Esc/✕ após sucesso
    assert len(recebidos) == 1  # ainda assim emitiu novo_lote (lote será limpo)


def test_editor_inserir_bloco_dialog_bloqueia_ancora_ausente(app: QApplication) -> None:
    from core.library_store import CodeEntry
    from ui.editor_panel import _InserirBlocoDialog

    texto = "N10 G54\nN20 M8\n"
    dlg = _InserirBlocoDialog(texto, [CodeEntry(find="G54", replace="", label="Origem")])
    dlg.ed_block.setPlainText("G68 R90.")
    dlg.cb_code.setCurrentText("G99")  # não existe no arquivo
    dlg._atualizar_previa()
    assert not dlg.btn_inserir.isEnabled()
    dlg.cb_code.setCurrentText("G54")  # existe
    dlg._atualizar_previa()
    assert dlg.btn_inserir.isEnabled()
    novo, at = dlg.resultado()
    assert at == 1
    assert novo.split("\n")[1] == "G68 R90."


# ============ tema · QSS real aplica (regressão: app sem estilo) ============


def test_style_qss_real_renderiza_sem_erro() -> None:
    """O style.qss empacotado renderiza com os tokens do theme sem KeyError.

    Regressão: um token numérico (RADIUS_SM, H_GHOST) usado como ``${...}`` no
    QSS fazia ``render_qss`` lançar ``KeyError``; o main_window engole essa
    exceção e o app inteiro cai no tema nativo do Qt (fundo escuro no Windows).
    Este teste torna a falha barulhenta antes de chegar ao usuário.
    """
    import app_paths

    from ui import theme

    template = app_paths.qss_path().read_text(encoding="utf-8")
    qss = theme.render_qss(template)  # não pode lançar
    assert len(qss) > 1000


def test_main_window_realmente_aplica_qss(app: QApplication) -> None:
    """A janela principal aplica a folha de estilo — não fica sem tema."""
    win = MainWindow()
    assert len(win.styleSheet()) > 1000  # QSS aplicado, não vazio/descartado


def test_lib_dropdown_save_new_code(app: QApplication) -> None:
    from ui.components.compositor_v4 import LibDropdown

    drop = LibDropdown()
    # Mock da biblioteca com G54 e M3
    drop.set_biblioteca([("G54", "Origem 1"), ("M3", "Liga spindle")])

    # Caso 1: Código novo e válido -> Deve mostrar o botão
    drop.drop.setCurrentText("G99")
    assert not drop.btn_save.isHidden()
    assert drop.btn_save.text() == "Salvar 'G99' na biblioteca?"

    # Caso 2: Código já existente -> Deve ocultar o botão
    drop.drop.setCurrentText("G54")
    assert drop.btn_save.isHidden()

    # Caso 3: Código inválido -> Deve ocultar o botão
    drop.drop.setCurrentText("G")
    assert drop.btn_save.isHidden()
    drop.drop.setCurrentText("123")
    assert drop.btn_save.isHidden()

    # Caso 4: Salvar dispara o sinal com o código em maiúscula
    drop.drop.setCurrentText("g98")
    sinal_recebido = []
    drop.cadastrar_codigo.connect(sinal_recebido.append)
    drop.btn_save.click()
    assert sinal_recebido == ["G98"]
    assert drop.btn_save.isHidden()
