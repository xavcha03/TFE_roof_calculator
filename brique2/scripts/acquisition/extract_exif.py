#!/usr/bin/env python3
"""
Script d'extraction et vérification des métadonnées EXIF des images.

Ce script extrait les métadonnées EXIF des images et vérifie leur présence
et cohérence pour la photogrammétrie.

Usage:
    python extract_exif.py <dossier_images> [--output OUTPUT] [--format FORMAT]
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import exifread
import pandas as pd
from PIL import Image


# Métadonnées critiques pour la photogrammétrie
CRITICAL_EXIF_TAGS = [
    'EXIF FocalLength',           # Focale
    'EXIF FocalLengthIn35mmFilm', # Focale équivalente 35mm
    'Image Make',                  # Marque appareil
    'Image Model',                 # Modèle appareil
    'EXIF DateTimeOriginal',       # Date de prise de vue
    'EXIF PixelXDimension',       # Largeur en pixels
    'EXIF PixelYDimension',       # Hauteur en pixels
]


def extract_exif_data(image_path: Path) -> Tuple[Dict, Dict]:
    """
    Extrait les métadonnées EXIF d'une image.
    
    Args:
        image_path: Chemin vers l'image
        
    Returns:
        Tuple de (métadonnées complètes, métadonnées critiques)
    """
    exif_data = {}
    critical_data = {}
    
    try:
        # Extraction avec exifread (plus complet)
        with open(image_path, 'rb') as f:
            tags = exifread.process_file(f, details=False)
            
        for tag in tags.keys():
            if tag not in ['JPEGThumbnail', 'TIFFThumbnail', 'Filename', 'EXIF MakerNote']:
                value = str(tags[tag])
                exif_data[tag] = value
                
                # Extraire les métadonnées critiques
                if tag in CRITICAL_EXIF_TAGS:
                    critical_data[tag] = value
        
        # Extraction complémentaire avec PIL pour certaines infos
        with Image.open(image_path) as img:
            exif_data['Image Width'] = str(img.width)
            exif_data['Image Height'] = str(img.height)
            exif_data['Image Format'] = img.format
            exif_data['Image Mode'] = str(img.mode)
            
            # Ajouter aux critiques si manquant
            if 'EXIF PixelXDimension' not in critical_data:
                critical_data['Image Width'] = str(img.width)
            if 'EXIF PixelYDimension' not in critical_data:
                critical_data['Image Height'] = str(img.height)
                
    except Exception as e:
        print(f"Erreur lors de l'extraction EXIF de {image_path}: {e}", file=sys.stderr)
        return {}, {}
    
    return exif_data, critical_data


def check_exif_completeness(critical_data: Dict) -> Tuple[bool, List[str]]:
    """
    Vérifie la complétude des métadonnées critiques.
    
    Args:
        critical_data: Dictionnaire des métadonnées critiques
        
    Returns:
        Tuple (est_complet, liste_des_manquants)
    """
    missing = []
    
    # Vérifier la présence de la focale (au moins une des deux)
    has_focal = 'EXIF FocalLength' in critical_data or 'EXIF FocalLengthIn35mmFilm' in critical_data
    if not has_focal:
        missing.append('Focale (FocalLength ou FocalLengthIn35mmFilm)')
    
    # Vérifier les dimensions
    has_dimensions = ('EXIF PixelXDimension' in critical_data or 'Image Width' in critical_data) and \
                     ('EXIF PixelYDimension' in critical_data or 'Image Height' in critical_data)
    if not has_dimensions:
        missing.append('Dimensions (PixelXDimension/PixelYDimension ou Image Width/Height)')
    
    # Vérifier la date (optionnel mais recommandé)
    if 'EXIF DateTimeOriginal' not in critical_data:
        missing.append('Date de prise de vue (DateTimeOriginal) - recommandé')
    
    return len(missing) == 0, missing


def validate_exif_consistency(all_exif_data: List[Dict]) -> Dict:
    """
    Valide la cohérence des métadonnées EXIF entre images.
    
    Args:
        all_exif_data: Liste de dictionnaires de métadonnées par image
        
    Returns:
        Dictionnaire avec les résultats de validation
    """
    validation = {
        'consistent_camera': True,
        'consistent_resolution': True,
        'consistent_focal': True,
        'issues': []
    }
    
    if len(all_exif_data) < 2:
        return validation
    
    # Extraire les valeurs uniques
    cameras = set()
    resolutions = set()
    focals = set()
    
    for exif in all_exif_data:
        camera = f"{exif.get('Image Make', '')} {exif.get('Image Model', '')}".strip()
        if camera:
            cameras.add(camera)
        
        width = exif.get('EXIF PixelXDimension') or exif.get('Image Width', '')
        height = exif.get('EXIF PixelYDimension') or exif.get('Image Height', '')
        if width and height:
            resolutions.add(f"{width}x{height}")
        
        focal = exif.get('EXIF FocalLength') or exif.get('EXIF FocalLengthIn35mmFilm', '')
        if focal:
            focals.add(focal)
    
    # Vérifier la cohérence
    if len(cameras) > 1:
        validation['consistent_camera'] = False
        validation['issues'].append(f"Plusieurs appareils détectés: {', '.join(cameras)}")
    
    if len(resolutions) > 1:
        validation['consistent_resolution'] = False
        validation['issues'].append(f"Plusieurs résolutions détectées: {', '.join(resolutions)}")
    
    if len(focals) > 1:
        validation['consistent_focal'] = False
        validation['issues'].append(f"Plusieurs focales détectées: {', '.join(focals)}")
    
    return validation


def process_images(image_dir: Path, output_path: Optional[Path] = None, 
                  output_format: str = 'json') -> Dict:
    """
    Traite toutes les images d'un dossier et extrait leurs métadonnées EXIF.
    
    Args:
        image_dir: Dossier contenant les images
        output_path: Chemin de sortie (optionnel)
        output_format: Format de sortie ('json' ou 'csv')
        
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
    
    print(f"Traitement de {len(image_files)} images...")
    
    results = {
        'images': [],
        'summary': {
            'total_images': len(image_files),
            'complete_exif': 0,
            'incomplete_exif': 0,
            'missing_exif': 0
        }
    }
    
    all_exif_data = []
    
    for img_path in sorted(image_files):
        exif_data, critical_data = extract_exif_data(img_path)
        
        is_complete, missing = check_exif_completeness(critical_data)
        
        image_result = {
            'filename': img_path.name,
            'path': str(img_path),
            'exif_complete': is_complete,
            'missing_tags': missing,
            'critical_exif': critical_data,
            'all_exif': exif_data
        }
        
        results['images'].append(image_result)
        all_exif_data.append(exif_data)
        
        if not exif_data:
            results['summary']['missing_exif'] += 1
        elif is_complete:
            results['summary']['complete_exif'] += 1
        else:
            results['summary']['incomplete_exif'] += 1
    
    # Validation de cohérence
    results['consistency'] = validate_exif_consistency(all_exif_data)
    
    # Export
    if output_path:
        if output_format.lower() == 'json':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            print(f"Résultats exportés en JSON: {output_path}")
        elif output_format.lower() == 'csv':
            # Créer un DataFrame simplifié
            df_data = []
            for img in results['images']:
                row = {
                    'filename': img['filename'],
                    'exif_complete': img['exif_complete'],
                    'missing_tags': '; '.join(img['missing_tags']),
                }
                # Ajouter les métadonnées critiques
                for key, value in img['critical_exif'].items():
                    row[key] = value
                df_data.append(row)
            
            df = pd.DataFrame(df_data)
            df.to_csv(output_path, index=False, encoding='utf-8')
            print(f"Résultats exportés en CSV: {output_path}")
    
    # Afficher le résumé
    print("\n=== Résumé ===")
    print(f"Total d'images: {results['summary']['total_images']}")
    print(f"EXIF complet: {results['summary']['complete_exif']}")
    print(f"EXIF incomplet: {results['summary']['incomplete_exif']}")
    print(f"EXIF manquant: {results['summary']['missing_exif']}")
    
    if results['consistency']['issues']:
        print("\n=== Problèmes de cohérence ===")
        for issue in results['consistency']['issues']:
            print(f"  - {issue}")
    
    return results


def main():
    """Point d'entrée principal."""
    parser = argparse.ArgumentParser(
        description='Extrait et vérifie les métadonnées EXIF des images'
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
        '--format', '-f',
        type=str,
        choices=['json', 'csv'],
        default='json',
        help='Format de sortie (json ou csv)'
    )
    
    args = parser.parse_args()
    
    image_dir = Path(args.image_dir)
    if not image_dir.exists() or not image_dir.is_dir():
        print(f"Erreur: {image_dir} n'est pas un dossier valide", file=sys.stderr)
        sys.exit(1)
    
    output_path = Path(args.output) if args.output else None
    if output_path and output_path.suffix.lower() == '.csv':
        args.format = 'csv'
    elif output_path and output_path.suffix.lower() == '.json':
        args.format = 'json'
    
    process_images(image_dir, output_path, args.format)


if __name__ == '__main__':
    main()




