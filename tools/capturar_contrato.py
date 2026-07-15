import os
import time
from playwright.sync_api import sync_playwright

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO_HTML = f"file:///{os.path.join(PROJECT_ROOT, 'docs', 'site', 'v3', 'demo-anim.html').replace(os.sep, '/')}"
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'docs', 'marketing', 'recurso_visuais', 'roteiro_videos', 'capturas-contrato')

os.makedirs(OUTPUT_DIR, exist_ok=True)

def capture_screenshots():
    print(f"Opening demo from {DEMO_HTML}...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(DEMO_HTML)
        
        # 1. Estado inicial vazio
        print("Capturing Step 1: Empty state...")
        time.sleep(1.5)  # Wait for load and initial show
        page.screenshot(path=os.path.join(OUTPUT_DIR, "01_empty_state.png"))
        
        # 2. Pasta importada com 8 programas
        print("Capturing Step 2: Imported folder...")
        # Wait until the files list contains entries (the auto-player does this asynchronously)
        page.wait_for_selector(".file-entry")
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "02_imported_folder.png"))
        
        # 3. Substituir T1->T2 aplicado
        print("Capturing Step 3: T1 to T2 edits...")
        # Wait until chips appear
        page.wait_for_selector(".chip.sub")
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "03_sub_t1_t2.png"))
        
        # 4. Substituir G54->G55 aplicado
        print("Capturing Step 4: G54 to G55 edits...")
        # Wait for chip count to increase or verify by waiting for second action to be completed
        # The auto-player does this around 3.5s after the import. Let's wait a bit.
        time.sleep(3.0)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "04_sub_g54_g55.png"))
        
        # 5. Remover M9 com avisos
        print("Capturing Step 5: Remove M9 with warnings...")
        page.wait_for_selector(".aviso.warn")
        time.sleep(1.0)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "05_remove_m9_warnings.png"))
        
        # 6. Gaveta de detalhes expandida
        print("Capturing Step 6: Gaveta inline expandida...")
        page.wait_for_selector(".exprow-expand")
        time.sleep(1.0)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "06_gaveta_detalhes.png"))
        
        # 7. Após executar (✓ Aplicado)
        print("Capturing Step 7: Execution applied...")
        page.wait_for_selector(".edited-mark.done")
        time.sleep(1.0)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "07_execution_applied.png"))
        
        browser.close()
        print("All screenshots captured successfully!")

if __name__ == "__main__":
    capture_screenshots()
