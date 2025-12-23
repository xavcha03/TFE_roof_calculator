# 🏠 Segmentation de Toits - Projet TFE

Projet d'intelligence artificielle pour la segmentation automatique de toits à partir d'images aériennes, utilisant un modèle U-Net entraîné avec TensorFlow.

## 📋 Table des matières

- [Description](#description)
- [Structure du projet](#structure-du-projet)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Architecture](#architecture)
- [Développement](#développement)

## 🎯 Description

Ce projet permet de :
- **Entraîner** un modèle de segmentation sémantique pour détecter les toits dans des images aériennes
- **Inférer** des masques de segmentation sur de nouvelles images
- **Servir** le modèle via une API Flask
- **Visualiser** les résultats via une interface web Next.js

## 📁 Structure du projet

```
TFE/
├── backend/              # API Flask pour servir le modèle
│   ├── serveurtest.py   # Serveur Flask principal
│   └── __init__.py
├── frontend/            # Interface web Next.js
│   ├── pages/           # Pages React
│   ├── styles/          # Styles CSS
│   └── package.json
├── notebooks/           # Notebooks Jupyter
│   ├── 00_exploration.ipynb      # Notebook d'exploration et d'entraînement
│   └── 01_inference_metré.ipynb  # Notebook de test et inférence
├── models/              # Modèles entraînés (ignorés par git)
│   └── .gitkeep
├── data/                # Dataset (ignoré par git)
├── Dockerfile           # Image Docker avec TensorFlow GPU
├── docker-compose.yml   # Configuration Docker Compose
├── requirements.txt     # Dépendances Python
├── start.sh            # Script de démarrage simplifié
└── README.md           # Ce fichier
```

## 🔧 Prérequis

### 1. Docker & Docker Compose

Assurez-vous d'avoir Docker et Docker Compose installés :

```bash
docker --version
docker-compose --version  # ou: docker compose version
```

### 2. NVIDIA Docker (pour GPU)

Sur WSL2, vérifiez que Docker a accès au GPU :

```bash
docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
```

Si cette commande affiche les informations de votre GPU (ex: RTX 5070), vous êtes prêt.

### 3. Données et modèles

- Placez votre dataset dans le dossier `data/` (ignoré par git)
- Placez vos modèles entraînés dans `models/` (ex: `models/unet_roof_best.keras`)

## 🚀 Installation

### 1. Cloner le projet

```bash
git clone <votre-repo-url>
cd TFE
```

### 2. Préparer les données

```bash
# Créer le dossier data/ si nécessaire
mkdir -p data models

# Ajouter votre dataset dans data/
# Ajouter vos modèles entraînés dans models/
```

### 3. Installer les dépendances du frontend

```bash
cd frontend
npm install
cd ..
```

## 💻 Utilisation

### Option 1 : Script de démarrage (recommandé)

```bash
./start.sh
```

Ce script :
- Vérifie les prérequis
- Construit l'image Docker si nécessaire
- Lance Jupyter Lab avec accès GPU

### Option 2 : Docker Compose

#### Démarrer Jupyter Lab

```bash
docker-compose up jupyter
```

Ou en arrière-plan :

```bash
docker-compose up -d jupyter
```

#### Démarrer le backend API

```bash
docker-compose up backend
```

### Option 3 : Docker manuel

#### Construire l'image

```bash
docker build -t tf-ngc-custom:25.02 .
```

#### Lancer Jupyter Lab

```bash
docker run --rm -it --gpus all \
  --ipc=host --ulimit memlock=-1 --ulimit stack=67108864 \
  -p 8888:8888 \
  -v "$PWD":/workspace -w /workspace \
  tf-ngc-custom:25.02
```

### Accéder à Jupyter Lab

Une fois le conteneur démarré, vous verrez une URL du type :

```
http://127.0.0.1:8888/lab?token=XXXX
```

Ouvrez cette URL dans votre navigateur ou configurez Cursor pour utiliser ce serveur Jupyter.

### Démarrer le frontend

Dans un terminal séparé :

```bash
cd frontend
npm run dev
```

Le frontend sera accessible sur `http://localhost:3000`

### Démarrer le backend API

Dans un terminal séparé (ou via docker-compose) :

```bash
# Avec Docker
docker-compose up backend

# Ou localement (si vous avez l'environnement Python)
cd backend
python serveurtest.py
```

L'API sera accessible sur `http://localhost:5000`

## 🏗️ Architecture

### Backend (Flask)

- **Port** : 5000
- **Endpoints** :
  - `GET /api/health` : Vérification de santé
  - `POST /api/predict` : Prédiction de segmentation (envoi d'image)

### Frontend (Next.js)

- **Port** : 3000
- Interface utilisateur pour uploader des images et visualiser les résultats

### Jupyter Lab

- **Port** : 8888
- Environnement pour l'entraînement et les tests dans les notebooks

## 🔬 Développement

### Vérifier l'accès GPU

Dans un notebook Jupyter :

```python
import tensorflow as tf
print(f"TensorFlow version: {tf.__version__}")
print(f"GPU devices: {tf.config.list_physical_devices('GPU')}")
```

### Rebuild l'image Docker

Si vous modifiez `requirements.txt` ou `Dockerfile` :

```bash
docker build --no-cache -t tf-ngc-custom:25.02 .
```

### Problèmes courants

#### NumPy 2.x incompatible

Si TensorFlow plante avec une erreur NumPy, assurez-vous que `requirements.txt` contient :

```
numpy<2
```

Puis rebuild :

```bash
docker build --no-cache -t tf-ngc-custom:25.02 .
```

#### Port déjà utilisé

Modifiez le port dans `docker-compose.yml` ou la commande Docker :

```yaml
ports:
  - "8889:8888"  # Utilisez 8889 au lieu de 8888
```

## 📝 Notes importantes

- Le dossier `data/` et `models/` sont ignorés par git (fichiers trop volumineux)
- Les notebooks sont dans `notebooks/`
- Le backend est dans `backend/`
- Le frontend est dans `frontend/`

## 📄 Licence

[À compléter selon votre licence]

## 👤 Auteur

[Votre nom]

---

**Note** : Ce projet utilise TensorFlow 2.17.0 via l'image NVIDIA NGC pour un support GPU optimal.
