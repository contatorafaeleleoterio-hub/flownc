# -*- coding: utf-8 -*-
"""Grava a animação VIDEO-01 (modo ?record=1) em vídeo, uma passada só.

Faz o build antes de gravar, abre a página em 1920x1080, espera o motor
sinalizar window.__DEMO_DONE__, valida "30 programas / 0 avisos" e salva o
bruto em producao/video01-raw.webm.

Rodar: flownc/.venv/Scripts/python.exe docs/site/LP_v4/VIDEO-01/gravar.py
"""
import os
import shutil
import subprocess
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, "demo-video01.html")
PROD = os.path.join(HERE, "producao")
RAW = os.path.join(PROD, "video01-raw.webm")


def main():
    # 1. build sempre atualizado
    subprocess.run([sys.executable, os.path.join(HERE, "build.py")], check=True)
    os.makedirs(PROD, exist_ok=True)
    url = "file:///" + HTML.replace(os.sep, "/") + "?record=1"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            record_video_dir=PROD,
            record_video_size={"width": 1920, "height": 1080},
            reduced_motion="no-preference",
        )
        page = ctx.new_page()
        page.on("pageerror", lambda e: print(f"  [pageerror] {e}"))
        page.goto(url)
        # "load" (e não "networkidle"): a página é toda inline — inclusive a logo
        # em data-URI — e o motor arranca no evento load. networkidle é frágil aqui.
        page.wait_for_load_state("load")

        print("Gravando a animação (uma passada)...")
        page.wait_for_function("window.__DEMO_DONE__ === true", timeout=90000)
        page.wait_for_timeout(600)  # respiro no fim

        n_files = page.evaluate("files.length")
        n_warn = page.evaluate("files.filter(f=>(f.chips||[]).some(c=>c.conflict)).length")
        print(f"Validação: {n_files} programas, {n_warn} com aviso.")

        video = page.video
        ctx.close()          # finaliza o arquivo de vídeo
        browser.close()
        src = video.path()

    if os.path.exists(RAW):
        os.remove(RAW)
    shutil.move(src, RAW)
    print(f"OK -> {RAW}")
    if n_files != 30 or n_warn != 0:
        raise SystemExit(f"FALHA: esperado 30 programas e 0 avisos; veio {n_files}/{n_warn}.")


if __name__ == "__main__":
    main()
