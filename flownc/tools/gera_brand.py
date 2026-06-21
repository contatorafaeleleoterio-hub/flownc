"""Gera o ATIVO OFICIAL da marca FlowNC a partir da arte aprovada.

Princípio: NUNCA redesenhar a logo. O ativo é derivado pixel-a-pixel de
`docs/logo/logo FlowNC.jpeg` (fidelidade exata). O fundo escuro é removido por
distância de cor (não luminância) e o "halo" das bordas é desfeito recuperando
a cor pura da letra — o que mantinha a logo "suja" sobre fundo claro.

Saídas em flownc/assets/brand/:
  - logo_flownc.png      — master transparente em resolução nativa (lossless)
  - logo_flownc.svg      — SVG que EMBUTE a imagem (formato .svg, 100% fiel)
  - logo_flownc.b64.txt  — data URI base64 (uso inline, auto-contido)
  - flownc.ico           — ícone multi-tamanho a partir da marca de velocidade
  - tokens.json          — cores/gradientes/proporções MEDIDOS da arte
  - _preview_validacao.png — painel de conferência (original × gerado × diff)

Rodar: flownc/.venv/Scripts/python.exe tools/gera_brand.py
"""
from __future__ import annotations

import base64
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageMath, ImageStat

RAIZ = Path(__file__).resolve().parents[2]
ORIGEM = RAIZ / "docs" / "logo" / "logo FlowNC.jpeg"
DEST = RAIZ / "flownc" / "assets" / "brand"

# Limiares do recorte (distância de cor ao fundo). Ajustáveis; ver validação.
TLOW = 34.0   # abaixo disto = fundo (transparente)
THIGH = 80.0  # acima disto = letra cheia (opaco); entre os dois = borda suave

# ImageMath: usa unsafe_eval quando disponível (Pillow >= 10.3), senão eval.
_meval = getattr(ImageMath, "unsafe_eval", None) or ImageMath.eval


def _hex(rgb) -> str:
    return "#{:02X}{:02X}{:02X}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def detectar_fundo(img: Image.Image) -> tuple[int, int, int]:
    """Cor do fundo = mediana dos 4 cantos (robusta a glow/ruído)."""
    w, h = img.size
    s = 70
    cantos = [
        img.crop((0, 0, s, s)),
        img.crop((w - s, 0, w, s)),
        img.crop((0, h - s, s, h)),
        img.crop((w - s, h - s, w, h)),
    ]
    meds = [tuple(int(m) for m in ImageStat.Stat(c).median) for c in cantos]
    def pick(i):
        return sorted(m[i] for m in meds)[1:3]  # mediana dos 4
    r = sum(pick(0)) // 2
    g = sum(pick(1)) // 2
    b = sum(pick(2)) // 2
    return (r, g, b)


def _distancia(img: Image.Image, fundo) -> Image.Image:
    R, G, B = img.split()
    br, bg, bb = fundo
    return _meval(
        "((float(R)-br)**2+(float(G)-bg)**2+(float(B)-bb)**2)**0.5",
        R=R, G=G, B=B, br=float(br), bg=float(bg), bb=float(bb),
    )


def calibrar(img: Image.Image, fundo) -> tuple[float, float]:
    """Piso do limiar = ruído máximo de um canto (garante fundo 100% limpo)."""
    canto = img.crop((0, 0, 90, 90))
    dist = _distancia(canto, fundo)
    ruido = dist.getextrema()[1]
    tlow = max(TLOW, ruido + 8.0)
    thigh = max(THIGH, tlow + 40.0)
    return tlow, thigh


