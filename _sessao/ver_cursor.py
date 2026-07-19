# -*- coding: utf-8 -*-
"""Confere o cursor do VIDEO-01: halo em repouso, burst no clique e ausencia de teleporte."""
import os
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "docs", "site", "LP_v4", "VIDEO-01")
OUT = os.path.join(tempfile.gettempdir(), "cursor")

subprocess.run([sys.executable, os.path.join(V, "build.py")], check=True)
os.makedirs(OUT, exist_ok=True)
url = "file:///" + os.path.join(V, "demo-video01.html").replace(os.sep, "/")

# Posiciona o cursor sobre o botao do estado vazio e fotografa 2 estados.
POS = """() => {
  const c = document.getElementById('demo-card'); if (c) c.classList.remove('show');
  const btn = document.querySelector('#empty-state button');
  const r = btn.getBoundingClientRect();
  const cur = document.getElementById('sim-cursor');
  cur.classList.remove('hidden');
  cur.style.transform = 'translate(' + (r.left + 60) + 'px,' + (r.top + 18) + 'px)';
  window.__T = btn; window.__R = r;
}"""
CLICK = """() => {
  const cur = document.getElementById('sim-cursor');
  cur.classList.add('clicking');
  window.__T.classList.add('target-flash');
}"""
CHECK = """() => {
  const cur = document.getElementById('sim-cursor');
  const r = cur.getBoundingClientRect();
  return { x: Math.round(r.left), y: Math.round(r.top),
           esperado_x: Math.round(window.__R.left + 60), esperado_y: Math.round(window.__R.top + 18) };
}"""

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_context(viewport={"width": 1920, "height": 1080},
                       reduced_motion="no-preference").new_page()
    pg.goto(url)
    pg.wait_for_load_state("networkidle")
    pg.wait_for_timeout(1400)

    pg.evaluate(POS)
    pg.wait_for_timeout(500)
    pg.screenshot(path=os.path.join(OUT, "repouso.png"),
                  clip={"x": 820, "y": 620, "width": 480, "height": 200})
    print("ok repouso")

    pg.evaluate(CLICK)
    pg.wait_for_timeout(140)  # meio do burst
    pg.screenshot(path=os.path.join(OUT, "clique.png"),
                  clip={"x": 820, "y": 620, "width": 480, "height": 200})
    pos = pg.evaluate(CHECK)
    print("ok clique")
    print("posicao durante o clique:", pos)
    if abs(pos["x"] - pos["esperado_x"]) > 3 or abs(pos["y"] - pos["esperado_y"]) > 3:
        print("FALHA: cursor saiu do lugar durante o clique (teleporte).")
    else:
        print("OK: cursor permanece no alvo durante o clique.")
    b.close()
print(OUT)
