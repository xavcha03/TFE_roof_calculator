# Justification académique et technique

## Introduction

Plusieurs raisons motivent le choix de cette méthode photogrammétrique multi-images pour le métrage de toitures. Cette section détaille les justifications académiques et techniques de ce choix.

## Précision obtenue

La photogrammétrie permet d'atteindre une grande précision dans les mesures 3D. Utilisée correctement (bon recouvrement, calibration optimisée), elle fournit des résultats avec une précision de l'ordre du centimètre, y compris pour des objets de la taille d'une maison. 

Certaines applications de photogrammétrie par drone annoncent même des précisions de ±1 mm par pixel dans les meilleures conditions. Cette exactitude est suffisante (et souvent bien supérieure) pour le métrage de toiture, où l'on mesure généralement des longueurs et des surfaces avec une tolérance de quelques centimètres.

## Reproductibilité et rigueur scientifiques

Les algorithmes utilisés (SfM, MVS, etc.) sont issus de la recherche en vision par ordinateur et photogrammétrie, et sont standardisés. En utilisant des outils open-source reconnus, on s'appuie sur des méthodes éprouvées, publiées et vérifiables par la communauté.

**Reproductibilité :** En reprenant les mêmes images en entrée et les mêmes paramètres, on obtiendra le même nuage de points. De plus, il est possible de répéter les acquisitions (par exemple effectuer un même plan de vol drone à intervalles réguliers) afin de comparer l'évolution d'une structure dans le temps, avec une grande cohérence des données.

Cette reproductibilité garantit la fiabilité des métrés obtenus et permet de valider la méthode de manière académique.

## Robustesse de la méthode

La combinaison de multiples images apporte une certaine robustesse aux imprécisions individuelles :

- **Filtrage d'erreurs** : Le pipeline SfM intègre des procédures de filtrage d'erreurs (par ex. le recours à RANSAC pour éliminer les appariements aberrants lors de la mise en correspondance des points)
- **Ajustement global** : L'ajustement de faisceaux minimise l'erreur globalement sur toutes les observations, ce qui confère une bonne robustesse aux défauts de mesure ou à un léger bruit dans les données
- **Redondance** : Si une image est floue ou peu contrastée dans une zone, une autre image recouvrant la même zone pourra compenser – la redondance des vues renforce donc la résilience aux données défaillantes

Globalement, la photogrammétrie est considérée comme fiable tant que les conditions de prise de vue respectent les bonnes pratiques (sujets fixes, bonne texture, etc.).

## Solutions open-source reconnues

Un atout majeur est le recours à des bibliothèques open-source de référence (telles que COLMAP, AliceVision/Meshroom, Open3D…). Ces projets sont le fruit de nombreuses contributions académiques et bénéficient d'une validation par la communauté scientifique.

**Exemples :**
- **COLMAP** : Logiciel de photogrammétrie de pointe, largement utilisé dans l'industrie et la recherche pour reconstruire des nuages de points denses à partir d'images. L'utiliser assure de s'aligner sur l'état de l'art du domaine, sans avoir à réinventer manuellement des algorithmes complexes.
- **Meshroom (basé sur AliceVision)** : Développé par des institutions reconnues et adopté pour des applications exigeantes (patrimoine, VFX, etc.), garantissant un certain niveau de qualité et de reproductibilité des résultats.

**Avantages de l'open-source :**
- Transparence : on peut connaître les algorithmes en détail
- Réutilisabilité et possibilité d'adaptation aux besoins spécifiques du projet
- Absence de coût de licence
- Possibilité d'intégrer ces bibliothèques dans nos propres scripts

Pour plus de détails sur les outils, voir [04_outils.md](04_outils.md).

## Richesse des données produites

Contrairement à une mesure manuelle ou à une méthode plus simpliste, la photogrammétrie fournit un jeu de données 3D complet (nuage de points/maillage) du toit et de son environnement proche. 

Ceci permet non seulement d'extraire les mesures demandées (pentes, surfaces, longueurs) avec précision, mais aussi d'effectuer d'autres analyses si nécessaire :
- Visualisation 3D
- Détection d'anomalies
- Analyses complémentaires

Le tout à partir du même jeu de données. Cette polyvalence confère une valeur ajoutée académique (multiplicité des exploitations possibles) et technique (on peut revenir dans le nuage de points pour mesurer un détail supplémentaire sans retourner sur site).

## Conclusion

En somme, cette méthode photogrammétrique offre un compromis optimal entre précision, robustesse et coût pour le métrage automatisé des toitures, en s'appuyant sur des approches scientifiquement validées et des logiciels de référence.

## Références

- Pour les limitations et défis : [08_avantages_limitations.md](08_avantages_limitations.md)
- Pour la méthodologie détaillée : [02_methodologie.md](02_methodologie.md)




