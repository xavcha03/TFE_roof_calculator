# 🔄 Guide de migration vers la nouvelle structure

Ce guide vous aide à migrer votre projet vers la nouvelle structure organisée.

## ✅ Changements effectués

### Structure réorganisée

- ✅ `dockerfile` → `Dockerfile` (convention Docker)
- ✅ Notebooks déplacés dans `notebooks/`
- ✅ Backend déplacé dans `backend/`
- ✅ Création du dossier `models/` pour les modèles entraînés

### Nouveaux fichiers

- ✅ `docker-compose.yml` : Simplifie le lancement des conteneurs
- ✅ `start.sh` : Script de démarrage pour Jupyter
- ✅ `start-backend.sh` : Script de démarrage pour l'API
- ✅ `.dockerignore` : Optimise les builds Docker
- ✅ `README.md` : Documentation principale complète

## 📋 Actions à faire manuellement

### 1. Déplacer le modèle entraîné

Si vous avez `unet_roof_best.keras` à la racine :

```bash
mv unet_roof_best.keras models/
```

### 2. Vérifier les chemins dans vos notebooks

Les notebooks dans `notebooks/` doivent maintenant utiliser des chemins relatifs depuis leur nouveau emplacement :

- `data/` → `../data/` (depuis notebooks/)
- `models/` → `../models/` (depuis notebooks/)

### 3. Mettre à jour les imports Python

Si vous avez des imports dans vos notebooks qui référencent des modules à la racine, ajustez-les.

### 4. Nettoyer les anciens fichiers (optionnel)

Vous pouvez supprimer l'ancien `Readme.md` si vous préférez utiliser uniquement `README.md` :

```bash
rm Readme.md
```

Ou le renommer en `README_OLD.md` pour référence.

### 5. Vérifier le .gitignore

Assurez-vous que tous les fichiers sensibles/volumineux sont bien ignorés :

```bash
git status
```

Les dossiers suivants ne devraient **pas** apparaître :
- `data/`
- `models/`
- `outputs/`
- `photo_test/`
- `Roof-Seg-2-3/`
- `tf/` (environnement virtuel)

## 🚀 Tester la nouvelle structure

### 1. Tester Jupyter Lab

```bash
./start.sh
```

Ou avec docker-compose :

```bash
docker-compose up jupyter
```

### 2. Tester le backend

```bash
./start-backend.sh
```

Ou avec docker-compose :

```bash
docker-compose up backend
```

### 3. Vérifier les chemins

Dans un notebook, testez :

```python
import os
from pathlib import Path

# Vérifier que les chemins sont corrects
print("Notebooks:", Path.cwd())
print("Data existe:", Path("../data").exists())
print("Models existe:", Path("../models").exists())
```

## 📝 Notes importantes

- Les volumes Docker montent toujours la racine du projet (`$PWD:/workspace`)
- Depuis les conteneurs, tous les fichiers sont accessibles depuis `/workspace`
- Les chemins relatifs dans les notebooks doivent tenir compte de leur emplacement dans `notebooks/`

## ❓ Problèmes courants

### Le modèle n'est pas trouvé

Vérifiez que le modèle est dans `models/unet_roof_best.keras` et que le chemin dans `backend/serveurtest.py` est correct (`models/unet_roof_best.keras`).

### Les notebooks ne trouvent pas les données

Ajustez les chemins dans vos notebooks pour utiliser `../data/` au lieu de `data/` si nécessaire.

### Docker Compose ne trouve pas les services

Vérifiez que vous êtes à la racine du projet et que `docker-compose.yml` est présent.


