"""Renomeacao segura de arquivo no disco (mudanca renomear-programa-lote).

Cobre: preservacao da extensao, bloqueio de colisao, nome invalido, no-op de
mesmo nome e troca circular em duas fases.
"""
from core.rename_file import (
    renomear_arquivo,
    renomear_em_duas_fases,
)


def test_preserva_extensao(tmp_path):
    src = tmp_path / "1234.nc"
    src.write_text("conteudo", encoding="ascii")

    res = renomear_arquivo(src, "1")

    assert res.ok
    assert res.novo_path == tmp_path / "1.nc"
    assert (tmp_path / "1.nc").read_text(encoding="ascii") == "conteudo"
    assert not src.exists()


def test_colisao_bloqueada_original_intacto(tmp_path):
    src = tmp_path / "1234.nc"
    src.write_text("origem", encoding="ascii")
    (tmp_path / "1.nc").write_text("ja existe", encoding="ascii")

    res = renomear_arquivo(src, "1")

    assert not res.ok
    assert res.novo_path is None
    assert src.read_text(encoding="ascii") == "origem"
    assert (tmp_path / "1.nc").read_text(encoding="ascii") == "ja existe"


def test_nome_invalido(tmp_path):
    src = tmp_path / "1234.nc"
    src.write_text("x", encoding="ascii")

    assert not renomear_arquivo(src, "a/b").ok
    assert not renomear_arquivo(src, "a:b").ok
    assert not renomear_arquivo(src, "   ").ok
    assert src.exists()  # nada tocado


def test_no_op_mesmo_nome(tmp_path):
    src = tmp_path / "1.nc"
    src.write_text("x", encoding="ascii")

    res = renomear_arquivo(src, "1")

    assert res.ok
    assert res.novo_path == src
    assert src.exists()


def test_troca_circular_em_duas_fases(tmp_path):
    a = tmp_path / "1.nc"
    b = tmp_path / "2.nc"
    a.write_text("AAA", encoding="ascii")
    b.write_text("BBB", encoding="ascii")

    res = renomear_em_duas_fases([(a, "2"), (b, "1")])

    assert all(r.ok for r in res)
    assert (tmp_path / "1.nc").read_text(encoding="ascii") == "BBB"
    assert (tmp_path / "2.nc").read_text(encoding="ascii") == "AAA"


def test_duas_fases_conflito_e_tudo_ou_nada_sem_orfao(tmp_path):
    a = tmp_path / "1234.nc"
    b = tmp_path / "2.nc"
    a.write_text("AAA", encoding="ascii")
    b.write_text("BBB", encoding="ascii")

    # Ambos querem virar "1" → conflito: nada deve ser movido, sem .tmp órfão.
    res = renomear_em_duas_fases([(a, "1"), (b, "1")])

    assert not any(r.ok for r in res)
    assert a.read_text(encoding="ascii") == "AAA"  # intactos no lugar
    assert b.read_text(encoding="ascii") == "BBB"
    orfaos = [p.name for p in tmp_path.iterdir() if ".tmp" in p.name]
    assert orfaos == []


def test_duas_fases_com_no_op_e_renomeacao(tmp_path):
    a = tmp_path / "10.nc"
    b = tmp_path / "20.nc"
    a.write_text("AAA", encoding="ascii")
    b.write_text("BBB", encoding="ascii")

    res = renomear_em_duas_fases([(a, "10"), (b, "21")])

    assert all(r.ok for r in res)
    assert (tmp_path / "10.nc").read_text(encoding="ascii") == "AAA"
    assert (tmp_path / "21.nc").read_text(encoding="ascii") == "BBB"
    assert not (tmp_path / "20.nc").exists()
