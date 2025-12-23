# Guide pratique d'acquisition d'images pour photogrammétrie

Ce guide fournit des procédures détaillées pour acquérir des images de qualité pour la reconstruction photogrammétrique de toitures.

## Table des matières

1. [Préparation avant l'acquisition](#préparation-avant-lacquisition)
2. [Spécifications techniques](#spécifications-techniques)
3. [Procédure d'acquisition](#procédure-dacquisition)
4. [Configuration avec drone](#configuration-avec-drone)
5. [Validation après acquisition](#validation-après-acquisition)
6. [Troubleshooting](#troubleshooting)

---

## Préparation avant l'acquisition

### Checklist de préparation

- [ ] **Appareil photo ou drone vérifié**
  - Batterie chargée
  - Carte mémoire avec espace suffisant
  - Paramètres de l'appareil configurés (voir section suivante)

- [ ] **Conditions météorologiques favorables**
  - Lumière homogène (éviter les heures de fort contraste)
  - Pas de vent fort (pour drone)
  - Pas de pluie ou neige

- [ ] **Référence métrique préparée** (recommandé)
  - Barre d'échelle ou règle graduée
  - Ou objet de dimension connue (ex: tuile standard)

- [ ] **Accès au site vérifié**
  - Autorisations nécessaires obtenues
  - Sécurité du site assurée

### Configuration de l'appareil photo

**Paramètres recommandés :**

- **Résolution** : Maximum disponible (minimum 12 MP recommandé)
- **Format** : JPEG haute qualité ou RAW+JPEG
- **Métadonnées EXIF** : Activées (focale, date, etc.)
- **Mode** : Priorité ouverture (A/Av) ou manuel
- **ISO** : Le plus bas possible (100-400 selon conditions)
- **Stabilisation** : Activée si disponible
- **Flash** : Désactivé (sauf conditions exceptionnelles)
- **HDR** : Désactivé (pour éviter les variations entre images)

**Important :** Ne pas modifier les paramètres entre les prises de vue d'un même ensemble.

---

## Spécifications techniques

### Résolution minimale

- **Minimum recommandé** : 12 mégapixels (MP)
- **Idéal** : 20+ MP pour capturer les détails fins (tuiles, arêtes)

### Recouvrement entre images

- **Recouvrement horizontal minimum** : 60%
- **Recouvrement vertical** : 30% (si plusieurs hauteurs)
- **Principe** : Mieux vaut trop d'images que pas assez

### Nombre d'images

| Type de toit | Nombre d'images recommandé |
|-------------|---------------------------|
| Petit toit simple (2 versants) | 20-30 images |
| Toit moyen (L, T) | 30-50 images |
| Toit complexe (multiples pans, lucarnes) | 40-60+ images |

### Qualité des images

Les images doivent être :

1. **Nettes** : Pas de flou de bougé
   - Utiliser un trépied si possible
   - Vitesse d'obturation ≥ 1/125s (ou plus rapide)

2. **Bien exposées** :
   - Pas de zones complètement blanches (surexposition)
   - Pas de zones complètement noires (sous-exposition)
   - Histogramme équilibré

3. **Lumière homogène** :
   - Éviter les ombres portées importantes
   - Éviter les contre-jours très contrastés

---

## Procédure d'acquisition

### Étape 1 : Planification du parcours

Avant de commencer, planifiez votre parcours autour du bâtiment :

1. **Identifier les zones critiques** :
   - Faîtages et arêtes
   - Chaque pan de toit
   - Lucarnes, cheminées, éléments saillants

2. **Définir les points de vue** :
   - Tour complet autour du bâtiment
   - Plusieurs hauteurs si possible (sol + élévation)
   - Angles variés pour chaque pan

### Étape 2 : Prise de vue depuis le sol

**Technique recommandée :**

1. **Position de départ** : Commencez par un coin du bâtiment

2. **Séquence de prise de vue** :
   - Prenez 3-5 photos en vous déplaçant progressivement
   - Assurez-vous que chaque photo chevauche la précédente d'au moins 60%
   - Variez légèrement l'angle (oblique, légèrement en hauteur)

3. **Pour chaque face du toit** :
   - Vue de face
   - Vue en biais (gauche et droite)
   - Vue légèrement en hauteur si possible

4. **Zones spéciales** :
   - Faîtages : photos depuis une position élevée ou en biais
   - Arêtes : plusieurs angles pour bien les capturer
   - Zones d'ombre : compléter avec des vues où elles sont éclairées

**Exemple pour une maison à 2 versants :**

```
Position 1: Face avant, vue oblique gauche
Position 2: Face avant, vue frontale
Position 3: Face avant, vue oblique droite
Position 4: Côté gauche, vue oblique
Position 5: Côté gauche, vue frontale
Position 6: Face arrière, vue oblique
Position 7: Face arrière, vue frontale
Position 8: Côté droit, vue oblique
Position 9: Côté droit, vue frontale
... (répéter avec variations d'angle)
```

### Étape 3 : Prise de vue aérienne (si drone)

**Configuration de vol recommandée :**

1. **Vol orbital (orbital flight)** :
   - Inclinaison de la caméra : 30-45° par rapport à l'horizontale
   - Hauteur : 10-20 mètres au-dessus du toit
   - Vitesse : Lente et régulière
   - Recouvrement : 70-80% (plus que le minimum)

2. **Vol zénithal** :
   - Caméra verticale (nadirale)
   - Hauteur : 15-25 mètres
   - Grille de vol pour couvrir toute la surface
   - Recouvrement : 60-70%

3. **Paramètres de vol** :
   - Mode automatique avec recouvrement programmé (si disponible)
   - Ou vol manuel avec attention au recouvrement

### Étape 4 : Référence métrique

**Méthode 1 : Barre d'échelle**

1. Placez une barre d'échelle ou règle graduée sur le toit (si accessible)
2. Ou à proximité du bâtiment, à une distance connue
3. Prenez plusieurs photos incluant cette référence
4. Notez la longueur exacte de la référence

**Méthode 2 : Objet de référence**

1. Utilisez un objet de dimension connue (ex: tuile standard = ~33 cm)
2. Placez-le visiblement dans plusieurs photos
3. Notez la dimension exacte

**Méthode 3 : Mesure a posteriori**

1. Mesurez une distance caractéristique du toit (longueur d'un pan)
2. Cette mesure sera utilisée lors de l'alignement métrique

---

## Configuration avec drone

### Plan de vol recommandé

**Pour un toit simple :**

1. **Phase 1 - Vol orbital** :
   - 1 cercle complet autour du bâtiment
   - Inclinaison caméra : 45°
   - 20-30 photos

2. **Phase 2 - Vol zénithal** :
   - Grille de vol au-dessus du toit
   - Caméra verticale
   - 10-15 photos

**Pour un toit complexe :**

1. **Phase 1 - Vol orbital bas** :
   - 2 cercles à différentes hauteurs
   - Inclinaison : 30° et 45°
   - 40-50 photos

2. **Phase 2 - Vol zénithal** :
   - Grille serrée
   - 20-30 photos

3. **Phase 3 - Vol ciblé** :
   - Photos supplémentaires des zones complexes (lucarnes, etc.)
   - 10-20 photos

### Paramètres de vol automatique

Si votre drone supporte les plans de vol automatiques :

- **Recouvrement avant/arrière** : 70%
- **Recouvrement gauche/droite** : 70%
- **Altitude** : 15-20 m au-dessus du toit
- **Vitesse** : 2-3 m/s (lente pour qualité)

---

## Validation après acquisition

### Étape 1 : Vérification immédiate

Sur le terrain, vérifiez rapidement :

- [ ] Toutes les zones du toit sont couvertes
- [ ] Aucune image clairement floue ou surexposée
- [ ] Le nombre d'images est suffisant

### Étape 2 : Validation avec les scripts

Utilisez les scripts fournis pour valider votre jeu de données :

#### 1. Validation de la qualité des images

```bash
python brique2/scripts/acquisition/validate_images.py <dossier_images> --output validation_qualite.json
```

**Vérifiez :**
- Toutes les images ont une résolution ≥ 12 MP
- Aucune image floue (netteté suffisante)
- Exposition correcte (pas de surexposition/sous-exposition)
- Contraste suffisant

#### 2. Extraction et vérification des métadonnées EXIF

```bash
python brique2/scripts/acquisition/extract_exif.py <dossier_images> --output exif_data.json
```

**Vérifiez :**
- Métadonnées EXIF présentes pour toutes les images
- Focale disponible
- Dimensions disponibles
- Date de prise de vue cohérente

#### 3. Vérification du recouvrement

```bash
python brique2/scripts/acquisition/check_overlap.py <dossier_images> --output recouvrement.json --min-overlap 0.60
```

**Vérifiez :**
- Recouvrement ≥ 60% entre images successives
- Pas de paires avec recouvrement insuffisant
- Estimations fiables (assez de correspondances)

### Étape 3 : Correction si nécessaire

Si des problèmes sont détectés :

- **Images de mauvaise qualité** : Supprimez-les et reprenez si possible
- **Recouvrement insuffisant** : Ajoutez des images intermédiaires
- **Métadonnées manquantes** : Vérifiez les paramètres de l'appareil

---

## Troubleshooting

### Problème : Images floues

**Causes possibles :**
- Vitesse d'obturation trop lente
- Mouvement de l'appareil
- Mise au point incorrecte

**Solutions :**
- Utiliser un trépied
- Augmenter la vitesse d'obturation (≥ 1/125s)
- Vérifier la mise au point avant chaque prise
- Utiliser le mode rafale pour sélectionner la meilleure image

### Problème : Surexposition ou sous-exposition

**Causes possibles :**
- Conditions de lumière difficiles
- Réglages automatiques inadaptés

**Solutions :**
- Photographier aux heures de lumière douce (matin/soir)
- Utiliser le mode manuel ou priorité ouverture
- Éviter les contre-jours très contrastés
- Utiliser un filtre polarisant si nécessaire

### Problème : Recouvrement insuffisant

**Causes possibles :**
- Déplacement trop rapide entre prises
- Angles de vue trop différents

**Solutions :**
- Prendre plus d'images avec déplacement progressif
- Assurer un chevauchement visuel d'au moins 60%
- Utiliser un plan de vol automatique (drone)
- Vérifier le recouvrement avec le script `check_overlap.py`

### Problème : Métadonnées EXIF manquantes

**Causes possibles :**
- Paramètres de l'appareil désactivés
- Traitement d'images ayant supprimé les EXIF

**Solutions :**
- Activer les métadonnées EXIF dans les paramètres
- Ne pas traiter les images avant la reconstruction
- Utiliser des images RAW ou JPEG non traitées

### Problème : Scène non figée

**Causes possibles :**
- Éléments mobiles (personnes, véhicules, végétation)

**Solutions :**
- Attendre que la scène soit calme
- Éviter les zones avec mouvement
- Prendre les photos rapidement pour minimiser les changements
- Si nécessaire, masquer les éléments mobiles en post-traitement

---

## Checklist finale avant reconstruction

Avant de passer à la reconstruction 3D, vérifiez :

- [ ] **Nombre d'images** : Au moins 20-30 images (plus pour toits complexes)
- [ ] **Qualité** : Toutes les images validées (netteté, exposition, résolution)
- [ ] **Recouvrement** : ≥ 60% entre images successives
- [ ] **Métadonnées** : EXIF complètes pour toutes les images
- [ ] **Couverture** : Tous les pans de toit visibles sous plusieurs angles
- [ ] **Référence métrique** : Préparée et documentée (si utilisée)
- [ ] **Organisation** : Images dans un dossier dédié, bien nommées

---

## Références

- [05_acquisition.md](05_acquisition.md) - Spécifications techniques détaillées
- [06_reconstruction.md](06_reconstruction.md) - Pipeline de reconstruction
- [04_outils.md](04_outils.md) - Outils utilisés pour la reconstruction

---

## Support

Pour toute question ou problème lors de l'acquisition, consultez :
- La documentation des scripts dans `brique2/scripts/acquisition/`
- Les spécifications dans [05_acquisition.md](05_acquisition.md)
- Les limitations documentées dans [08_avantages_limitations.md](08_avantages_limitations.md)




