# Pipeline de reconstruction 3D

## Vue d'ensemble

Ce document détaille les étapes du pipeline de reconstruction 3D par photogrammétrie, depuis les images jusqu'au nuage de points dense et métrique.

## 1. Structure-from-Motion (SfM)

### Objectif

Estimer les positions et orientations des caméras ainsi qu'une reconstruction 3D clairsemée (sparse) de la scène.

### Processus

1. **Détection de features** : Identification de points caractéristiques dans chaque image (par exemple via SIFT, AKAZE)
2. **Appariement** : Mise en correspondance de ces points entre images différentes
3. **Estimation de la géométrie** : Calcul des positions et orientations des caméras, ainsi que des paramètres internes (calibration)
4. **Reconstruction sparse** : Génération d'un nuage de points clairsemé (quelques milliers à dizaines de milliers de points)

### Résultat

Un modèle 3D clairsemé avec les positions des caméras, dans un repère arbitraire et à une échelle arbitraire.

## 2. Multi-View Stereo (MVS) et densification

### Objectif

Densifier le nuage de points en calculant la profondeur de chaque pixel en comparant les images (stéréovision multivue).

### Processus

Le logiciel identifie automatiquement des points homologues supplémentaires par corrélation d'intensité entre plusieurs photos d'une même zone. On obtient ainsi un nuage de points dense beaucoup plus fourni couvrant toute la surface du toit et son environnement.

**Densité typique :** Des centaines de milliers à plusieurs millions de points.

### Résultat

Cette densification ajoute les petits détails et la géométrie fine du toit qui n'étaient pas présents dans le nuage clairsemé initial.

**Note :** Il est possible aussi de générer un maillage 3D à partir de ce nuage dense (par exemple via la triangulation Poisson ou Delaunay), puis de le texturer en projetant les images d'origine, mais dans notre cas l'étape de maillage n'est pas indispensable pour le métrage. Le résultat principal attendu est un nuage de points dense et détaillé représentant la toiture.

## 3. Alignement métrique et orientation du modèle

### Problème de l'échelle arbitraire

Par défaut, la reconstruction photogrammétrique est calculée dans une échelle arbitraire (et un repère arbitraire). En effet, sans information de dimension connue, le modèle 3D obtenu a la bonne forme générale mais n'est pas à l'échelle réelle : il possède les proportions relatives correctes, mais pas d'unité de mesure absolue.

### Solutions pour l'alignement métrique

Pour obtenir un nuage de points métrique, il faut appliquer un facteur d'échelle. Cela peut se faire en mesurant une distance connue dans la scène (par exemple la longueur d'un pan de toit mesurée manuellement, ou la portée d'un élément dont on connaît les dimensions) et en ajustant le nuage en conséquence.

**Méthodes courantes :**

1. **Barre d'échelle ou cible** : Placer une barre d'échelle ou une cible de dimension connue visible sur quelques photos
2. **Points de contrôle au sol (GCP)** : Utiliser des points de contrôle au sol si l'on dispose de coordonnées mesurées
3. **Métadonnées GPS** : Exploiter les métadonnées GPS des images (dans le cas d'un drone) pour approximer l'échelle et l'orientation géoréférencée, mais la précision dépend de la qualité du GPS

**Dans notre pipeline :** On veillera donc à introduire une référence de longueur afin d'aligner le modèle dans une unité métrique fiable.

### Réorientation du modèle

On profite également de cette étape pour éventuellement réorienter le modèle reconstruit (par exemple, pivoter le nuage pour que le plan du sol soit horizontal et les faîtages de toit alignés à l'horizontale), car l'orientation initiale issue de SfM est elle aussi arbitraire.

### Résultat

Après ces réglages, on obtient un nuage de points scalé et correctement orienté, prêt pour l'extraction des mesures.

## Résultat final du pipeline

À l'issue de ces étapes, on dispose donc d'un **nuage de points 3D métrique** représentant fidèlement la toiture.

## Outils utilisés

Pour implémenter ce pipeline, on utilise :
- **COLMAP** ou **Meshroom** : Pour les étapes SfM et MVS
- Voir [04_outils.md](04_outils.md) pour plus de détails

## Paramètres et réglages

Les paramètres importants à régler incluent :
- **Recouvrement des images** : Au moins 60% recommandé (voir [05_acquisition.md](05_acquisition.md))
- **Seuils de correspondance** : Pour l'appariement des features
- **Paramètres de densification** : Pour contrôler la densité du nuage final
- **Référence métrique** : Distance connue pour l'alignement

## Suite du pipeline

Une fois le nuage de points métrique obtenu, l'étape suivante consiste à extraire automatiquement les pans de toiture. Voir [07_extraction.md](07_extraction.md) pour les détails.

## Références

- Pour les données d'entrée : [05_acquisition.md](05_acquisition.md)
- Pour les outils : [04_outils.md](04_outils.md)
- Pour la méthodologie générale : [02_methodologie.md](02_methodologie.md)




