"""Testes de formatação do tipo de arquivo do programa (B1)."""
from pathlib import Path
from ui.web_bridge import _program_from_path


def test_program_from_path_deriva_tipo_corretamente():
    # Testar extensões mapeadas explicitamente
    p_nc = Path("O1000.nc")
    p_cnc = Path("O1001.cnc")
    p_gcode = Path("O1002.gcode")
    p_txt = Path("O1003.txt")
    
    # Testar extensão sem mapeamento (deve virar maiúscula sem o ponto)
    p_xyz = Path("O1004.xyz")
    
    # Testar arquivo sem extensão (deve virar NC)
    p_no_ext = Path("O1005")

    assert _program_from_path(p_nc)["type"] == "CNC"
    assert _program_from_path(p_cnc)["type"] == "CNC"
    assert _program_from_path(p_gcode)["type"] == "GCODE"
    assert _program_from_path(p_txt)["type"] == "TXT"
    assert _program_from_path(p_xyz)["type"] == "XYZ"
    assert _program_from_path(p_no_ext)["type"] == "NC"
