# Extraction automatique des pans de toiture

## Vue d'ensemble

Une fois le nuage de points 3D métrique obtenu pour la scène, l'objectif est d'en extraire les plans correspondant aux pans de la toiture. Cette extraction peut être automatisée ou semi-automatisée en utilisant des algorithmes de segmentation géométrique.

Notre approche utilise principalement la détection de plans par RANSAC (Random Sample Consensus), éventuellement couplée à un traitement complémentaire pour isoler spécifiquement les pans de toit.

## 1. Pré-traitement du nuage

Avant la détection de plans, on peut appliquer un filtrage du nuage de points. Si le nuage couvre l'ensemble du bâtiment et son environnement, il est utile de restreindre la zone d'analyse aux points correspondant au toit.

**Méthodes de filtrage :**
- **Filtrage par hauteur** : Éliminer les points du sol et des façades en coupant le nuage en hauteur (tout point en dessous du niveau du toit est ignoré)
- **Sélection de région d'intérêt** : Sélectionner grossièrement une région d'intérêt englobant le toit

**Objectif :** Ce pré-filtrage (qui peut être fait à la main ou via un critère de hauteur) évite que l'algorithme détecte d'autres plans non pertinents (tels que le sol horizontal ou les murs verticaux) à la place des pans de toiture.

## 2. Détection d'un premier plan (pan de toit)

On utilise la fonction de segmentation de plan fournie par Open3D (ou équivalent) sur le nuage filtré. Cet algorithme RANSAC va chercher le plan le plus étendu dans le nuage de points.

### Fonctionnement de RANSAC

L'algorithme fonctionne par essais aléatoires :
1. Il sélectionne aléatoirement 3 points du nuage
2. Il calcule le plan passant par ces 3 points
3. Il compte combien de points du nuage se trouvent à proximité de ce plan
4. En répétant un grand nombre d'itérations, il identifie le plan qui a le plus grand support (le plus de points coplanaires)

### Paramètres à régler

- **Seuil de distance** : Distance pour qu'un point soit considéré sur le plan (par exemple 0,01 m soit 1 cm, ou quelques centimètres selon la précision du nuage)
- **Nombre minimal de points** : Pour définir un plan (3 points pour un plan)
- **Nombre d'itérations RANSAC** : Souvent 1000+ pour avoir de bonnes chances de trouver le meilleur plan

### Résultat

L'algorithme renvoie :
- L'équation du plan trouvé (coefficients a, b, c, d du plan ax+by+cz+d=0)
- La liste des points inliers appartenant à ce plan

Ces points inliers forment un groupe que l'on peut colorer ou isoler pour visualiser le pan de toit détecté.

## 3. Extraction des autres pans (itération)

Une toiture comporte en général plusieurs versants plans. Pour détecter les plans suivants, on applique une approche itérative :

