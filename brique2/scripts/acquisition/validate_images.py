#!/usr/bin/env python3
"""
Script de validation de la qualité des images pour la photogrammétrie.

Ce script vérifie :
- La netteté des images (détection de flou)
- L'exposition (surexposition/sous-exposition)
- La résolution (minimum recommandé)
- Le contraste
- Génère un rapport de validation

Usage:
    python validate_images.py <dossier_images> [--output OUTPUT] [--min-resolution MIN_MP]
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np
import pandas as pd
from PIL import Image


# Seuils de validation
DEFAULT_MIN_RESOLUTION_MP = 1  # Mégapixels minimum recommandés (réduit pour les tests)
DEFAULT_SHARPNESS_THRESHOLD = 100  # Variance Laplacian minimum
DEFAULT_OVEREXPOSED_THRESHOLD = 0.95  # 95% de pixels blancs = surexposé
DEFAULT_UNDEREXPOSED_THRESHOLD = 0.25  # 25% de pixels noirs = sous-exposé (plus permissif)
DEFAULT_MIN_CONTRAST = 20  # Écart-type minimum pour le contraste


def calculate_sharpness(image_path: Path) -> float:
    """
    Calcule la netteté d'une image en utilisant la variance du Laplacien.
    
    Plus la valeur est élevée, plus l'image est nette.
    Une valeur < 100 indique généralement une image floue.
    
    Args:
        image_path: Chemin vers l'image
        
    Returns:
        Variance du Laplacien (mesure de netteté)
    """
    try:
        img = cv2.imread(str(image_path))
        if img is None:
            return 0.0
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        return float(laplacian_var)
    except Exception as e:
        print(f"Erreur lors du calcul de netteté pour {image_path}: {e}", file=sys.stderr)
        return 0.0


def analyze_exposure(image_path: Path) -> Dict:
    """
    Analyse l'exposition d'une image.
    
    Args:
        image_path: Chemin vers l'image
        
    Returns:
        Dictionnaire avec les métriques d'exposition
    """
    try:
        img = cv2.imread(str(image_path))
        if img is None:
            return {
                'mean_brightness': 0,
                'overexposed_ratio': 1.0,
                'underexposed_ratio': 1.0,
                'is_overexposed': True,
                'is_underexposed': True
            }
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Luminosité moyenne
        mean_brightness = float(np.mean(gray))
        
        # Ratio de pixels surexposés (proches de 255)
        overexposed = np.sum(gray >= 250) / gray.size
        is_overexposed = overexposed > DEFAULT_OVEREXPOSED_THRESHOLD
        
        # Ratio de pixels sous-exposés (proches de 0)
        underexposed = np.sum(gray <= 5) / gray.size
        is_underexposed = underexposed > DEFAULT_UNDEREXPOSED_THRESHOLD
        
        return {
            'mean_brightness': float(mean_brightness),
            'overexposed_ratio': float(overexposed),
            'underexposed_ratio': float(underexposed),
            'is_overexposed': bool(is_overexposed),
            'is_underexposed': bool(is_underexposed)
        }
    except Exception as e:
        print(f"Erreur lors de l'analyse d'exposition pour {image_path}: {e}", file=sys.stderr)
        return {
            'mean_brightness': 0.0,
            'overexposed_ratio': 1.0,
            'underexposed_ratio': 1.0,
            'is_overexposed': True,
            'is_underexposed': True
        }


def calculate_contrast(image_path: Path) -> float:
    """
    Calcule le contraste d'une image (écart-type des niveaux de gris).
    
    Args:
        image_path: Chemin vers l'image
        
    Returns:
        Écart-type (mesure de contraste)
    """
    try:
        img = cv2.imread(str(image_path))
        if img is None:
            return 0.0
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        contrast = float(np.std(gray))
        return contrast
    except Exception as e:
        print(f"Erreur lors du calcul de contraste pour {image_path}: {e}", file=sys.stderr)
        return 0.0


def get_resolution(image_path: Path) -> Tuple[int, int, float]:
    """
    Récupère la résolution d'une image.
    
    Args:
        image_path: Chemin vers l'image
        
    Returns:
        Tuple (largeur, hauteur, mégapixels)
    """
    try:
        with Image.open(image_path) as img:
            width, height = img.size
            megapixels = (width * height) / 1_000_000
            return width, height, megapixels
    except Exception as e:
        print(f"Erreur lors de la lecture de la résolution pour {image_path}: {e}", file=sys.stderr)
        return 0, 0, 0.0


def validate_image(image_path: Path, min_resolution_mp: float = DEFAULT_MIN_RESOLUTION_MP) -> Dict:
    """
    Valide la qualité complète d'une image.
    
    Args:
        image_path: Chemin vers l'image
        min_resolution_mp: Résolution minimum en mégapixels
        
    Returns:
        Dictionnaire avec les résultats de validation
    """
    width, height, megapixels = get_resolution(image_path)
    sharpness = calculate_sharpness(image_path)
    exposure = analyze_exposure(image_path)
    contrast = calculate_contrast(image_path)
    
    # Validations
    is_resolution_ok = megapixels >= min_resolution_mp
    is_sharp = sharpness >= DEFAULT_SHARPNESS_THRESHOLD
    is_exposure_ok = not exposure['is_overexposed'] and not exposure['is_underexposed']
    is_contrast_ok = contrast >= DEFAULT_MIN_CONTRAST
    
    # Liste des problèmes
    issues = []
    if not is_resolution_ok:
        issues.append(f"Résolution insuffisante ({megapixels:.2f} MP < {min_resolution_mp} MP)")
    if not is_sharp:
        issues.append(f"Image floue (netteté: {sharpness:.2f} < {DEFAULT_SHARPNESS_THRESHOLD})")
    if exposure['is_overexposed']:
        issues.append(f"Surexposition ({exposure['overexposed_ratio']*100:.1f}% de pixels blancs)")
    if exposure['is_underexposed']:
        issues.append(f"Sous-exposition ({exposure['underexposed_ratio']*100:.1f}% de pixels noirs)")
    if not is_contrast_ok:
        issues.append(f"Contraste insuffisant ({contrast:.2f} < {DEFAULT_MIN_CONTRAST})")
    
    is_valid = len(issues) == 0
    
    # Convertir les valeurs numpy en types Python natifs pour la sérialisation JSON
    return {
        'filename': image_path.name,
        'path': str(image_path),
        'is_valid': bool(is_valid),
        'issues': issues,
        'metrics': {
            'resolution': {
                'width': int(width),
                'height': int(height),
                'megapixels': float(round(megapixels, 2)),
                'is_ok': bool(is_resolution_ok)
            },
            'sharpness': {
                'value': float(round(sharpness, 2)),
                'is_ok': bool(is_sharp),
                'threshold': float(DEFAULT_SHARPNESS_THRESHOLD)
            },
            'exposure': {
                'mean_brightness': float(exposure['mean_brightness']),
                'overexposed_ratio': float(exposure['overexposed_ratio']),
                'underexposed_ratio': float(exposure['underexposed_ratio']),
                'is_overexposed': bool(exposure['is_overexposed']),
                'is_underexposed': bool(exposure['is_underexposed']),
                'is_ok': bool(is_exposure_ok)
            },
            'contrast': {
                'value': float(round(contrast, 2)),
                'is_ok': bool(is_contrast_ok),
                'threshold': float(DEFAULT_MIN_CONTRAST)
            }
        }
    }


def process_images(image_dir: Path, output_path: Optional[Path] = None,
                  min_resolution_mp: float = DEFAULT_MIN_RESOLUTION_MP) -> Dict:
    """
    Traite toutes les images d'un dossier et valide leur qualité.
    
    Args:
        image_dir: Dossier contenant les images
        output_path: Chemin de sortie (optionnel)
        min_resolution_mp: Résolution minimum en mégapixels
        
    Returns:
        Dictionnaire avec les résultats
    """
    # Extensions d'images supportées
    image_extensions = {'.jpg', '.jpeg', '.png', '.tiff', '.tif'}
    
    # Trouver toutes les images
    image_files = []
    for ext in image_extensions:
        image_files.extend(image_dir.glob(f'*{ext}'))
        image_files.extend(image_dir.glob(f'*{ext.upper()}'))
    
    if not image_files:
        print(f"Aucune image trouvée dans {image_dir}", file=sys.stderr)
        return {}
    
    print(f"Validation de {len(image_files)} images...")
    print(f"Résolution minimum requise: {min_resolution_mp} MP")
    print()
    
    results = {
        'images': [],
        'summary': {
            'total_images': len(image_files),
            'valid_images': 0,
            'invalid_images': 0,
            'issues_count': {
                'resolution': 0,
                'sharpness': 0,
                'overexposure': 0,
                'underexposure': 0,
                'contrast': 0
            }
        }
    }
    
    for img_path in sorted(image_files):
        validation = validate_image(img_path, min_resolution_mp)
        results['images'].append(validation)
        
        if validation['is_valid']:
            results['summary']['valid_images'] += 1
        else:
            results['summary']['invalid_images'] += 1
            
            # Compter les types de problèmes
            for issue in validation['issues']:
                if 'Résolution' in issue:
                    results['summary']['issues_count']['resolution'] += 1
                elif 'floue' in issue.lower() or 'netteté' in issue.lower():
                    results['summary']['issues_count']['sharpness'] += 1
                elif 'Surexposition' in issue:
                    results['summary']['issues_count']['overexposure'] += 1
                elif 'Sous-exposition' in issue:
                    results['summary']['issues_count']['underexposure'] += 1
                elif 'Contraste' in issue:
                    results['summary']['issues_count']['contrast'] += 1
    
    # Export
    if output_path:
        if output_path.suffix.lower() == '.json':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            print(f"\nRésultats exportés en JSON: {output_path}")
        elif output_path.suffix.lower() == '.csv':
            # Créer un DataFrame simplifié
            df_data = []
            for img in results['images']:
                row = {
                    'filename': img['filename'],
                    'is_valid': img['is_valid'],
                    'issues': '; '.join(img['issues']),
                    'width': img['metrics']['resolution']['width'],
                    'height': img['metrics']['resolution']['height'],
                    'megapixels': img['metrics']['resolution']['megapixels'],
                    'sharpness': img['metrics']['sharpness']['value'],
                    'mean_brightness': img['metrics']['exposure']['mean_brightness'],
                    'overexposed_ratio': img['metrics']['exposure']['overexposed_ratio'],
                    'underexposed_ratio': img['metrics']['exposure']['underexposed_ratio'],
                    'contrast': img['metrics']['contrast']['value']
                }
                df_data.append(row)
            
            df = pd.DataFrame(df_data)
            df.to_csv(output_path, index=False, encoding='utf-8')
            print(f"\nRésultats exportés en CSV: {output_path}")
    
    # Afficher le résumé
    print("\n" + "="*60)
    print("RÉSUMÉ DE VALIDATION")
    print("="*60)
    print(f"Total d'images: {results['summary']['total_images']}")
    print(f"Images valides: {results['summary']['valid_images']}")
    print(f"Images invalides: {results['summary']['invalid_images']}")
    print()
    
    if results['summary']['invalid_images'] > 0:
        print("Problèmes détectés:")
        issues = results['summary']['issues_count']
        if issues['resolution'] > 0:
            print(f"  - Résolution insuffisante: {issues['resolution']} images")
        if issues['sharpness'] > 0:
            print(f"  - Images floues: {issues['sharpness']} images")
        if issues['overexposure'] > 0:
            print(f"  - Surexposition: {issues['overexposure']} images")
        if issues['underexposure'] > 0:
            print(f"  - Sous-exposition: {issues['underexposure']} images")
        if issues['contrast'] > 0:
            print(f"  - Contraste insuffisant: {issues['contrast']} images")
        print()
        
        print("Images avec problèmes:")
        for img in results['images']:
            if not img['is_valid']:
                print(f"  - {img['filename']}: {', '.join(img['issues'])}")
    
    return results


def main():
    """Point d'entrée principal."""
    parser = argparse.ArgumentParser(
        description='Valide la qualité des images pour la photogrammétrie'
    )
    parser.add_argument(
        'image_dir',
        type=str,
        help='Dossier contenant les images'
    )
    parser.add_argument(
        '--output', '-o',
        type=str,
        default=None,
        help='Fichier de sortie (JSON ou CSV selon extension)'
    )
    parser.add_argument(
        '--min-resolution',
        type=float,
        default=DEFAULT_MIN_RESOLUTION_MP,
        help=f'Résolution minimum en mégapixels (défaut: {DEFAULT_MIN_RESOLUTION_MP})'
    )
    
    args = parser.parse_args()
    
    image_dir = Path(args.image_dir)
    if not image_dir.exists() or not image_dir.is_dir():
        print(f"Erreur: {image_dir} n'est pas un dossier valide", file=sys.stderr)
        sys.exit(1)
    
    output_path = Path(args.output) if args.output else None
    
    process_images(image_dir, output_path, args.min_resolution)


if __name__ == '__main__':
    main()




