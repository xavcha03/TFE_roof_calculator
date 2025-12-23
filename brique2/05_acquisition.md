# Données d'entrée et acquisition

## Vue d'ensemble

Cette section décrit les spécifications des données d'entrée nécessaires pour la reconstruction photogrammétrique, ainsi que les conditions optimales d'acquisition.

## Type de données

**Format :** L'entrée de cette brique est un jeu de photographies numériques du bâtiment ciblé (principalement son toit).

**Caractéristiques techniques :**
- Format standard (.jpg, .png…)
- Haute résolution : plusieurs mégapixels, typiquement ~12 MP ou plus par photo pour capter les détails des tuiles par exemple
- Images en couleur avec métadonnées EXIF (notamment focale, dimensions du capteur) afin d'aider à la calibration interne si possible

## Conditions de prise de vue

Les photos doivent être prises sous différents angles autour de la maison. Il est recommandé d'effectuer un tour complet du bâtiment en photographiant chaque face du toit selon plusieurs points de vue.

**Exemple pour une maison à deux versants :**
- Vues de face et de chaque côté
- Vues en biais
- Voir chaque versant sous au moins 2-3 angles

**Types de vues recommandées :**
- **Vues obliques** : prises à hauteur du toit ou en plongée légère
- **Vues nadirales** : verticales pour capturer le faîtage et les arêtes supérieures (si accessible)

**Avec drone :**
- Vol circulaire autour du toit (orbital flight) à une inclinaison de 30–45° par rapport à l'horizontale
- Vol au-dessus (prises zénithales) pour les zones centrales du toit

## Recouvrement et nombre d'images

### Recouvrement horizontal

Un recouvrement important des images est crucial. On vise **au moins ~60% de recouvrement** entre deux photos successives (c'est-à-dire que la majorité de chaque photo couvre une partie déjà visible sur la précédente) afin de garantir assez de points communs.

Plus les images se chevauchent, plus l'alignement sera fiable.

### Recouvrement vertical

Il faut un recouvrement vertical si l'on a plusieurs « cercles » de prise de vue à différentes hauteurs. Par exemple, un recouvrement de ~30% entre une bande de photos prises au sol et une bande de photos prises en élévation.

### Nombre d'images

En pratique, pour une maison individuelle :
- **Petit toit simple** : quelques douzaines de photos peuvent être nécessaires (par exemple, une séquence de 20–30 images)
- **Toit complexe** (à multiples pans, lucarnes) : pourrait nécessiter 40–60 images ou plus pour ne rien oublier

**Principe :** Il vaut mieux multiplier les prises (quitte à éliminer ensuite les redondantes) que manquer une zone critique.

## Exigences de qualité

### Netteté et exposition

Les images doivent être :
- **Nettes** : pas de flou de bougé
- **Bien exposées** : pas de zones complètement blanches ou noires qui feraient perdre des détails
- **Lumière homogène** : si possible prises dans des conditions de lumière homogène

### Conditions à éviter

- Prises de vue en plein contre-jour très contrasté
- Toit mi-ombragé mi-ensoleillé (cela pourrait compliquer la correspondance de points)
- Réglages automatiques extrêmes (flash, HDR exagérés) qui pourraient altérer l'apparence des photos entre elles

### Scène figée

Toutes les images d'un même ensemble doivent montrer une scène figée (pas de mouvement important entre deux clichés). 

**Attention aux éléments mobiles :**
- Éviter qu'une personne ou une voiture apparaisse à un endroit différent sur deux photos se chevauchant
- Éviter qu'un arbre en mouvement occulte le toit sur l'une des vues
- Pour la toiture, s'assurer qu'aucun grand objet (échafaudage, grue) ne change de place entre les prises

## Angles particuliers

Pour garantir la complétude de la reconstruction, chaque pan de toit doit être vu sous différents angles.

**Zones critiques :**
- **Arêtes et faîtages** : il faut des photos où ces lignes de crête se détachent bien (par ex., en se plaçant un peu en hauteur, ou en utilisant un drone, plutôt qu'uniquement depuis le sol)
- **Zones à l'ombre** : doivent finir par être vues sur d'autres images où elles sont éclairées, si possible

**Principe :** Couvrir toutes les faces visibles du toit, de près comme de loin, assurera un nuage de points final complet.

## Références métriques

Pour l'échelle métrique, il peut être judicieux d'inclure dans une des photos une **mesure étalon** (par exemple, placer une règle ou un objet de longueur connue sur le toit ou dans la scène au moment de la capture).

**Note :** Ce n'est pas strictement obligatoire (on peut aussi mesurer a posteriori une distance caractéristique dans le nuage et l'utiliser pour l'échelle), mais cela facilite l'alignement métrique.

**Exemples de références :**
- Poser une bande de papier graduée le long d'un pan de toit accessible avant de le photographier
- Utiliser la largeur connue d'une tuile standard si le toit en est couvert, comme référence

Pour plus de détails sur l'alignement métrique, voir [06_reconstruction.md](06_reconstruction.md).

## Références

- Pour le pipeline de reconstruction : [06_reconstruction.md](06_reconstruction.md)
- Pour les avantages et limitations liés à l'acquisition : [08_avantages_limitations.md](08_avantages_limitations.md)
