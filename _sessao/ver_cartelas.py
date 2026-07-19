# -*- coding: utf-8 -*-
"""Captura as 2 cartelas do VIDEO-01 para conferencia visual (nao grava video)."""
import os
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "docs", "site", "LP_v4", "VIDEO-01")
OUT = os.path.join(tempfile.gettempdir(), "cartelas")

subprocess.run([sys.executable, os.path.join(V, "build.py")], check=True)
os.makedirs(OUT, exist_ok=True)
url = "file:///" + os.path.join(V, "demo-video01.html").replace(os.sep, "/")

CARDS = {
    "abertura": (
        '<img class="logo" src="${L}" alt="FlowNC">'
        '<div class="kicker">Editor CNC</div>'
        '<div class="l1">Monte as alterações necessárias. Aplique em todos.</div>'
        '<div class="l2">Avisa os erros antes de salvar — tudo em segundos.</div>'
    ),
    "fecho": (
        '<div class="l1">Monte uma vez. Aplique em todos. Salve sem medo.</div>'
        '<img class="logo" src="${L}" alt="FlowNC">'
    ),
}

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_context(viewport={"width": 1920, "height": 1080}).new_page()
    pg.goto(url)
    pg.wait_for_load_state("networkidle")
    pg.wait_for_timeout(1200)
    for name, html in CARDS.items():
        pg.evaluate(
            "h => { const c=document.getElementById('demo-card');"
            " c.innerHTML=h.replace(/\\$\\{L\\}/g, window.__FLOWNC_LOGO__);"
            " c.classList.add('show');"
            " c.style.transition='none'; c.style.opacity='1'; }",
            html,
        )
        pg.wait_for_timeout(700)
        pg.screenshot(path=os.path.join(OUT, f"{name}.png"))
        print("ok", name)
    b.close()
print(OUT)