def construir_rgba(img: Image.Image, fundo, tlow, thigh) -> tuple[Image.Image, tuple]:
    """Remove fundo por distância + desfaz halo (spill) recuperando cor pura."""
    R, G, B = img.split()
    br, bg, bb = fundo
    dist = _distancia(img, fundo)
    # alpha contínuo 0..1 com rampa suave entre tlow e thigh
    a = _meval("min(max((d - tl)/(th - tl), 0.0), 1.0)", d=dist, tl=float(tlow), th=float(thigh))

    eps = 0.02
    def pura(band, bgc):
        # pixel = letra*a + fundo*(1-a)  ->  letra = (pixel - fundo*(1-a)) / a
        f = _meval("(float(band) - bgc*(1.0 - a))/max(a, eps)", band=band, bgc=float(bgc), a=a, eps=eps)
        return _meval("convert(min(max(f, 0.0), 255.0), 'L')", f=f)

    rgb = Image.merge("RGB", (pura(R, br), pura(G, bg), pura(B, bb)))
    aL = _meval("convert(min(max(a*255.0, 0.0), 255.0), 'L')", a=a)
    rgba = rgb.convert("RGBA")
    rgba.putalpha(aL)
    bbox = aL.getbbox()
    return rgba.crop(bbox), bbox


def perfil_colunas(alpha_L: Image.Image) -> list[int]:
    """Média de alpha por coluna (via redução BOX para altura 1)."""
    w, h = alpha_L.size
    return list(alpha_L.resize((w, 1), Image.BOX).getdata())


def grupos_horizontais(perfil, thr=5) -> list[tuple[int, int]]:
    grupos, ini = [], None
    for x, v in enumerate(perfil):
        if v > thr:
            if ini is None:
                ini = x
        elif ini is not None:
            grupos.append((ini, x - 1))
            ini = None
    if ini is not None:
        grupos.append((ini, len(perfil) - 1))
    return grupos


def extrair_marca(logo: Image.Image) -> Image.Image:
    """Marca de velocidade = bloco mais à direita (separado por gap do 'C')."""
    alpha = logo.getchannel("A")
    perfil = perfil_colunas(alpha)
    grupos = grupos_horizontais(perfil)
    w = logo.width
    alvo = None
    if grupos:
        x0, x1 = grupos[-1]
        if (x1 - x0) >= w * 0.04 and x0 >= w * 0.6:
            alvo = (x0, x1)
    if alvo is None:  # fallback: 22% à direita
        alvo = (int(w * 0.78), w - 1)
    rec = logo.crop((alvo[0], 0, alvo[1] + 1, logo.height))
    return rec.crop(rec.getchannel("A").getbbox())


def fazer_ico(marca: Image.Image, fundo, destino: Path) -> None:
    lado = int(max(marca.size) * 1.5)
    quad = Image.new("RGBA", (lado, lado), (*fundo, 255))
    quad.alpha_composite(marca, ((lado - marca.width) // 2, (lado - marca.height) // 2))
    quad = quad.resize((256, 256), Image.LANCZOS)
    quad.save(destino, sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])


def fazer_svg(png_bytes: bytes, destino: Path, w: int, h: int) -> str:
    b64 = base64.b64encode(png_bytes).decode("ascii")
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="FlowNC">\n'
        f'  <image href="data:image/png;base64,{b64}" x="0" y="0" '
        f'width="{w}" height="{h}"/>\n</svg>\n'
    )
    destino.write_text(svg, encoding="utf-8")
    return b64


