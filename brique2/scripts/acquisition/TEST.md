# Guide de test des scripts d'acquisition

Ce guide explique comment tester les scripts d'acquisition et de validation d'images.

## Prérequis

### 1. Installation des dépendances

```bash
cd /home/xavier/projects/TFE
pip install -r requirements.txt
```

Vérifiez que les modules sont installés :
```bash
python3 -c "import cv2, exifread, PIL, pandas, numpy; print('✓ Toutes les dépendances sont installées')"
```

### 2. Préparer un dossier de test

Créez un dossier pour vos images de test :
```bash
mkdir -p /home/xavier/projects/TFE/test_images
```

---

## Méthode 1 : Tester avec vos propres images

Si vous avez déjà des images de toiture ou d'autres photos :

### Test rapide

```bash
cd /home/xavier/projects/TFE

# 1. Test extraction EXIF
python3 brique2/scripts/acquisition/extract_exif.py test_images --output test_exif.json

# 2. Test validation qualité
python3 brique2/scripts/acquisition/validate_images.py test_images --output test_validation.json

# 3. Test recouvrement (nécessite au moins 2 images)
python3 brique2/scripts/acquisition/check_overlap.py test_images --output test_overlap.json --detector orb
```

---

## Méthode 2 : Créer des images de test simples

Si vous n'avez pas d'images, vous pouvez créer des images de test avec Python :

### Créer des images de test

```python
# Créer un script create_test_images.py
from PIL import Image
import numpy as np
import os

# Créer un dossier de test
os.makedirs('test_images', exist_ok=True)

# Créer 5 images de test avec différentes caractéristiques
for i in range(5):
    # Image nette et bien exposée (4000x3000 = 12 MP)
    img = Image.new('RGB', (4000, 3000), color=(128, 128, 128))
    img.save(f'test_images/test_image_{i:02d}.jpg', quality=95)
    
print("Images de test créées dans test_images/")
```

Exécutez :
```bash
python3 create_test_images.py
```

---

## Méthode 3 : Télécharger des images de test

Vous pouvez télécharger des images de test depuis Internet :

```bash
# Exemple avec wget (si disponible)
cd /home/xavier/projects/TFE/test_images

# Télécharger quelques images d'exemple (remplacez par des URLs valides)
# wget https://example.com/image1.jpg
# wget https://example.com/image2.jpg
```

**Note :** Pour des tests réalistes, utilisez des photos prises avec un appareil photo réel (elles auront des métadonnées EXIF).

---

## Tests détaillés par script

### Test 1 : extract_exif.py

**Test basique :**
```bash
python3 brique2/scripts/acquisition/extract_exif.py test_images
```

**Test avec sortie JSON :**
```bash
python3 brique2/scripts/acquisition/extract_exif.py test_images --output exif_results.json
```

**Test avec sortie CSV :**
```bash
python3 brique2/scripts/acquisition/extract_exif.py test_images --output exif_results.csv --format csv
```

**Vérifications attendues :**
- Le script liste toutes les images trouvées
- Affiche un résumé (total, EXIF complet/incomplet)
- Génère un fichier de sortie si spécifié

**Si erreur "No module named 'exifread'" :**
```bash
pip install exifread
```

---

### Test 2 : validate_images.py

**Test basique :**
```bash
python3 brique2/scripts/acquisition/validate_images.py test_images
```

**Test avec sortie JSON :**
```bash
python3 brique2/scripts/acquisition/validate_images.py test_images --output validation_results.json
```

**Test avec résolution minimum personnalisée :**
```bash
python3 brique2/scripts/acquisition/validate_images.py test_images --min-resolution 8 --output validation_results.json
```

**Vérifications attendues :**
- Le script analyse chaque image
- Affiche les métriques (résolution, netteté, exposition, contraste)
- Génère un résumé avec les problèmes détectés
- Génère un fichier de sortie si spécifié

**Si erreur "No module named 'cv2'" :**
```bash
pip install opencv-python-headless
```

---

### Test 3 : check_overlap.py

**Important :** Ce script nécessite au moins 2 images.

**Test basique :**
```bash
python3 brique2/scripts/acquisition/check_overlap.py test_images
```

**Test avec détecteur ORB (plus rapide) :**
```bash
python3 brique2/scripts/acquisition/check_overlap.py test_images --detector orb
```

**Test avec recouvrement minimum personnalisé :**
```bash
python3 brique2/scripts/acquisition/check_overlap.py test_images --min-overlap 0.70 --output overlap_results.json
```

**Vérifications attendues :**
- Le script traite les paires d'images consécutives
- Affiche le recouvrement estimé pour chaque paire
- Génère un résumé avec les paires ayant un recouvrement suffisant/insuffisant
- Génère un fichier de sortie si spécifié

