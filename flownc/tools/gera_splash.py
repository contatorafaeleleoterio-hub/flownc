"""Gera a imagem do splash de abertura (flownc/assets/logo/splash.png).

Mostrada pelo bootloader do PyInstaller ANTES do Python carregar — feedback
imediato ao clique. Rodar quando a logo/textos mudarem:
    flownc/.venv/Scripts/python.exe flownc/tools/gera_splash.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
FONTES = RAIZ / "flownc" / "assets" / "fonts"
LOGO = RAIZ / "flownc" / "assets" / "logo" / "logo_flownc.png"
DESTINO = RAIZ / "flownc" / "assets" / "logo" / "splash.png"

W, H = 480, 260
BG = (13, 22, 38)  # azul-escuro da marca
TX1 = (235, 240, 248)
TX2 = (148, 163, 184)
ACCENT = (232, 93, 4)  # laranja de ação


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Borda sutil
    d.rectangle([0, 0, W - 1, H - 1], outline=(45, 60, 90), width=1)

    # Logo centralizada no terço superior
    logo = Image.open(LOGO).convert("RGBA")
    lw = 220
    lh = int(logo.height * lw / logo.width)
    logo = logo.resize((lw, lh), Image.LANCZOS)
    img.paste(logo, ((W - lw) // 2, 52), logo)

    f_txt = ImageFont.truetype(str(FONTES / "IBMPlexSans-SemiBold.ttf"), 17)
    f_sub = ImageFont.truetype(str(FONTES / "IBMPlexSans-Regular.ttf"), 13)

    def centro(texto: str, fonte: ImageFont.FreeTypeFont, y: int, cor: tuple) -> None:
        wtx = d.textlength(texto, font=fonte)
        d.text(((W - wtx) / 2, y), texto, font=fonte, fill=cor)

    centro("Abrindo o FlowNC…", f_txt, 150, TX1)
    centro("Aguarde alguns segundos — não é preciso clicar de novo.", f_sub, 180, TX2)

    # Barra de destaque laranja na base (estática — indica atividade)
    d.rectangle([0, H - 4, W, H], fill=ACCENT)

    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    img.save(DESTINO, "PNG", optimize=True)
    print(f"OK: {DESTINO}")


if __name__ == "__main__":
    main()
