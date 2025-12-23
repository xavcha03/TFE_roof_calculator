#!/usr/bin/env python3
"""
Script pour créer des images de test pour valider les scripts d'acquisition.

Ce script crée des images JPEG avec différentes caractéristiques pour tester
les scripts de validation.
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np


def create_test_images(output_dir: str = "test_images", num_images: int = 5):
    """
    Crée des images de test avec différentes caractéristiques.
    
    Args:
        output_dir: Dossier de sortie
        num_images: Nombre d'images à créer
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    print(f"Création de {num_images} images de test dans {output_dir}/...")
    
    for i in range(num_images):
        # Créer une image de 4000x3000 pixels (12 MP)
        width, height = 4000, 3000
        
        # Créer une image avec un motif pour simuler une texture
        img = Image.new('RGB', (width, height), color=(200, 200, 200))
        draw = ImageDraw.Draw(img)
        
        # Ajouter un motif pour créer de la texture
        for y in range(0, height, 100):
            for x in range(0, width, 100):
                color = (180 + (x + y) % 40, 180 + (x + y) % 40, 180 + (x + y) % 40)
                draw.rectangle([x, y, x + 50, y + 50], fill=color)
        
        # Ajouter du texte pour identifier l'image
        try:
            # Essayer d'utiliser une police par défaut
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 200)
        except:
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 200)
            except:
                font = ImageFont.load_default()
        
        text = f"Test Image {i+1}"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        position = ((width - text_width) // 2, (height - text_height) // 2)
        draw.text(position, text, fill=(0, 0, 0), font=font)
        
        # Varier légèrement les caractéristiques selon l'image
        if i == 1:
            # Image légèrement plus sombre (sous-exposition simulée)
            img = img.point(lambda p: p * 0.7)
        elif i == 2:
            # Image légèrement plus claire (surexposition simulée)
            img = img.point(lambda p: min(255, p * 1.3))
        
        # Sauvegarder
        filename = output_path / f"test_image_{i:02d}.jpg"
        img.save(filename, quality=95, optimize=True)
        print(f"  ✓ Créé: {filename}")
    
    print(f"\n✓ {num_images} images de test créées dans {output_dir}/")
    print("\nNote: Ces images n'ont pas de métadonnées EXIF réelles.")
    print("Pour des tests plus réalistes, utilisez des photos prises avec un appareil photo.")


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Crée des images de test pour valider les scripts d\'acquisition'
    )
    parser.add_argument(
        '--output-dir', '-o',
        type=str,
        default='test_images',
        help='Dossier de sortie (défaut: test_images)'
    )
    parser.add_argument(
        '--num-images', '-n',
        type=int,
        default=5,
        help='Nombre d\'images à créer (défaut: 5)'
    )
    
    args = parser.parse_args()
    create_test_images(args.output_dir, args.num_images)




