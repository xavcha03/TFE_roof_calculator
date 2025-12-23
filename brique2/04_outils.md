# Outils logiciels et bibliothèques utilisés

## Vue d'ensemble

Pour implémenter cette solution, on s'appuie sur plusieurs outils open-source éprouvés. Cette section décrit chaque outil, son rôle dans le pipeline et son utilisation.

## COLMAP

**Description :** Outil de photogrammétrie SfM/MVS en C++ développé à l'origine à l'ETH Zurich.

**Fonctionnalités :** COLMAP offre toute la chaîne de reconstruction 3D automatique :
- Détection de features
- Appariement
- Reconstruction sparse
- Densification
- Etc.

**Caractéristiques :**
- Considéré comme une référence académique
- Intègre des algorithmes de pointe (SIFT, bundle adjustment, etc.)
- Code source ouvert, testé par la communauté sur de nombreux jeux de données
- Standard de facto pour la reconstruction par images multiples

**Utilisation :** On peut l'utiliser via une interface graphique ou en ligne de commande, ce qui est pratique pour automatiser certaines étapes.

**Rôle dans le projet :** COLMAP peut être mobilisé pour effectuer l'orientation des photos et la génération du nuage de points dense de la toiture de façon reproductible.

## Meshroom (AliceVision)

**Description :** Application avec interface graphique qui repose sur la bibliothèque photogrammétrique AliceVision.

**Fonctionnalités :** Meshroom propose un pipeline nodal prêt à l'emploi pour la reconstruction 3D à partir d'images, très similaire à COLMAP dans les principes :
- Calibration
- Match
- SfM
- MVS
- Etc.

**Caractéristiques :**
- Interface conviviale : permet de visualiser et d'ajuster le flux de traitement via des nodes
- Utilise des algorithmes open-source reconnus (AKAZE, etc.)
- A fait ses preuves dans des domaines comme l'archéologie ou les effets spéciaux
- Supporte des fonctionnalités avancées comme la mise à l'échelle via des cibles codées

**Rôle dans le projet :** Meshroom offre une alternative tout-en-un pour obtenir le nuage de points si l'on privilégie une interface user-friendly, tout en restant dans l'open-source.

## Open3D

**Description :** Bibliothèque open-source en Python/C++ dédiée au traitement de données 3D (nuages de points, maillages, etc.).

**Fonctionnalités :** Open3D fournit des outils efficaces pour :
- Visualiser les nuages de points
- Filtrer les données
- Segmenter les nuages de points
- Détecter des primitives géométriques comme les plans via RANSAC

**Caractéristiques :**
- Réputée pour sa performance
- Facilité d'utilisation en Python
- Implémente des algorithmes de détection de primitives géométriques comme les plans via RANSAC

**Rôle dans le projet :** Open3D sera utilisée en phase de post-traitement du nuage de points dense :
- Charger le nuage
- Éventuellement le nettoyer (éliminer les points aberrants ou le sol si nécessaire)
- Extraire automatiquement les plans de toiture (grâce à sa fonction de segmentation de plan)

Cette facilité d'intégration en Python facilitera l'intégration de la détection des pans de toit dans notre pipeline automatisé.

## Résumé de l'utilisation

**COLMAP/Meshroom** serviront à produire le nuage de points métrique à partir des photos.

**Open3D** servira à exploiter ce nuage pour en extraire les mesures de toiture.

## Références

- Pour les détails sur l'extraction des pans avec Open3D : [07_extraction.md](07_extraction.md)
- Pour la justification du choix de ces outils : [03_justification.md](03_justification.md)
- Pour le pipeline complet : [02_methodologie.md](02_methodologie.md)




