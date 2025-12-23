# Brique 2 - Reconstruction par photogrammétrie multi-image

## Vue d'ensemble

Cette brique décrit la méthode de reconstruction 3D par photogrammétrie multi-image pour le métrage automatisé de toitures. Elle couvre l'ensemble du pipeline, depuis l'acquisition des images jusqu'à l'extraction des mesures de toiture.

## Objectif

Produire un nuage de points 3D dense et métrique représentant fidèlement la toiture, permettant d'extraire automatiquement les mesures nécessaires (aires de pans, pentes, longueurs de faîtages).

## Pipeline principal

1. **Acquisition** - Prise de vue photographique multi-angles ([05_acquisition.md](05_acquisition.md))
2. **Reconstruction 3D** - Structure-from-Motion et Multi-View Stereo ([06_reconstruction.md](06_reconstruction.md))
3. **Alignement métrique** - Mise à l'échelle et orientation du modèle ([06_reconstruction.md](06_reconstruction.md))
4. **Extraction des pans** - Segmentation automatique des plans de toiture ([07_extraction.md](07_extraction.md))
5. **Calcul des mesures** - Extraction des aires, pentes et longueurs ([07_extraction.md](07_extraction.md))

## Structure de la documentation

- **[01_introduction.md](01_introduction.md)** - Introduction à la photogrammétrie multi-image
- **[02_methodologie.md](02_methodologie.md)** - Description détaillée de la méthode et du pipeline
- **[03_justification.md](03_justification.md)** - Justification académique et technique du choix
- **[04_outils.md](04_outils.md)** - Outils logiciels et bibliothèques utilisés (COLMAP, Meshroom, Open3D)
- **[05_acquisition.md](05_acquisition.md)** - Spécifications des données d'entrée et conditions d'acquisition
- **[06_reconstruction.md](06_reconstruction.md)** - Pipeline de reconstruction 3D (SfM, MVS, alignement métrique)
- **[07_extraction.md](07_extraction.md)** - Méthode d'extraction automatique des pans de toiture
- **[08_avantages_limitations.md](08_avantages_limitations.md)** - Analyse critique : avantages et limitations

## Résultat attendu

À l'issue du pipeline, on dispose d'un **nuage de points 3D métrique** représentant fidèlement la toiture, à partir duquel on peut extraire :
- Les surfaces de chaque pan de toit (en m²)
- Les pentes des différents versants
- Les longueurs de faîtages et d'arêtes
- Toute autre mesure géométrique nécessaire

## Outils principaux

- **COLMAP** ou **Meshroom** : Reconstruction photogrammétrique (SfM/MVS)
- **Open3D** : Post-traitement et extraction des plans de toiture

Pour plus de détails, voir [04_outils.md](04_outils.md).
