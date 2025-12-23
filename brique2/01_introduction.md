# Introduction à la photogrammétrie multi-image

## Qu'est-ce que la photogrammétrie ?

La photogrammétrie est une technique de mesure et de reconstruction 3D à partir de photographies. Elle permet de déterminer les dimensions et la forme d'objets en analysant les images prises sous différents angles.

## Photogrammétrie multi-image pour le métrage de toiture

Pour le métrage de toitures, on utilise une approche de **photogrammétrie multi-image** (ou photogrammétrie par corrélation d'images). Cette méthode consiste à :

1. **Acquérir** plusieurs photographies du toit sous différents angles
2. **Reconstruire** automatiquement un modèle 3D dense à partir de ces images
3. **Extraire** les mesures géométriques (surfaces, pentes, longueurs) depuis ce modèle 3D

## Principe général

Le principe fondamental est la **triangulation** : en identifiant les mêmes points caractéristiques sur plusieurs images prises depuis des positions différentes, on peut calculer la position 3D de ces points par géométrie projective.

Le pipeline complet comprend :
- **Structure-from-Motion (SfM)** : estimation des positions des caméras et reconstruction sparse
- **Multi-View Stereo (MVS)** : densification du nuage de points
- **Alignement métrique** : mise à l'échelle du modèle
- **Extraction géométrique** : segmentation des plans de toiture et calcul des mesures

## Avantages de cette approche

- **Précision** : précision centimétrique, voire millimétrique dans les meilleures conditions
- **Sécurité** : aucune intervention physique sur le toit nécessaire
- **Rapidité** : acquisition rapide sur le terrain (quelques minutes à quelques dizaines de minutes)
- **Coût réduit** : matériel standard (appareil photo ou drone) et logiciels open-source
- **Reproductibilité** : résultats vérifiables et reproductibles

Pour une analyse détaillée des avantages et limitations, voir [08_avantages_limitations.md](08_avantages_limitations.md).

## Suite de la documentation

- **[02_methodologie.md](02_methodologie.md)** : Description détaillée du pipeline photogrammétrique
- **[03_justification.md](03_justification.md)** : Justification académique et technique
- **[04_outils.md](04_outils.md)** : Outils logiciels utilisés




