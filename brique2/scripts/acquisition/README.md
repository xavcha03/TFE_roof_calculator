# Scripts d'acquisition et validation d'images

Ce dossier contient les scripts Python pour valider et préparer les images avant la reconstruction photogrammétrique.

## Scripts disponibles

### 1. `extract_exif.py`

Extrait et vérifie les métadonnées EXIF des images.

**Usage :**
```bash
python extract_exif.py <dossier_images> [--output OUTPUT] [--format FORMAT]
```

**Exemples :**
```bash
# Extraction avec sortie JSON
python extract_exif.py ./images --output exif_data.json

# Extraction avec sortie CSV
python extract_exif.py ./images --output exif_data.csv --format csv
```

**Ce que le script vérifie :**
- Présence des métadonnées EXIF
- Métadonnées critiques (focale, dimensions, date)
- Cohérence des métadonnées entre images (même appareil, même résolution)

---

### 2. `validate_images.py`

Valide la qualité des images (netteté, exposition, résolution, contraste).

**Usage :**
```bash
python validate_images.py <dossier_images> [--output OUTPUT] [--min-resolution MIN_MP]
```

**Exemples :**
```bash
# Validation avec résolution par défaut (12 MP)
python validate_images.py ./images --output validation.json

# Validation avec résolution minimum personnalisée
python validate_images.py ./images --output validation.csv --min-resolution 20
```

**Ce que le script vérifie :**
- **Résolution** : Minimum 12 MP (configurable)
- **Netteté** : Détection de flou via variance du Laplacien
- **Exposition** : Détection de surexposition/sous-exposition
- **Contraste** : Vérification du contraste suffisant

**Métriques calculées :**
- Résolution en mégapixels
- Score de netteté (variance Laplacien)
- Luminosité moyenne
- Ratio de pixels surexposés/sous-exposés
- Contraste (écart-type)

---

### 3. `check_overlap.py`

Vérifie le recouvrement entre images successives.

**Usage :**
```bash
python check_overlap.py <dossier_images> [--output OUTPUT] [--min-overlap MIN] [--detector TYPE]
```

**Exemples :**
```bash
# Vérification avec recouvrement minimum de 60%
python check_overlap.py ./images --output recouvrement.json

# Vérification avec recouvrement minimum personnalisé
python check_overlap.py ./images --output recouvrement.csv --min-overlap 0.70

# Utilisation du détecteur ORB (plus rapide que SIFT)
python check_overlap.py ./images --detector orb
```

**Ce que le script vérifie :**
- Recouvrement estimé entre images consécutives
- Nombre de correspondances de features
- Fiabilité de l'estimation

**Détecteurs disponibles :**
- `sift` (défaut) : Plus précis, plus lent
- `orb` : Plus rapide, moins précis

---

## Installation des dépendances

Les scripts nécessitent les bibliothèques suivantes (déjà dans `requirements.txt`) :

```bash
pip install -r requirements.txt
```

Dépendances principales :
- `opencv-python-headless` : Traitement d'images et détection de features
- `exifread` : Extraction des métadonnées EXIF
- `pillow` : Lecture d'images
- `pandas` : Export CSV
- `numpy` : Calculs numériques

---

## Workflow recommandé

### 1. Après l'acquisition d'images

```bash
# 1. Vérifier la qualité des images
python validate_images.py ./mes_images --output validation_qualite.json

# 2. Vérifier les métadonnées EXIF
python extract_exif.py ./mes_images --output exif_data.json

# 3. Vérifier le recouvrement
python check_overlap.py ./mes_images --output recouvrement.json
```

### 2. Analyser les résultats

- **validation_qualite.json** : Identifie les images de mauvaise qualité
- **exif_data.json** : Vérifie la présence des métadonnées critiques
- **recouvrement.json** : Identifie les paires avec recouvrement insuffisant

### 3. Corriger si nécessaire

- Supprimer les images de mauvaise qualité
- Reprendre des images si recouvrement insuffisant
- Vérifier les paramètres de l'appareil si métadonnées manquantes

---

## Format de sortie

### JSON

Les scripts exportent des fichiers JSON structurés avec :
- Résultats par image
- Résumé global
- Métriques détaillées

### CSV

Les scripts peuvent aussi exporter en CSV pour analyse dans Excel/LibreOffice :
- Une ligne par image (ou paire d'images pour `check_overlap.py`)
- Colonnes avec les métriques principales

---

## Exemples de sortie

### `validate_images.py`

```
Validation de 25 images...
Résolution minimum requise: 12.0 MP

============================================================
RÉSUMÉ DE VALIDATION
============================================================
Total d'images: 25
Images valides: 23
Images invalides: 2

Problèmes détectés:
  - Images floues: 1 images
  - Surexposition: 1 images

Images avec problèmes:
  - IMG_001.jpg: Image floue (netteté: 45.23 < 100)
  - IMG_015.jpg: Surexposition (12.3% de pixels blancs)
```

### `extract_exif.py`

```
Traitement de 25 images...

=== Résumé ===
Total d'images: 25
EXIF complet: 23
EXIF incomplet: 2
EXIF manquant: 0
```

### `check_overlap.py`

```
Vérification du recouvrement pour 25 images...
Recouvrement minimum requis: 60%
Détecteur: SIFT

Traitement: IMG_001.jpg <-> IMG_002.jpg... ✓ 72.3% (suffisant)
Traitement: IMG_002.jpg <-> IMG_003.jpg... ✓ 68.1% (suffisant)
...

============================================================
RÉSUMÉ DU RECOUVREMENT
============================================================
Total de paires: 24
Recouvrement suffisant (≥60%): 22
Recouvrement insuffisant: 2
Estimations non fiables: 0
```

---

## Notes importantes

1. **Ordre des images** : Pour `check_overlap.py`, les images sont traitées dans l'ordre alphabétique. Assurez-vous que l'ordre correspond à l'ordre de prise de vue.

2. **Temps de traitement** : 
   - `validate_images.py` : Rapide (~1-2 secondes par image)
   - `extract_exif.py` : Très rapide (~0.1 seconde par image)
   - `check_overlap.py` : Plus lent (~5-10 secondes par paire avec SIFT, ~2-3 secondes avec ORB)

3. **Détecteur de features** : SIFT est plus précis mais nécessite OpenCV avec support SIFT. ORB est toujours disponible et plus rapide.

4. **Recouvrement estimé** : L'estimation du recouvrement est approximative. Elle donne une bonne indication mais n'est pas exacte à 100%.

---

## Dépannage

### Erreur : "SIFT not available"

Si vous obtenez une erreur avec SIFT, utilisez ORB :
```bash
python check_overlap.py ./images --detector orb
```

### Erreur : "No module named 'exifread'"

Installez les dépendances :
```bash
pip install -r requirements.txt
```

### Images non détectées

Vérifiez que les images ont les extensions suivantes :
- `.jpg`, `.jpeg`, `.png`, `.tiff`, `.tif` (insensible à la casse)

---

## Références

- [GUIDE_ACQUISITION.md](../../GUIDE_ACQUISITION.md) - Guide complet d'acquisition
- [05_acquisition.md](../../05_acquisition.md) - Spécifications techniques




