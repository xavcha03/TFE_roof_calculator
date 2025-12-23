# YouTube Frame Viewer

Application web pour visualiser des vidéos YouTube frame par frame avec une interface moderne et intuitive.

## Fonctionnalités

- 📹 Téléchargement de vidéos YouTube via URL
- 🖼️ Visualisation frame par frame
- ⏮️⏭️ Navigation avec boutons précédent/suivant
- 🎚️ Slider pour navigation rapide
- ⏱️ Affichage du timestamp correspondant à chaque frame
- 📊 Informations détaillées (nombre de frames, FPS, durée)

## Architecture

- **Backend**: Python FastAPI avec yt-dlp et OpenCV
- **Frontend**: React avec Vite

## Prérequis

- Python 3.8+
- Node.js 16+
- ffmpeg (requis par yt-dlp)

### Installation de ffmpeg

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Télécharger depuis https://ffmpeg.org/download.html

## Installation

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
```

## Démarrage

### 1. Démarrer le backend

```bash
cd backend
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
python main.py
```

Le serveur API sera accessible sur `http://localhost:8000`

### 2. Démarrer le frontend

Dans un nouveau terminal:

```bash
cd frontend
npm run dev
```

L'application sera accessible sur `http://localhost:3000`

## Utilisation

1. Ouvrez l'application dans votre navigateur
2. Entrez l'URL d'une vidéo YouTube dans le champ de saisie
3. Cliquez sur "Charger" pour télécharger et extraire les frames
4. Utilisez les contrôles pour naviguer frame par frame:
   - Boutons **Précédent** / **Suivant**
   - **Slider** pour navigation rapide
   - **Champ numérique** pour aller directement à une frame spécifique

## API Endpoints

- `POST /api/load-video` - Télécharge une vidéo YouTube
  - Body: `{ "url": "https://youtube.com/..." }`
  - Retourne: Informations sur la vidéo (ID, nombre de frames, FPS, etc.)

- `GET /api/frame/{video_id}/{frame_number}` - Récupère une frame spécifique
  - Retourne: Image JPEG de la frame

- `GET /api/video-info/{video_id}` - Informations sur une vidéo chargée

- `DELETE /api/video/{video_id}` - Supprime une vidéo du cache

## Structure du projet

```
youtube-frame-viewer/
├── backend/
│   ├── main.py              # Serveur FastAPI
│   ├── requirements.txt     # Dépendances Python
│   └── utils/
│       └── video_processor.py  # Extraction de frames
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Composant principal
│   │   ├── components/
│   │   │   ├── VideoViewer.jsx    # Visualisation frames
│   │   │   └── Controls.jsx       # Contrôles navigation
│   │   └── styles/
│   │       └── App.css
│   └── package.json
└── README.md
```

## Notes

- Les vidéos téléchargées sont stockées temporairement dans le répertoire système temp
- Les frames sont extraites à la volée lors de la navigation (lazy loading)
- Le cache des vidéos permet d'éviter de re-télécharger la même vidéo

## Dépannage

**Erreur "ffmpeg not found":**
- Assurez-vous que ffmpeg est installé et accessible dans votre PATH

**Erreur CORS:**
- Vérifiez que le backend est bien démarré sur le port 8000
- Vérifiez que le frontend utilise le bon port (3000 par défaut)

**Vidéo ne se charge pas:**
- Vérifiez que l'URL YouTube est valide
- Certaines vidéos peuvent être protégées ou indisponibles dans votre région




