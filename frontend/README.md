# Frontend - Segmentation de Toits

Application Next.js pour l'interface utilisateur du projet de segmentation de toits.

## Installation

```bash
cd frontend
npm install
```

## Démarrage

```bash
npm run dev
```

L'application sera accessible sur [http://localhost:3000](http://localhost:3000)

## Structure

- `pages/index.js` - Page d'accueil avec explication du projet
- `pages/predict.js` - Page pour uploader une image et afficher les résultats
- `styles/globals.css` - Styles globaux

## Configuration

L'API Flask doit être démarrée sur `http://localhost:5000` pour que l'application fonctionne.

Pour changer l'URL de l'API, modifiez la ligne dans `pages/predict.js` :
```javascript
const response = await fetch('http://localhost:5000/api/predict', {
```





