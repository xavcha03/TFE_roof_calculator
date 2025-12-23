# Méthodologie - Pipeline photogrammétrique

## Vue d'ensemble

Le pipeline de reconstruction photogrammétrique transforme un ensemble de photographies en un nuage de points 3D dense et métrique représentant la toiture. Cette section décrit les étapes principales du processus.

## Étapes du pipeline

### 1. Structure-from-Motion (SfM)

La première étape consiste à estimer les positions et orientations des caméras ainsi qu'une reconstruction 3D clairsemée (sparse) de la scène.

**Processus :**
- Détection de points caractéristiques (features) dans chaque image (par exemple via SIFT, AKAZE)
- Appariement de ces points entre images différentes
- Estimation de la géométrie des caméras (positions, orientations, paramètres internes)
- Reconstruction d'un nuage de points clairsemé (quelques milliers à dizaines de milliers de points)

**Résultat :** Un modèle 3D clairsemé avec les positions des caméras, dans un repère arbitraire et à une échelle arbitraire.

### 2. Multi-View Stereo (MVS) et densification

La deuxième étape densifie le nuage de points en calculant la profondeur de chaque pixel en comparant les images (stéréovision multivue). 

**Processus :**
- Le logiciel identifie automatiquement des points homologues supplémentaires par corrélation d'intensité entre plusieurs photos d'une même zone
- On obtient ainsi un nuage de points dense beaucoup plus fourni couvrant toute la surface du toit et son environnement
- Typiquement des centaines de milliers à plusieurs millions de points

**Résultat :** Cette densification ajoute les petits détails et la géométrie fine du toit qui n'étaient pas présents dans le nuage clairsemé initial.

**Note :** Il est possible aussi de générer un maillage 3D à partir de ce nuage dense (par exemple via la triangulation Poisson ou Delaunay), puis de le texturer en projetant les images d'origine, mais dans notre cas l'étape de maillage n'est pas indispensable pour le métrage.

### 3. Alignement métrique et orientation du modèle

Par défaut, la reconstruction photogrammétrique est calculée dans une échelle arbitraire (et un repère arbitraire). En effet, sans information de dimension connue, le modèle 3D obtenu a la bonne forme générale mais n'est pas à l'échelle réelle : il possède les proportions relatives correctes, mais pas d'unité de mesure absolue.

**Pour obtenir un nuage de points métrique :**

- **Application d'un facteur d'échelle** : mesurer une distance connue dans la scène (par exemple la longueur d'un pan de toit mesurée manuellement, ou la portée d'un élément dont on connaît les dimensions) et ajuster le nuage en conséquence
- **Méthodes courantes :**
  - Placer une barre d'échelle ou une cible de dimension connue visible sur quelques photos
  - Utiliser des points de contrôle au sol (GCP) si l'on dispose de coordonnées mesurées
  - Exploiter les métadonnées GPS des images (dans le cas d'un drone), mais la précision dépend de la qualité du GPS

**Réorientation :** On profite également de cette étape pour éventuellement réorienter le modèle reconstruit (par exemple, pivoter le nuage pour que le plan du sol soit horizontal et les faîtages de toit alignés à l'horizontale), car l'orientation initiale issue de SfM est elle aussi arbitraire.

**Résultat :** Après ces réglages, on obtient un nuage de points scalé et correctement orienté, prêt pour l'extraction des mesures.

## Résultat final

À l'issue de ces étapes, on dispose donc d'un **nuage de points 3D métrique** représentant fidèlement la toiture.

## Suite du pipeline

Une fois le nuage de points obtenu, l'étape suivante consiste à extraire automatiquement les pans de toiture. Voir [07_extraction.md](07_extraction.md) pour les détails de cette extraction.

## Références

Pour plus de détails sur :
- Les outils utilisés : [04_outils.md](04_outils.md)
- Les données d'entrée requises : [05_acquisition.md](05_acquisition.md)
- La justification de cette méthode : [03_justification.md](03_justification.md)




