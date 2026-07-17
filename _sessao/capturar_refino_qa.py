"""QA do refino da LP v4 (Etapa 5).

Serve docs/site/ localmente, captura antes/depois (1366 e 390, .reveal forcado
visivel) e roda checagens: overflow, ancoras, accordion, fonte IBM Plex ativa,
form (invalido -> shake; valido -> caminho de erro local 404).
"""
import http.server
import os
import socketserver
import threading
import time

from playwright.sync_api import sync_playwright

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.join(PROJECT_ROOT, "docs", "site")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 8765
URL = f"http://127.0.0.1:{PORT}/_refino/lp-v4/index.html"

FORCE_REVEAL = "document.querySelectorAll('.reveal').forEach(el => el.classList.add('is-visible'));"


def serve():
    os.chdir(SITE_DIR)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
        httpd.serve_forever()


def main():
    threading.Thread(target=serve, daemon=True).start()
    time.sleep(1)
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for width, height, tag in [(1366, 900, "1366"), (390, 844, "390")]:
            ctx = browser.new_context(viewport={"width": width, "height": height})
            page = ctx.new_page()
            page.goto(URL, wait_until="networkidle")
            page.evaluate(FORCE_REVEAL)
            time.sleep(0.6)

            # fonte ativa?
            font = page.evaluate(
                "getComputedStyle(document.querySelector('h1')).fontFamily"
            )
            loaded = page.evaluate("document.fonts.check('700 16px \"IBM Plex Sans\"')")
            results.append(f"[{tag}] fonte h1: {font} | IBM Plex carregada: {loaded}")

            # overflow horizontal?
            overflow = page.evaluate(
                "document.documentElement.scrollWidth - document.documentElement.clientWidth"
            )
            results.append(f"[{tag}] overflow horizontal: {overflow}px")

            # ancoras
            missing = page.evaluate(
                """Array.from(document.querySelectorAll('a[href^="#"]'))
                    .map(a => a.getAttribute('href'))
                    .filter(h => h.length > 1 && !document.querySelector(h))"""
            )
            results.append(f"[{tag}] ancoras quebradas: {missing or 'nenhuma'}")

            page.screenshot(
                path=os.path.join(OUT_DIR, f"lp-v4-DEPOIS-{tag}.png"), full_page=True
            )
            results.append(f"[{tag}] captura full-page salva")

            if tag == "1366":
                # accordion via teclado
                btn = page.locator(".accordion__item button").first
                btn.focus()
                page.keyboard.press("Enter")
                time.sleep(0.3)
                expanded = btn.get_attribute("aria-expanded")
                results.append(f"[1366] accordion via Enter -> aria-expanded={expanded}")

                # form invalido -> erro + shake
                page.fill("#lead-email", "abc")
                page.click(".lead-form button[type=submit]")
                time.sleep(0.4)
                msg = page.text_content("[data-form-message]")
                shook = page.evaluate(
                    "document.querySelector('.lead-form__row').classList.contains('is-shake')"
                )
                results.append(f"[1366] form invalido: msg='{msg.strip()}' shake={shook}")

                # form valido -> endpoint local 404 -> mensagem de erro do contrato
                page.fill("#lead-email", "teste@exemplo.com")
                page.click(".lead-form button[type=submit]")
                time.sleep(1.2)
                msg = page.text_content("[data-form-message]")
                results.append(f"[1366] form valido (404 local): msg='{msg.strip()}'")
            ctx.close()
        browser.close()

    print("\n".join(results))

    # peso da carga inicial
    total = 0
    print("\n-- Peso da carga inicial --")
    items = [
        os.path.join(SITE_DIR, "_refino", "lp-v4", "index.html"),
        os.path.join(SITE_DIR, "_refino", "lp-v4", "assets", "css", "lp-v4.css"),
        os.path.join(SITE_DIR, "_refino", "lp-v4", "assets", "js", "lp-v4.js"),
        os.path.join(SITE_DIR, "assets", "fonts", "IBMPlexSans-Regular-Latin1.woff2"),
        os.path.join(SITE_DIR, "assets", "fonts", "IBMPlexSans-SemiBold-Latin1.woff2"),
        os.path.join(SITE_DIR, "assets", "fonts", "IBMPlexSans-Bold-Latin1.woff2"),
        os.path.join(SITE_DIR, "assets", "fonts", "IBMPlexMono-Medium-Latin1.woff2"),
        os.path.join(SITE_DIR, "assets", "img", "fundo-hero-industrial@1x.webp"),
        os.path.join(SITE_DIR, "assets", "img", "hero-lote-completo@1x.webp"),
        os.path.join(SITE_DIR, "assets", "img", "logo_flownc.png"),
    ]
    for f in items:
        if os.path.exists(f):
            size = os.path.getsize(f)
            total += size
            print(f"  {os.path.basename(f)}: {size/1024:.1f} KB")
        else:
            print(f"  AUSENTE: {f}")
    print(f"  TOTAL: {total/1024:.1f} KB (orcamento 1536 KB) -> {'OK' if total <= 1536*1024 else 'ESTOUROU'}")


if __name__ == "__main__":
    main()
