"""Converte os PNG brutos de screenshots/_marketing em WebP q82 @2x/@1x,
com crops 3:2 (1200x800) nos pilares, para staging em
site/v2/assets/img/_capturas/ (nada substitui as imagens do site sem
aprovacao do Mestre)."""
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "screenshots" / "_marketing"
DST = REPO / "site" / "v2" / "assets" / "img" / "_capturas"
DST.mkdir(parents=True, exist_ok=True)

# (arquivo fonte, nome final, crop (l, t, r, b) ou None)
JOBS = [
    ("HERO-01_full.png", "hero-lote-completo", None),                      # 1600x900
    ("SOL-01_base.png", "solucao-edicao-lote", (250, 60, 1450, 860)),      # compositor+linhas
    ("SOL-02_relatorio.png", "solucao-relatorio-auditoria", (300, 100, 1500, 900)),
    ("SOL-02_badge_ambar.png", "solucao-aviso-conflito", (250, 60, 1450, 860)),
    ("SOL-03_editor.png", "solucao-editor-2d", (300, 50, 1500, 850)),      # lista+editor
    ("SOL-04_seletor_aberto.png", "solucao-perfil-maquina", (400, 0, 1600, 800)),
]

for src_name, out_name, crop in JOBS:
    img = Image.open(SRC / src_name).convert("RGB")
    if img.size != (1600, 900):
        img = img.resize((1600, 900), Image.LANCZOS)
    if crop:
        img = img.crop(crop)
    p2x = DST / f"{out_name}@2x.webp"
    p1x = DST / f"{out_name}@1x.webp"
    img.save(p2x, "WEBP", quality=82, method=6)
    half = img.resize((img.width // 2, img.height // 2), Image.LANCZOS)
    half.save(p1x, "WEBP", quality=82, method=6)
    print(f"{out_name}: @2x {img.size} {p2x.stat().st_size//1024}KB · "
          f"@1x {half.size} {p1x.stat().st_size//1024}KB")