1. On retire du nuage les points appartenant au premier plan détecté (par exemple, on les marque comme "assignés" ou on les supprime du nuage de travail)
2. On relance l'algorithme de détection de plan le plus étendu sur le reste des points
3. Le deuxième plan ainsi trouvé correspondra normalement au pan de toit suivant le plus grand
4. On réitère le processus jusqu'à ce qu'aucun autre grand plan ne soit trouvé (selon un critère d'arrêt, par ex. si le nombre de points restants est trop faible pour former un pan significatif)

**Résultat :** Cette méthode gloutonne va extraire successivement les N plus grands plans du nuage :
- Dans le cas d'un toit simple à deux versants : on trouvera deux grands plans inclinés
- Pour un toit plus complexe (par ex. en L ou avec plusieurs annexes) : on pourra en trouver davantage

Chaque plan détecté est stocké (coefficients, points affiliés).

## 4. Critères de validation des plans

Tous les plans trouvés par RANSAC ne correspondent pas forcément à des pans de toiture utiles. Il convient d'appliquer des critères pour identifier ceux qui représentent la toiture.

### Orientation du plan

Les pans de toit ont généralement une inclinaison intermédiaire (ni parfaitement horizontaux, ni verticaux à 90°). 

**Méthode :** Calculer la normale de chaque plan détecté (le vecteur (a,b,c) normal au plan) et examiner son angle par rapport à la verticale :
- Un plan horizontal (sol) aurait une normale (0,0,1) verticale
- Un mur vertical aurait une normale horizontale (~90° d'inclinaison)
- Un pan de toiture incliné à 30–60° donnera une normale inclinée d'autant par rapport à l'axe vertical

**Filtrage :** Exclure tout plan dont la normale est :
- Trop proche de l'horizontale (<=~10°, possiblement le sol)
- Trop proche de la verticale (>=~80°, typiquement un mur)

### Hauteur moyenne du plan

Un pan de toit sera élevé (hauteur proche du faîtage), contrairement au sol (bas) ou à un étage inférieur. En combinant inclinaison et altitude, on identifie efficacement les plans candidats correspondant au toit.

### Taille (surface) du plan

Les pans principaux auront un grand nombre de points inliers, alors que des petits plans parasites (par ex. un plan détecté sur quelques tuiles ou sur un chien-assis) n'auront que peu d'inliers.

**Filtrage :** Ignorer les plans dont le nombre de points est en-dessous d'un certain seuil (pour éliminer les détections de plans trop petits ou non significatifs).

## 5. Extraction finale des mesures

Une fois les plans de toiture identifiés (et idéalement un plan par versant de toit), on peut en déduire les mesures souhaitées.

### Calcul de l'aire

Chaque groupe de points appartenant à un pan peut être projeté sur le plan pour calculer la forme 2D du pan (par exemple son polygon d'emprise). On peut ainsi calculer l'aire de chaque pan de toit (en m²) en faisant l'aire du convexe des points projetés ou via le maillage triangulaire de ces points.

### Calcul de la pente

On peut calculer la pente du toit en regardant l'inclinaison de la normale du plan par rapport à l'horizontale.

### Calcul des longueurs de faîtages et arêtes

Connaissant l'équation du plan et l'étendue des points, on peut trouver les lignes d'intersection entre plans (faîtages et arêtes) en calculant l'intersection de deux plans détectés adjacents, ce qui fournit les longueurs de faîtage ou d'arête si besoin.

**Note :** Ces opérations peuvent être automatisées ou nécessiter une petite intervention (par exemple, identifier manuellement quelles arêtes correspondent au pourtour du toit).

## Méthodes alternatives

L'approche décrite utilise RANSAC, qui est un bon compromis entre simplicité et efficacité. Il existe d'autres méthodes de segmentation planaires :

- **Transformée de Hough 3D**
- **Croissance régionale** : À partir des normales locales, consiste à choisir un point, à lui associer ses voisins dont la normale est similaire, et ainsi de suite pour étendre une région plane tant que la planéité locale reste dans un certain seuil

Cette approche peut parfois mieux segmenter des plans voisins que RANSAC (qui tend à trouver les plus grands plans globaux). Néanmoins, RANSAC a l'avantage de la robustesse aux outliers et au bruit, et il fonctionne bien même si le nuage comporte des imperfections.

## Réglages des seuils RANSAC

Les seuils RANSAC (distance d'inlier) devront possiblement être ajustés expérimentalement :
- **Trop faible** : On risque de ne pas inclure tous les points d'un pan (surtout si le nuage est un peu bruité)
- **Trop élevé** : On pourrait faire fusionner deux plans distincts ou inclure du bruit

**Valeur de départ :** Une valeur de l'ordre de quelques centimètres a priori est un bon départ pour un nuage de toiture (par ex. 0,05 m si la précision du nuage est ~1–2 cm).

**Affinage :** On pourra affiner ce seuil en observant les résultats : l'erreur de plan (distance moyenne des inliers au plan) doit rester faible sans exclure excessivement de points du pan.

## Intervention semi-automatique potentielle

Dans certains cas, l'extraction automatique pourra nécessiter une intervention manuelle (d'où le terme semi-automatique).

**Cas complexes :** Si le bâtiment comporte des éléments architecturaux complexes (lucarnes, toits courbes, etc.), l'algorithme pourrait détecter trop de plans ou confondre des surfaces.

**Solutions :**
- L'utilisateur peut sélectionner manuellement un ensemble de points correspondant à un pan particulier pour guider l'algorithme
- Valider/invalider certains plans proposés
- Approche semi-automatique : afficher le nuage et permettre à l'opérateur de cliquer trois points sur un pan de toit pour initier la détection d'un plan local via RANSAC contraint, garantissant ainsi de trouver le pan voulu

**Post-traitement manuel :** Peut être utile pour nettoyer les contours des pans détectés (par exemple, tracer proprement la bordure du toit si nécessaire pour la présentation des résultats, car un nuage de points peut donner des bords irréguliers).

## Résumé

L'extraction des pans de toiture s'effectue grâce à des techniques de segmentation plane du nuage de points. Ces techniques sont bien maîtrisées : par exemple Open3D intègre nativement une fonction de détection du plus grand plan via RANSAC. En combinant une itération de ce procédé et des critères géométriques, on parvient à isoler automatiquement les différentes surfaces planes constituant le toit, fournissant ainsi une base pour calculer les métrés (aires de pans, pentes, longueurs de faîtages, etc.).

## Références

- Pour les outils utilisés (Open3D) : [04_outils.md](04_outils.md)
- Pour le pipeline de reconstruction : [06_reconstruction.md](06_reconstruction.md)
- Pour les avantages et limitations : [08_avantages_limitations.md](08_avantages_limitations.md)




