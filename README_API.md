# Guide de démarrage - API Flask et Frontend Next.js

Ce guide explique comment démarrer l'application complète avec le serveur Flask et le frontend Next.js.

## Prérequis

- Python 3.x avec TensorFlow installé
- Node.js et npm installés
- Le modèle `unet_roof_best.keras` doit être présent dans le répertoire racine

## Installation

### Backend (Flask)

1. Installer les dépendances Python :
```bash
pip install -r requirements.txt
```

2. Vérifier que le modèle `unet_roof_best.keras` est présent dans le répertoire racine.

### Frontend (Next.js)

1. Aller dans le répertoire frontend :
```bash
cd frontend
```

2. Installer les dépendances :
```bash
npm install
```

## Démarrage

### 1. Démarrer le serveur Flask

Dans le répertoire racine du projet :
```bash
python serveurtest.py
```

Le serveur Flask sera accessible sur `http://localhost:5000`

### 2. Démarrer le frontend Next.js

Dans un autre terminal, aller dans le répertoire frontend :
```bash
cd frontend
npm run dev
```

Le frontend sera accessible sur `http://localhost:3000`

## Utilisation

1. Ouvrir votre navigateur sur `http://localhost:3000`
2. Cliquer sur "Prédiction" dans le menu
3. Uploadez une image contenant un toit
4. Visualisez les résultats : image originale, masque de probabilité, et masque binaire

## API Endpoints

### GET /api/health
Vérifie que l'API fonctionne.

### POST /api/predict
Endpoint principal pour la prédiction.

**Body (form-data):**
- `image`: fichier image (jpg, png, etc.)

**Réponse:**
```json
{
  "success": true,
  "roof_pixels": 8144,
  "threshold": 0.45,
  "image": "base64_encoded_image",
  "probability_mask": "base64_encoded_mask",
  "binary_mask": "base64_encoded_binary_mask"
}
```

## Notes

- Le modèle charge automatiquement au démarrage du serveur Flask
- Les images sont redimensionnées à 256x256 pixels pour le traitement
- Le seuil de binarisation est fixé à 0.45





