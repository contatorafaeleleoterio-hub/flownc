#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor e Otimizador de Imagens do FlowNC
------------------------------------------
Salva imagens originais, converte-as para WebP nas escalas @2x e @1x,
e ajusta iterativamente a qualidade/escala para caber no orçamento de peso.
"""

import os
import sys
import argparse
from pathlib import Path
from PIL import Image

# Configurações de Orçamento de Peso (DoD)
LIMITS_KB = {
    "background": {"1x": 150, "2x": 250},
    "banda": {"1x": 100, "2x": 180},
    "fechamento": {"1x": 120, "2x": 120},
    "og-image": {"1x": 80, "2x": 80},
    "card": {"1x": 80, "2x": 120},
    "screenshot": {"1x": 120, "2x": 200},
}

def setup_directories(project_dir: Path):
    img_dir = project_dir / "site" / "v2" / "assets" / "img"
    original_dir = img_dir / "original"
    os.makedirs(original_dir, exist_ok=True)
    return img_dir, original_dir

def save_and_validate(img: Image.Image, path: Path, limit_kb: int, fmt: str, start_q: int = 80):
    current_img = img.copy()
    q = start_q
    scale_factor = 1.0
    
    # Loop de redução de qualidade
    while q >= 45:
        current_img.save(path, fmt, quality=q)
        size_kb = path.stat().st_size / 1024
        if size_kb <= limit_kb:
            print(f"  [OK] {path.name} salvo com q={q}, scale={scale_factor:.2f} ({size_kb:.1f} KB / Limite: {limit_kb} KB)")
            return True
        q -= 5
        
    # Redução de escala se a qualidade não for suficiente
    while scale_factor >= 0.70:
        scale_factor -= 0.05
        new_w = int(img.width * scale_factor)
        new_h = int(img.height * scale_factor)
        current_img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
        
        q = start_q
        while q >= 45:
            current_img.save(path, fmt, quality=q)
            size_kb = path.stat().st_size / 1024
            if size_kb <= limit_kb:
                print(f"  [OK] {path.name} salvo com q={q}, scale={scale_factor:.2f} ({size_kb:.1f} KB / Limite: {limit_kb} KB)")
                return True
            q -= 5
            
    print(f"  [AVISO] {path.name} ainda excede o limite com scale=0.70, q=45 ({size_kb:.1f} KB)")
    return False

def process_image(img_path: Path, category: str, img_dir: Path, original_dir: Path):
    print(f"\nProcessando: {img_path.name} (Tipo: {category})")
    
    # 1. Salvar cópia do original para preservação histórica
    backup_path = original_dir / img_path.name
    try:
        img = Image.open(img_path)
        img.save(backup_path)
        print(f"  [Backup] Original preservado em: {backup_path.name}")
    except Exception as e:
        print(f"  [Erro] Falha ao ler ou fazer backup da imagem: {e}")
        return

    # Obter limites correspondentes
    limit = LIMITS_KB.get(category, LIMITS_KB["screenshot"])
    base_name = img_path.stem
    
    # 2. Definir dimensões ideais de acordo com a categoria
    w, h = img.size
    if category == "background":
        max_w_2x, max_w_1x = 2560, 1920
    elif category == "banda":
        max_w_2x, max_w_1x = 2560, 1920
        # Aplicar crop de proporção estreita (21:9)
        target_h = int(img.width * (600 / 2560))
        if img.height > target_h:
            top = (img.height - target_h) // 2
            img = img.crop((0, top, img.width, top + target_h))
            w, h = img.size
    elif category == "og-image":
        max_w_2x, max_w_1x = 1200, 1200
        # Forçar proporção 1.91:1
        img = img.resize((1200, 630), Image.Resampling.LANCZOS)
        # Salvar WebP e fallback JPG
        save_and_validate(img, img_dir / f"{base_name}.webp", limit["1x"], "WEBP")
        save_and_validate(img, img_dir / f"{base_name}.jpg", 100, "JPEG")
        return
    elif category == "card":
        max_w_2x, max_w_1x = 800, 400
    else:  # screenshot
        max_w_2x, max_w_1x = 1600, 800
        
    # 3. Gerar as versões @2x e @1x
    img_2x = img.resize((max_w_2x, int(h * (max_w_2x / w))), Image.Resampling.LANCZOS)
    img_1x = img_2x.resize((max_w_1x, int(img_2x.height * (max_w_1x / max_w_2x))), Image.Resampling.LANCZOS)
    
    # 4. Salvar e Validar orçamentos
    save_and_validate(img_2x, img_dir / f"{base_name}@2x.webp", limit["2x"], "WEBP")
    save_and_validate(img_1x, img_dir / f"{base_name}@1x.webp", limit["1x"], "WEBP")

def main():
    parser = argparse.ArgumentParser(description="Otimizador de Imagens FlowNC")
    parser.add_argument("imagem", nargs="?", help="Caminho para um arquivo de imagem específico")
    parser.add_argument("--tipo", choices=list(LIMITS_KB.keys()), default="screenshot",
                        help="Categoria da imagem para aplicar o orçamento de peso correto")
    args = parser.parse_args()

    project_dir = Path(__file__).resolve().parent.parent
    img_dir, original_dir = setup_directories(project_dir)

    if args.imagem:
        img_path = Path(args.imagem)
        if not img_path.exists():
            print(f"Erro: Arquivo {img_path} não encontrado.")
            sys.exit(1)
        process_image(img_path, args.tipo, img_dir, original_dir)
    else:
        # Modo automático: processar pasta de entrada temporária 'bruto/' se existir
        bruto_dir = img_dir / "bruto"
        if not bruto_dir.exists() or not list(bruto_dir.glob("*")):
            print("Nenhum arquivo especificado e pasta site/v2/assets/img/bruto/ vazia ou inexistente.")
            print("Crie a pasta site/v2/assets/img/bruto/ e coloque as imagens lá para processamento em lote.")
            sys.exit(0)
            
        print(f"Varrendo pasta de bruto: {bruto_dir}")
        for ext in ("*.png", "*.jpg", "*.jpeg"):
            for img_file in bruto_dir.glob(ext):
                # Inferir tipo com base no nome do arquivo
                tipo = "screenshot"
                name_lower = img_file.name.lower()
                if "hero" in name_lower or "fundo" in name_lower:
                    tipo = "background"
                elif "transicao" in name_lower or "spindle" in name_lower:
                    tipo = "banda"
                elif "fechamento" in name_lower or "cta" in name_lower:
                    tipo = "fechamento"
                elif "og" in name_lower:
                    tipo = "og-image"
                elif "card" in name_lower:
                    tipo = "card"
                    
                process_image(img_file, tipo, img_dir, original_dir)

if __name__ == "__main__":
    main()
