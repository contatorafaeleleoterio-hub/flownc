# -*- coding: utf-8 -*-
"""Renderiza as legendas do VIDEO-01 sobre a UI para conferencia (nao grava video)."""
import os
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "docs", "site", "LP_v4", "VIDEO-01")
OUT = os.path.join(tempfile.gettempdir(), "legendas")

subprocess.run([sys.executable, os.path.join(V, "build.py")], check=True)
os.makedirs(OUT, exist_ok=True)
url = "file:///" + os.path.join(V, "demo-video01.html").replace(os.sep, "/")

LEG = [
    ("c2", "Aponte a pasta — ele lista os 30 programas.", 1),
    ("c3", "Monte a alteração: G54 → G55.", 2),
    ("c4", "Aplicada nos 30. Nada foi salvo ainda.", 0),
    ("c4b", "Ferramenta, rotação, refrigeração — juntas.", 0),
    ("c5", "30 programas · 66 alterações. Nada salvo ainda.", 0),
    ("c6", "Confira arquivo por arquivo.", 3),
    ("c7", "Relatório: tudo aplicado, sem avisos.", 0),
]

JS = """([t, step]) => {
  const el = document.getElementById('demo-sub');
  const codeify = s => s.replace(/\\b([GMST]\\d{1,4})\\b/g, '<code class="code">$1</code>');
  const body = '<span>' + codeify(t) + '</span>';
  el.innerHTML = step ? '<span class="pill">Passo ' + step + ' de 3</span>' + body : body;
  el.classList.add('show');
  el.style.transition = 'none'; el.style.opacity = '1';
  const c = document.getElementById('demo-card'); if (c) c.classList.remove('show');
}"""

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_context(viewport={"width": 1920, "height": 1080}).new_page()
    pg.goto(url)
    pg.wait_for_load_state("networkidle")
    pg.wait_for_timeout(1200)
    for name, txt, step in LEG:
        pg.evaluate(JS, [txt, step])
        pg.wait_for_timeout(350)
        # recorta só a faixa inferior (onde vive a legenda)
        pg.screenshot(path=os.path.join(OUT, f"{name}.png"),
                      clip={"x": 0, "y": 940, "width": 1920, "height": 140})
        print("ok", name)
    b.close()
print(OUT)