**Note sur SIFT :** Si vous obtenez une erreur avec SIFT, utilisez ORB (toujours disponible) :
```bash
python3 brique2/scripts/acquisition/check_overlap.py test_images --detector orb
```

---

## Test complet (workflow)

Pour tester le workflow complet :

```bash
cd /home/xavier/projects/TFE

# 1. Extraction EXIF
echo "=== Test extraction EXIF ==="
python3 brique2/scripts/acquisition/extract_exif.py test_images --output test_exif.json
echo ""

# 2. Validation qualité
echo "=== Test validation qualité ==="
python3 brique2/scripts/acquisition/validate_images.py test_images --output test_validation.json
echo ""

# 3. Vérification recouvrement (si au moins 2 images)
echo "=== Test recouvrement ==="
python3 brique2/scripts/acquisition/check_overlap.py test_images --output test_overlap.json --detector orb
echo ""

echo "=== Tests terminés ==="
echo "Vérifiez les fichiers JSON générés pour les résultats détaillés."
```

---

## Vérification des résultats

### Fichiers JSON générés

Les scripts génèrent des fichiers JSON structurés. Vous pouvez les examiner :

```bash
# Afficher le contenu (premières lignes)
head -20 test_exif.json
head -20 test_validation.json
head -20 test_overlap.json

# Ou avec Python pour un affichage formaté
python3 -m json.tool test_exif.json | head -50
```

### Fichiers CSV générés

Les fichiers CSV peuvent être ouverts dans Excel, LibreOffice, ou visualisés :

```bash
# Afficher avec pandas (si installé)
python3 -c "import pandas as pd; df = pd.read_csv('test_validation.csv'); print(df.head())"
```

---

## Tests avec images réelles de toiture

Pour des tests plus réalistes, utilisez des images réelles de toiture :

1. **Prenez quelques photos** d'un toit (même avec un smartphone)
2. **Assurez-vous d'avoir un recouvrement** entre les photos
3. **Placez-les dans test_images/**
4. **Exécutez les scripts**

Les résultats seront plus significatifs car :
- Les images auront des métadonnées EXIF réelles
- Le recouvrement pourra être estimé correctement
- Les métriques de qualité seront réalistes

---

## Dépannage

### Erreur : "Aucune image trouvée"

**Cause :** Le dossier ne contient pas d'images avec les extensions supportées.

**Solution :**
- Vérifiez que les images ont les extensions : `.jpg`, `.jpeg`, `.png`, `.tiff`, `.tif`
- Vérifiez le chemin du dossier
- Utilisez un chemin absolu si nécessaire

### Erreur : "ModuleNotFoundError"

**Solution :**
```bash
pip install -r requirements.txt
```

### Erreur : "SIFT not available"

**Solution :** Utilisez ORB à la place :
```bash
python3 brique2/scripts/acquisition/check_overlap.py test_images --detector orb
```

### Scripts très lents

**Pour check_overlap.py :**
- Utilisez `--detector orb` au lieu de SIFT (plus rapide)
- Réduisez le nombre d'images de test

**Pour validate_images.py :**
- C'est normal que ce soit un peu lent (analyse d'images)
- Pour de grandes quantités, traitez par lots

---

## Exemple de sortie attendue

### extract_exif.py
```
Traitement de 5 images...

=== Résumé ===
Total d'images: 5
EXIF complet: 3
EXIF incomplet: 2
EXIF manquant: 0
```

### validate_images.py
```
Validation de 5 images...
Résolution minimum requise: 12.0 MP

============================================================
RÉSUMÉ DE VALIDATION
============================================================
Total d'images: 5
Images valides: 4
Images invalides: 1
```

### check_overlap.py
```
Vérification du recouvrement pour 5 images...
Recouvrement minimum requis: 60%
Détecteur: ORB

Traitement: test_image_00.jpg <-> test_image_01.jpg... ⚠️  Estimation non fiable (12 correspondances)
...
```

---

## Prochaines étapes

Une fois les tests réussis :

1. **Utilisez les scripts sur vos vraies images** de toiture
2. **Consultez le GUIDE_ACQUISITION.md** pour les procédures d'acquisition
3. **Analysez les résultats** pour identifier les problèmes
4. **Corrigez les problèmes** détectés (images floues, recouvrement insuffisant, etc.)

---

## Support

Pour plus d'informations :
- [README.md](README.md) - Documentation des scripts
- [GUIDE_ACQUISITION.md](../../GUIDE_ACQUISITION.md) - Guide d'acquisition complet
- [05_acquisition.md](../../05_acquisition.md) - Spécifications techniques




