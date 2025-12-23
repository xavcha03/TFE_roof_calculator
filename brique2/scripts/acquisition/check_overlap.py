#!/usr/bin/env python3
"""
Script de vérification du recouvrement entre images pour la photogrammétrie.

Ce script estime le recouvrement entre images successives en utilisant
la détection de features (SIFT/ORB) et génère un rapport.

Le recouvrement minimum recommandé est de 60% pour une reconstruction fiable.

Usage:
    python check_overlap.py <dossier_images> [--output OUTPUT] [--min-overlap MIN]
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np
import pandas as pd


# Seuils
DEFAULT_MIN_OVERLAP = 0.60  # 60% de recouvrement minimum
DEFAULT_MIN_MATCHES = 50  # Nombre minimum de correspondances pour estimer le recouvrement


def detect_features(image_path: Path, detector_type: str = 'sift') -> Tuple[np.ndarray, np.ndarray]:
    """
    Détecte les features dans une image.
    
    Args:
        image_path: Chemin vers l'image
        detector_type: Type de détecteur ('sift' ou 'orb')
        
    Returns:
        Tuple (keypoints, descriptors)
    """
    try:
        img = cv2.imread(str(image_path))
        if img is None:
            return np.array([]), np.array([])
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        if detector_type.lower() == 'sift':
            detector = cv2.SIFT_create()
        elif detector_type.lower() == 'orb':
            detector = cv2.ORB_create()
        else:
            raise ValueError(f"Détecteur non supporté: {detector_type}")
        
        keypoints, descriptors = detector.detectAndCompute(gray, None)
        
        if descriptors is None:
            return np.array([]), np.array([])
        
        return keypoints, descriptors
    except Exception as e:
        print(f"Erreur lors de la détection de features pour {image_path}: {e}", file=sys.stderr)
        return np.array([]), np.array([])


def match_features(desc1: np.ndarray, desc2: np.ndarray, 
                  detector_type: str = 'sift') -> List[cv2.DMatch]:
    """
    Apparie les features entre deux images.
    
    Args:
        desc1: Descripteurs de la première image
        desc2: Descripteurs de la deuxième image
        detector_type: Type de détecteur utilisé
        
    Returns:
        Liste des correspondances
    """
    if desc1 is None or desc2 is None or len(desc1) == 0 or len(desc2) == 0:
        return []
    
    try:
        if detector_type.lower() == 'sift':
            # SIFT utilise des descripteurs à 128 dimensions (float32)
            matcher = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
            matches = matcher.knnMatch(desc1, desc2, k=2)
            
            # Appliquer le ratio test de Lowe
            good_matches = []
            for match_pair in matches:
                if len(match_pair) == 2:
                    m, n = match_pair
                    if m.distance < 0.75 * n.distance:
                        good_matches.append(m)
            return good_matches
        elif detector_type.lower() == 'orb':
            # ORB utilise des descripteurs binaires (uint8)
            matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
            matches = matcher.match(desc1, desc2)
            return matches
        else:
            return []
    except Exception as e:
        print(f"Erreur lors de l'appariement: {e}", file=sys.stderr)
        return []


def estimate_overlap(image1_path: Path, image2_path: Path, 
                    detector_type: str = 'sift') -> Tuple[float, int, bool]:
    """
    Estime le recouvrement entre deux images.
    
    L'estimation est basée sur le nombre de correspondances de features
    détectées entre les deux images. Plus il y a de correspondances,
    plus le recouvrement est important.
    
    Args:
        image1_path: Chemin vers la première image
        image2_path: Chemin vers la deuxième image
        detector_type: Type de détecteur ('sift' ou 'orb')
        
    Returns:
        Tuple (ratio_recouvrement_estimé, nombre_correspondances, estimation_fiable)
    """
    # Détecter les features dans les deux images
    kp1, desc1 = detect_features(image1_path, detector_type)
    kp2, desc2 = detect_features(image2_path, detector_type)
    
    if len(kp1) == 0 or len(kp2) == 0:
        return 0.0, 0, False
    
    # Apparier les features
    matches = match_features(desc1, desc2, detector_type)
    num_matches = len(matches)
    
    if num_matches < DEFAULT_MIN_MATCHES:
        return 0.0, num_matches, False
    
    # Estimation du recouvrement basée sur le ratio de correspondances
    # Cette estimation est approximative mais donne une bonne indication
    # Plus il y a de correspondances, plus le recouvrement est important
    min_features = min(len(kp1), len(kp2))
    max_features = max(len(kp1), len(kp2))
    
    # Ratio basé sur les correspondances par rapport au nombre de features
    # On utilise une heuristique : si on a beaucoup de correspondances,
    # c'est qu'il y a un bon recouvrement
    match_ratio = num_matches / min_features
    
    # Normaliser pour obtenir une estimation entre 0 et 1
    # Cette formule est empirique et peut être ajustée
    estimated_overlap = min(1.0, match_ratio * 2.0)  # Facteur empirique
    
    # L'estimation est fiable si on a assez de correspondances
    is_reliable = num_matches >= DEFAULT_MIN_MATCHES
    
    return estimated_overlap, num_matches, is_reliable


def process_images(image_dir: Path, output_path: Optional[Path] = None,
                  min_overlap: float = DEFAULT_MIN_OVERLAP,
                  detector_type: str = 'sift') -> Dict:
    """
    Traite toutes les images d'un dossier et vérifie le recouvrement.
    
    Args:
        image_dir: Dossier contenant les images
        output_path: Chemin de sortie (optionnel)
        min_overlap: Recouvrement minimum requis (0.0 à 1.0)
        detector_type: Type de détecteur ('sift' ou 'orb')
        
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
    
    image_files = sorted(image_files)
    
    if len(image_files) < 2:
        print("Au moins 2 images sont nécessaires pour vérifier le recouvrement", file=sys.stderr)
        return {}
    
    print(f"Vérification du recouvrement pour {len(image_files)} images...")
    print(f"Recouvrement minimum requis: {min_overlap*100:.0f}%")
    print(f"Détecteur: {detector_type.upper()}")
    print()
    
    results = {
        'image_pairs': [],
        'summary': {
            'total_pairs': len(image_files) - 1,
            'pairs_with_sufficient_overlap': 0,
            'pairs_with_insufficient_overlap': 0,
            'pairs_unreliable': 0,
            'min_overlap': min_overlap
        }
    }
    
    # Vérifier le recouvrement entre images consécutives
    for i in range(len(image_files) - 1):
        img1_path = image_files[i]
        img2_path = image_files[i + 1]
        
        print(f"Traitement: {img1_path.name} <-> {img2_path.name}...", end=' ')
        
        overlap, num_matches, is_reliable = estimate_overlap(
            img1_path, img2_path, detector_type
        )
        
        has_sufficient_overlap = overlap >= min_overlap
        
        pair_result = {
            'image1': img1_path.name,
            'image2': img2_path.name,
            'overlap_ratio': round(overlap, 3),
            'overlap_percent': round(overlap * 100, 1),
            'num_matches': num_matches,
            'is_reliable': is_reliable,
            'has_sufficient_overlap': has_sufficient_overlap
        }
        
        results['image_pairs'].append(pair_result)
        
        if not is_reliable:
            results['summary']['pairs_unreliable'] += 1
            print(f"⚠️  Estimation non fiable ({num_matches} correspondances)")
        elif has_sufficient_overlap:
            results['summary']['pairs_with_sufficient_overlap'] += 1
            print(f"✓ {overlap*100:.1f}% (suffisant)")
        else:
            results['summary']['pairs_with_insufficient_overlap'] += 1
            print(f"✗ {overlap*100:.1f}% (insuffisant, minimum: {min_overlap*100:.0f}%)")
    
    # Export
    if output_path:
        if output_path.suffix.lower() == '.json':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            print(f"\nRésultats exportés en JSON: {output_path}")
        elif output_path.suffix.lower() == '.csv':
            # Créer un DataFrame
            df_data = []
            for pair in results['image_pairs']:
                row = {
                    'image1': pair['image1'],
                    'image2': pair['image2'],
                    'overlap_percent': pair['overlap_percent'],
                    'num_matches': pair['num_matches'],
                    'is_reliable': pair['is_reliable'],
                    'has_sufficient_overlap': pair['has_sufficient_overlap']
                }
                df_data.append(row)
            
            df = pd.DataFrame(df_data)
            df.to_csv(output_path, index=False, encoding='utf-8')
            print(f"\nRésultats exportés en CSV: {output_path}")
    
    # Afficher le résumé
    print("\n" + "="*60)
    print("RÉSUMÉ DU RECOUVREMENT")
    print("="*60)
    print(f"Total de paires: {results['summary']['total_pairs']}")
    print(f"Recouvrement suffisant (≥{min_overlap*100:.0f}%): {results['summary']['pairs_with_sufficient_overlap']}")
    print(f"Recouvrement insuffisant: {results['summary']['pairs_with_insufficient_overlap']}")
    print(f"Estimations non fiables: {results['summary']['pairs_unreliable']}")
    print()
    
    if results['summary']['pairs_with_insufficient_overlap'] > 0:
        print("⚠️  ATTENTION: Certaines paires d'images ont un recouvrement insuffisant:")
        for pair in results['image_pairs']:
            if not pair['has_sufficient_overlap'] and pair['is_reliable']:
                print(f"  - {pair['image1']} <-> {pair['image2']}: {pair['overlap_percent']:.1f}%")
        print()
        print("Recommandation: Prendre plus d'images avec un meilleur recouvrement.")
    
    if results['summary']['pairs_unreliable'] > 0:
        print("⚠️  ATTENTION: Certaines paires n'ont pas pu être évaluées de manière fiable:")
        for pair in results['image_pairs']:
            if not pair['is_reliable']:
                print(f"  - {pair['image1']} <-> {pair['image2']}: seulement {pair['num_matches']} correspondances")
        print()
        print("Recommandation: Vérifier que les images sont bien de la même scène.")
    
    return results


def main():
    """Point d'entrée principal."""
    parser = argparse.ArgumentParser(
        description='Vérifie le recouvrement entre images pour la photogrammétrie'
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
        '--min-overlap',
        type=float,
        default=DEFAULT_MIN_OVERLAP,
        help=f'Recouvrement minimum requis (0.0 à 1.0, défaut: {DEFAULT_MIN_OVERLAP})'
    )
    parser.add_argument(
        '--detector',
        type=str,
        choices=['sift', 'orb'],
        default='sift',
        help='Type de détecteur de features (sift ou orb, défaut: sift)'
    )
    
    args = parser.parse_args()
    
    image_dir = Path(args.image_dir)
    if not image_dir.exists() or not image_dir.is_dir():
        print(f"Erreur: {image_dir} n'est pas un dossier valide", file=sys.stderr)
        sys.exit(1)
    
    if not 0.0 <= args.min_overlap <= 1.0:
        print(f"Erreur: --min-overlap doit être entre 0.0 et 1.0", file=sys.stderr)
        sys.exit(1)
    
    output_path = Path(args.output) if args.output else None
    
    process_images(image_dir, output_path, args.min_overlap, args.detector)


if __name__ == '__main__':
    main()
