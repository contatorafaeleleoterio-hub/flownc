"""Varredura do lote com renomeações (mudança renomear-programa-lote).

Cobre: rename ignorado no texto; tracking de renomeações; detecção de nome
repetido (duplicado) e de colisão com arquivo já existente no disco.
"""
from pathlib import Path

from ui.components.compositor_v4 import Edicao
from ui.lote_scan import scan_lote, track_renomeacoes


def _rename(path: Path, novo: str) -> Edicao:
    return Edicao(tipo="rename", novo_nome=novo, programas=(str(path),))


def test_rename_nao_altera_texto(tmp_path):
    p = tmp_path / "1234.nc"
    p.write_text("%\nO0001\nM30\n%\n", encoding="ascii")
    programas = {"1234.nc": "%\nO0001\nM30\n%\n"}

    scan = scan_lote([_rename(p, "1")], programas)

    assert scan.total_geral == 0           # nenhuma troca/inserção
    assert scan.finais["1234.nc"] == programas["1234.nc"]  # texto intacto
    assert scan.total_renomeacoes == 1


def test_tracking_de_renomeacao(tmp_path):
    p = tmp_path / "abc.nc"
    p.write_text("x", encoding="ascii")

    rens = track_renomeacoes([_rename(p, "1")])

    assert len(rens) == 1
    assert rens[0].atual == "abc.nc"
    assert rens[0].novo == "1.nc"
    assert not rens[0].duplicado
    assert not rens[0].colide_disco


def test_nome_final_repetido_marca_duplicado(tmp_path):
    a = tmp_path / "a.nc"
    b = tmp_path / "b.nc"
    a.write_text("x", encoding="ascii")
    b.write_text("y", encoding="ascii")

    rens = track_renomeacoes([_rename(a, "1"), _rename(b, "1")])

    assert all(r.duplicado for r in rens)


def test_colisao_com_disco(tmp_path):
    a = tmp_path / "origem.nc"
    a.write_text("x", encoding="ascii")
    (tmp_path / "1.nc").write_text("ja existe", encoding="ascii")

    rens = track_renomeacoes([_rename(a, "1")])

    assert rens[0].colide_disco


def test_troca_circular_nao_e_colisao(tmp_path):
    a = tmp_path / "1.nc"
    b = tmp_path / "2.nc"
    a.write_text("A", encoding="ascii")
    b.write_text("B", encoding="ascii")

    rens = track_renomeacoes([_rename(a, "2"), _rename(b, "1")])

    # Ambos os destinos existem no disco, mas são fontes da mesma leva → sem colisão.
    assert not any(r.colide_disco for r in rens)
    assert not any(r.duplicado for r in rens)
