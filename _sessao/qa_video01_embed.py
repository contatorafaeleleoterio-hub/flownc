"""QA do embed do VIDEO-01 na LP v4 (área de refino).

Verifica as regras vinculantes de docs/marketing/02-DS-PAGINA.md §8.1:
  1. preload="none" no player principal -> nada de flownc-demo.* no load
  2. peso da carga inicial <= 1,5 MB
  3. teaser em loop, mudo
  4. CLS < 0,1
  5. prefers-reduced-motion: sem autoplay + botao de play visivel

Uso: flownc\\.venv\\Scripts\\python.exe _sessao\\qa_video01_embed.py
"""

from __future__ import annotations

import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parents[1]
PAGINA = RAIZ / "docs" / "site" / "_refino" / "lp-v4" / "index.html"
URL = PAGINA.as_uri()

ORCAMENTO_BYTES = 1_500_000
CLS_MAXIMO = 0.1

falhas: list[str] = []


def checa(ok: bool, titulo: str, detalhe: str) -> None:
    print(f"  {'OK  ' if ok else 'FALHA'} | {titulo}: {detalhe}")
    if not ok:
        falhas.append(f"{titulo} -> {detalhe}")


def kb(n: float) -> str:
    return f"{n / 1024:.0f} KB"


with sync_playwright() as p:
    navegador = p.chromium.launch()

    # ---------- 1, 2, 3, 4: carregamento normal ----------
    pagina = navegador.new_page(viewport={"width": 1366, "height": 900})
    baixados: list[tuple[str, int]] = []

    def registra(resposta) -> None:
        try:
            corpo = resposta.body()
        except Exception:
            return
        baixados.append((resposta.url, len(corpo)))

    pagina.on("response", registra)
    pagina.goto(URL, wait_until="networkidle")
    pagina.wait_for_timeout(2500)

    print("\n[1] preload=\"none\" no player principal")
    principal = [u for u, _ in baixados if "flownc-demo.webm" in u or "flownc-demo.mp4" in u]
    checa(
        not principal,
        "video principal nao baixa no load",
        "nenhuma requisicao" if not principal else f"baixou {principal}",
    )

    print("\n[2] Orcamento da carga inicial (<= 1,5 MB)")
    total = sum(t for _, t in baixados)
    checa(total <= ORCAMENTO_BYTES, "peso total", f"{kb(total)} de {kb(ORCAMENTO_BYTES)}")
    maiores = sorted(baixados, key=lambda x: -x[1])[:5]
    for url, tam in maiores:
        print(f"         - {kb(tam):>8}  {url.rsplit('/', 1)[-1]}")

    print("\n[3] Teaser do Topo")
    teaser = pagina.locator("[data-teaser-video]")
    t1 = teaser.evaluate("v => v.currentTime")
    pagina.wait_for_timeout(1200)
    t2 = teaser.evaluate("v => v.currentTime")
    estado = teaser.evaluate(
        "v => ({ pausado: v.paused, mudo: v.muted, loop: v.loop, dur: v.duration })"
    )
    checa(t2 > t1 or estado["dur"] - t2 < 1.5, "esta tocando", f"currentTime {t1:.2f}s -> {t2:.2f}s")
    checa(estado["mudo"] and estado["loop"], "mudo + loop", f"muted={estado['mudo']} loop={estado['loop']}")
    checa(
        abs(estado["dur"] - 10.8) < 0.3,
        "duracao do teaser",
        f"{estado['dur']:.2f}s (esperado 10,8s)",
    )

    print("\n[4] Estabilidade de layout (CLS)")
    cls = pagina.evaluate(
        """() => new Promise(resolve => {
            let total = 0;
            new PerformanceObserver(lista => {
              for (const e of lista.getEntries()) if (!e.hadRecentInput) total += e.value;
            }).observe({ type: 'layout-shift', buffered: true });
            setTimeout(() => resolve(total), 1000);
        })"""
    )
    checa(cls < CLS_MAXIMO, "CLS", f"{cls:.4f} (limite {CLS_MAXIMO})")

    principal_el = pagina.locator("[data-main-video]")
    checa(
        principal_el.get_attribute("preload") == "none",
        "atributo preload do principal",
        principal_el.get_attribute("preload") or "(ausente)",
    )
    fontes = principal_el.locator("source").evaluate_all("els => els.map(e => e.type)")
    checa(fontes == ["video/webm", "video/mp4"], "ordem das fontes", " -> ".join(fontes))

    pagina.close()

    # ---------- 5: prefers-reduced-motion ----------
    print("\n[5] prefers-reduced-motion: reduce")
    pagina2 = navegador.new_page(viewport={"width": 1366, "height": 900}, reduced_motion="reduce")
    pagina2.goto(URL, wait_until="networkidle")
    pagina2.wait_for_timeout(1500)

    teaser2 = pagina2.locator("[data-teaser-video]")
    botao = pagina2.locator("[data-play-teaser]")
    checa(teaser2.evaluate("v => v.paused"), "teaser pausado", "sem autoplay")
    checa(botao.is_visible(), "botao Reproduzir visivel", "visivel")
    botao.click()
    pagina2.wait_for_timeout(800)
    checa(not teaser2.evaluate("v => v.paused"), "botao Reproduzir funciona", "toca ao clicar")

    pagina2.close()
    navegador.close()

print("\n" + "=" * 60)
if falhas:
    print(f"QA REPROVADO - {len(falhas)} falha(s):")
    for f in falhas:
        print(f"  - {f}")
    sys.exit(1)
print("QA VERDE - todas as verificacoes passaram.")
