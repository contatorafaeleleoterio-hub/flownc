import os
import time
import base64
from playwright.sync_api import sync_playwright

def capture_logo_scene():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    out_dir = os.path.join(base_dir, "docs", "site", "LP_v4", "capturas")
    os.makedirs(out_dir, exist_ok=True)

    contract_path = os.path.join(base_dir, "docs", "_canonico", "01-PAINEL-CONTRATO-VISUAL.html")
    logo_path = os.path.join(base_dir, "docs", "logo", "logo_flownc.png")

    with open(logo_path, "rb") as f:
        logo_b64 = "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")

    file_url = f"file:///{contract_path.replace(os.sep, '/')}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            color_scheme="light"
        )
        page = context.new_page()
        page.goto(file_url, wait_until="networkidle")

        # Injetar exatamente o overlay canônico #demo-intro-overlay
        page.evaluate(f"""
            const introDiv = document.createElement('div');
            introDiv.id = 'demo-intro-overlay';
            introDiv.style.cssText = 'position:fixed;top:0;left:0;right:0;bottom:0;background:#0A0E1A;z-index:999999;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:1;';
            introDiv.innerHTML = `
              <img class="intro-logo" src="{logo_b64}" alt="FlowNC" style="max-height:110px;width:auto;margin-bottom:28px;">
              <div class="intro-sub" style="font-family:'Inter',system-ui,sans-serif;font-weight:400;font-size:26px;color:#9CA3AF;letter-spacing:0.02em;">Editor CNC</div>
            `;
            document.body.appendChild(introDiv);
        """)

        time.sleep(1)
        out_path = os.path.join(out_dir, "cena1-abertura-logo.png")
        page.screenshot(path=out_path)
        browser.close()
        print(f"[OK] Captura salva com sucesso: {out_path}")

if __name__ == "__main__":
    capture_logo_scene()