def amostrar_tokens(logo: Image.Image, fundo) -> dict:
    """Mede cores/gradientes reais (sem chutar). Amostra numa cópia reduzida."""
    s = logo
    if s.width > 600:
        s = s.resize((600, round(s.height * 600 / s.width)), Image.LANCZOS)
    s = s.filter(ImageFilter.GaussianBlur(0.6))  # reduz ruído JPEG
    px = s.load()
    w, h = s.size
    flow, nc, barras = [], [], []
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 215:
                continue
            fx = x / w
            if b - r > 22:               # azul
                (barras if fx > 0.68 else flow).append((r, g, b))
            elif r - b > 22:             # laranja
                nc.append((r, g, b))

    def extremos(lst):
        if not lst:
            return None
        def lum(c):
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        ordenado = sorted(lst, key=lum)
        medio = tuple(sum(c[i] for c in lst) // len(lst) for i in range(3))
        return {"claro": _hex(ordenado[-1]), "escuro": _hex(ordenado[0]), "medio": _hex(medio)}

    return {
        "fundo": _hex(fundo),
        "flow_gradiente_azul": extremos(flow),
        "nc_gradiente_laranja": extremos(nc),
        "barras_azul": extremos(barras),
    }


def gerar_validacao(original_crop, logo, fundo, destino: Path) -> dict:
    """Painel: original | sobre claro | sobre escuro | diff. + estatística."""
    larg = original_crop.width
    sobre_escuro = Image.new("RGBA", logo.size, (*fundo, 255))
    sobre_escuro.alpha_composite(logo)
    sobre_escuro = sobre_escuro.convert("RGB")
    sobre_claro = Image.new("RGBA", logo.size, (245, 247, 250, 255))
    sobre_claro.alpha_composite(logo)
    sobre_claro = sobre_claro.convert("RGB")

    diff = ImageChops.difference(original_crop.convert("RGB"), sobre_escuro)
    st = ImageStat.Stat(diff)
    diff_amp = diff.point(lambda v: min(255, v * 6))

    paineis = [
        ("1. Arte original (recorte)", original_crop.convert("RGB")),
        ("2. Ativo gerado sobre fundo claro", sobre_claro),
        ("3. Ativo gerado sobre fundo escuro", sobre_escuro),
        ("4. Diferenca x6 (preto = identico)", diff_amp),
    ]
    cab = 26
    total_h = sum(p[1].height + cab for p in paineis) + 16
    canvas = Image.new("RGB", (larg + 24, total_h), (24, 26, 32))
    draw = ImageDraw.Draw(canvas)
    y = 8
    for titulo, im in paineis:
        draw.text((12, y), titulo, fill=(220, 224, 230))
        y += cab
        canvas.paste(im, (12, y))
        y += im.height + 6
    canvas.save(destino)
    return {"diff_media_rgb": [round(m, 2) for m in st.mean],
            "diff_max_rgb": list(diff.getextrema()[0]) if False else [e[1] for e in diff.getextrema()]}


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    src = Image.open(ORIGEM).convert("RGB")
    fundo = detectar_fundo(src)
    tlow, thigh = calibrar(src, fundo)
    logo, bbox = construir_rgba(src, fundo, tlow, thigh)

    # PNG master (resolução nativa)
    png_path = DEST / "logo_flownc.png"
    logo.save(png_path)

    # SVG (embute a imagem) + base64 inline
    b64 = fazer_svg(png_path.read_bytes(), DEST / "logo_flownc.svg", logo.width, logo.height)
    (DEST / "logo_flownc.b64.txt").write_text("data:image/png;base64," + b64, encoding="utf-8")

    # Marca de velocidade + ICO
    marca = extrair_marca(logo)
    marca.save(DEST / "marca_velocidade.png")
    fazer_ico(marca, fundo, DEST / "flownc.ico")

    # Tokens medidos
    tokens = amostrar_tokens(logo, fundo)
    tokens["proporcao_wxh"] = round(logo.width / logo.height, 4)
    tokens["dimensoes_master_px"] = [logo.width, logo.height]
    tokens["area_protecao_recomendada"] = "altura de uma letra (~1/3 da altura total)"
    tokens["largura_minima_uso_px"] = 110
    tokens["limiares_recorte"] = {"tlow": round(tlow, 1), "thigh": round(thigh, 1)}
    (DEST / "tokens.json").write_text(json.dumps(tokens, indent=2, ensure_ascii=False), encoding="utf-8")

    # Validação
    val = gerar_validacao(src.crop(bbox), logo, fundo, DEST / "_preview_validacao.png")

    print("fundo:", _hex(fundo), "| limiares:", round(tlow, 1), round(thigh, 1))
    print("master:", logo.size, "->", png_path)
    print("marca:", marca.size)
    print("tokens:", json.dumps(tokens, ensure_ascii=False))
    print("validacao diff:", val)


if __name__ == "__main__":
    main()
