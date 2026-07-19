# -*- coding: utf-8 -*-
"""Valida a cena 4b: roda a animacao ate o scroll e confere 30 / 66 / 0 no rodape."""
import os
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "docs", "site", "LP_v4", "VIDEO-01")
OUT = os.path.join(tempfile.gettempdir(), "cena4b")

subprocess.run([sys.executable, os.path.join(V, "build.py")], check=True)
os.makedirs(OUT, exist_ok=True)
url = "file:///" + os.path.join(V, "demo-video01.html").replace(os.sep, "/") + "?record=1"

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_context(viewport={"width": 1920, "height": 1080},
                       reduced_motion="no-preference").new_page()
    pg.on("pageerror", lambda e: print("  [pageerror]", e))
    pg.goto(url)
    pg.wait_for_load_state("networkidle")

    # espera o rodape somar as 66 alteracoes (fim da cena 4b)
    pg.wait_for_function(
        "document.getElementById('s-edits') && "
        "document.getElementById('s-edits').textContent === '66'",
        timeout=60000,
    )
    pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(OUT, "cena4b-topo.png"))

    stats = pg.evaluate(
        "() => ({progs: document.getElementById('s-progs').textContent,"
        " edits: document.getElementById('s-edits').textContent,"
        " warns: document.getElementById('s-warns').textContent,"
        " chips: files.reduce((s,f)=>s+f.chips.length,0),"
        " conflitos: files.reduce((s,f)=>s+f.chips.filter(c=>c.conflict).length,0),"
        " comEdicao: files.filter(f=>f.chips.length>0).length,"
        " maxChips: Math.max(...files.map(f=>f.chips.length))})"
    )
    print("rodape/estado:", stats)
    pg.screenshot(path=os.path.join(OUT, "cena4b-rodape.png"),
                  clip={"x": 0, "y": 1020, "width": 1000, "height": 60})
    b.close()

ok = (stats["progs"] == "30" and stats["edits"] == "66" and stats["warns"] == "0"
      and stats["conflitos"] == 0)
print("OK" if ok else "FALHA", "->", OUT)
