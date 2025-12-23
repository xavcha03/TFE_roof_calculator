# Planification de projet - Brique 2

## Vue d'ensemble du projet

**Objectif global :** Développer un pipeline automatisé de reconstruction 3D par photogrammétrie multi-image pour le métrage automatisé de toitures.

**Livrable final :** Un système capable de transformer un ensemble de photographies en mesures précises de toiture (aires de pans, pentes, longueurs de faîtages).

**Durée estimée totale :** 8-10 sprints (16-20 semaines)

## Architecture du pipeline

Le projet suit le pipeline suivant :

1. **Acquisition** → 2. **Reconstruction 3D** → 3. **Alignement métrique** → 4. **Extraction des pans** → 5. **Calcul des mesures**

## Sprints

### Sprint 0 : Préparation et environnement (2 semaines)

**Objectif :** Mettre en place l'environnement de développement, installer les outils nécessaires et valider la faisabilité technique.

**Livrables :**
- Environnement de développement configuré
- Outils installés et testés (COLMAP/Meshroom, Open3D)
- Documentation des outils consultée
- Jeu de données de test identifié ou créé

**Tâches principales :**
- Installation et configuration de COLMAP ou Meshroom
- Installation de Open3D et dépendances Python
- Création d'un environnement virtuel Python
- Recherche et sélection d'un jeu de données de test (ou préparation d'une acquisition)
- Tests basiques des outils sur un exemple simple
- Documentation de l'environnement de travail

**Critères de validation :**
- Tous les outils s'exécutent correctement
- Un exemple minimal de reconstruction fonctionne
- L'environnement est documenté et reproductible

**Risques :**
- Problèmes d'installation des outils
- Incompatibilités système
- Absence de données de test

---

### Sprint 1 : Acquisition et préparation des données (2 semaines)

**Objectif :** Acquérir ou préparer un jeu de données conforme aux spécifications et mettre en place un workflow d'acquisition reproductible.

**Livrables :**
- Jeu de données d'images conforme aux spécifications
- Guide d'acquisition documenté
- Scripts de validation de qualité des images
- Métadonnées EXIF préservées

**Tâches principales :**
- Acquisition d'images selon les spécifications (recouvrement ≥60%, angles multiples)
- Vérification de la qualité des images (netteté, exposition, lumière)
- Extraction et vérification des métadonnées EXIF
- Création d'un script de validation automatique des images
- Documentation du processus d'acquisition
- Préparation d'une référence métrique (barre d'échelle ou mesure connue)

**Critères de validation :**
- Jeu de données avec au moins 20-30 images de qualité
- Recouvrement vérifié et conforme
- Métadonnées EXIF complètes
- Guide d'acquisition rédigé

**Dépendances :** Sprint 0

**Risques :**
- Conditions météorologiques défavorables
- Accès limité au site
- Images de qualité insuffisante

---

### Sprint 2 : Structure-from-Motion (SfM) - Partie 1 (2 semaines)

**Objectif :** Implémenter et valider l'étape de Structure-from-Motion pour obtenir un nuage de points clairsemé et les positions des caméras.

**Livrables :**
- Script d'automatisation de la reconstruction SfM
- Nuage de points clairsemé fonctionnel
- Visualisation des positions des caméras
- Documentation des paramètres utilisés

**Tâches principales :**
- Configuration de COLMAP/Meshroom pour la détection de features
- Paramétrage de l'appariement des points caractéristiques
- Exécution de la reconstruction sparse
- Analyse et validation de la qualité du nuage clairsemé
- Visualisation des résultats (positions caméras, nuage de points)
- Documentation des paramètres optimaux
- Gestion des erreurs et cas d'échec

**Critères de validation :**
- Nuage de points clairsemé généré avec succès
- Positions des caméras cohérentes
- Taux de correspondance entre images acceptable (>60%)
- Documentation complète des paramètres

**Dépendances :** Sprint 1

**Risques :**
- Échec de l'appariement (images insuffisantes ou qualité médiocre)
- Temps de calcul trop long
- Paramètres non optimaux

---

### Sprint 3 : Multi-View Stereo (MVS) et densification (2 semaines)

**Objectif :** Densifier le nuage de points pour obtenir un modèle 3D dense et détaillé de la toiture.

**Livrables :**
- Nuage de points dense (centaines de milliers à millions de points)
- Script d'automatisation de la densification
- Analyse de la qualité du nuage dense
- Optimisation des paramètres de densification

**Tâches principales :**
- Configuration de l'étape MVS dans COLMAP/Meshroom
- Paramétrage de la densification (qualité vs temps de calcul)
- Exécution de la densification
- Validation de la densité et de la qualité du nuage
- Visualisation du nuage dense
- Optimisation des paramètres selon les résultats
- Gestion de la mémoire et des ressources

**Critères de validation :**
- Nuage dense généré avec succès
- Densité suffisante pour capturer les détails de la toiture
- Qualité visuelle acceptable
- Temps de calcul raisonnable

**Dépendances :** Sprint 2

**Risques :**
- Temps de calcul très long (plusieurs heures)
- Consommation mémoire excessive
- Zones peu texturées mal reconstruites

---

### Sprint 4 : Alignement métrique et orientation (2 semaines)

**Objectif :** Mettre à l'échelle le nuage de points et l'orienter correctement pour obtenir un modèle métrique utilisable.

**Livrables :**
- Nuage de points métrique (échelle réelle)
- Script d'alignement métrique automatisé
- Nuage orienté correctement (sol horizontal, faîtages alignés)
- Validation de la précision métrique

**Tâches principales :**
- Identification et mesure d'une référence métrique dans les images
- Implémentation de l'alignement d'échelle (facteur de conversion)
- Calcul et application de la transformation d'échelle
- Réorientation du nuage (alignement avec axes principaux)
- Validation de la précision métrique (comparaison avec mesures réelles)
- Script d'automatisation de l'alignement
- Gestion de plusieurs références métriques (GCP si disponibles)

**Critères de validation :**
- Nuage à l'échelle réelle (vérifié par mesures connues)
- Précision métrique acceptable (<2 cm d'erreur)
- Orientation cohérente
- Script automatisé fonctionnel

**Dépendances :** Sprint 3

**Risques :**
- Référence métrique imprécise ou absente
- Erreur de propagation sur l'échelle
- Orientation difficile à déterminer automatiquement

---

### Sprint 5 : Pré-traitement et filtrage du nuage (2 semaines)

**Objectif :** Développer les outils de pré-traitement pour isoler la zone de toiture dans le nuage de points.

**Livrables :**
- Scripts de filtrage du nuage (par hauteur, région d'intérêt)
- Nuage filtré contenant principalement la toiture
- Outils de visualisation pour validation
- Documentation des méthodes de filtrage

**Tâches principales :**
- Implémentation du filtrage par hauteur (élimination sol/façades)
- Implémentation de la sélection de région d'intérêt
- Développement d'outils de visualisation interactive
- Validation manuelle et automatique du filtrage
- Optimisation des seuils de filtrage
- Gestion des cas limites (toits complexes, végétation)

**Critères de validation :**
- Nuage filtré contient principalement la toiture
- Points du sol et des façades éliminés
- Outils de visualisation fonctionnels
- Documentation complète

**Dépendances :** Sprint 4

**Risques :**
- Filtrage trop agressif (perte de zones de toiture)
- Filtrage insuffisant (points parasites restants)
- Cas complexes non gérés

---

### Sprint 6 : Détection de plans par RANSAC (2 semaines)

**Objectif :** Implémenter la détection automatique des plans de toiture en utilisant RANSAC via Open3D.

**Livrables :**
- Module de détection de plans par RANSAC
- Extraction du premier plan (pan de toit principal)
- Paramétrage optimal des seuils RANSAC
- Visualisation des plans détectés

**Tâches principales :**
- Intégration d'Open3D pour la segmentation de plans
- Implémentation de la détection du plan le plus étendu
- Paramétrage des seuils (distance, nombre d'itérations)
- Validation de la détection sur différents types de toits
- Visualisation colorée des plans détectés
- Documentation des paramètres optimaux
- Gestion des cas d'échec

**Critères de validation :**
- Premier plan de toiture détecté avec succès
- Paramètres RANSAC optimisés
- Visualisation claire des résultats
- Documentation complète

**Dépendances :** Sprint 5

**Risques :**
- Seuils RANSAC difficiles à calibrer
- Détection de plans parasites (sol, murs)
- Toits complexes mal gérés

---

### Sprint 7 : Extraction itérative des pans multiples (2 semaines)

**Objectif :** Étendre la détection pour extraire tous les pans de toiture de manière itérative.

**Livrables :**
- Module d'extraction itérative des plans
- Tous les pans de toiture détectés et isolés
- Validation des plans détectés (critères d'orientation, taille, hauteur)
- Script automatisé complet

**Tâches principales :**
- Implémentation de l'extraction itérative (retirer les points du premier plan, détecter le suivant)
- Implémentation des critères de validation :
  - Orientation (inclinaison 10-80°)
  - Hauteur moyenne (proche du faîtage)
  - Taille minimale (nombre de points)
- Filtrage des plans non pertinents
- Validation sur différents types de toits (2 versants, L, complexe)
- Visualisation de tous les pans détectés
- Documentation des critères de validation

**Critères de validation :**
- Tous les pans principaux détectés
- Plans parasites éliminés (sol, murs)
- Critères de validation fonctionnels
- Script automatisé complet

**Dépendances :** Sprint 6

**Risques :**
- Plans manqués (pans petits ou complexes)
- Plans parasites non éliminés
- Critères de validation trop stricts ou trop permissifs

---

### Sprint 8 : Calcul des mesures (aires, pentes, faîtages) (2 semaines)

**Objectif :** Calculer automatiquement les mesures de toiture à partir des plans détectés.

**Livrables :**
- Module de calcul des aires de pans (en m²)
- Module de calcul des pentes
- Module de calcul des longueurs de faîtages et arêtes
- Rapport de mesures complet
- Validation de la précision des mesures

**Tâches principales :**
- Calcul de l'aire de chaque pan (projection 2D, maillage triangulaire)
- Calcul de la pente à partir de la normale du plan
- Calcul des intersections entre plans (faîtages, arêtes)
- Calcul des longueurs de faîtages et arêtes
- Génération d'un rapport de mesures structuré
- Validation des mesures (comparaison avec mesures manuelles si disponibles)
- Visualisation des mesures sur le modèle 3D
- Export des résultats (JSON, CSV, rapport PDF)

**Critères de validation :**
- Toutes les mesures calculées correctement
- Précision acceptable (<5% d'erreur sur les aires)
- Rapport de mesures complet et lisible
- Export fonctionnel

**Dépendances :** Sprint 7

**Risques :**
- Erreurs de calcul géométrique
- Identification incorrecte des arêtes
- Précision insuffisante

---

### Sprint 9 : Interface semi-automatique et post-traitement (2 semaines)

**Objectif :** Développer une interface permettant l'intervention manuelle et le post-traitement des résultats.

**Livrables :**
- Interface de visualisation interactive
- Outils de correction manuelle (sélection de points, validation de plans)
- Outils de post-traitement (nettoyage des contours)
- Documentation utilisateur

**Tâches principales :**
- Développement d'une interface de visualisation 3D interactive
- Implémentation de la sélection manuelle de points/plans
- Outils de validation/invalidation de plans détectés
- Outils de correction des contours (post-traitement manuel)
- Interface pour l'ajustement des paramètres RANSAC
- Documentation utilisateur complète
- Tests utilisateur et amélioration de l'ergonomie

**Critères de validation :**
- Interface fonctionnelle et intuitive
- Correction manuelle possible
- Documentation utilisateur complète
- Tests utilisateur positifs

**Dépendances :** Sprint 8

**Risques :**
- Interface complexe à développer
- Temps de développement sous-estimé
- Ergonomie insuffisante

---

### Sprint 10 : Tests finaux, optimisation et documentation (2 semaines)

**Objectif :** Finaliser le projet avec des tests complets, optimisations et documentation finale.

**Livrables :**
- Pipeline complet automatisé
- Tests sur plusieurs jeux de données
- Documentation technique complète
- Guide d'utilisation
- Rapport de validation et limites

**Tâches principales :**
- Tests end-to-end sur plusieurs jeux de données variés
- Optimisation des performances (temps de calcul, mémoire)
- Gestion des erreurs et cas limites
- Documentation technique complète du code
- Guide d'utilisation pour les utilisateurs finaux
- Rapport de validation avec analyse des résultats
- Identification et documentation des limitations
- Préparation de la démonstration finale

**Critères de validation :**
- Pipeline fonctionne sur différents types de toits
- Documentation complète et à jour
- Performances acceptables
- Limitations documentées

**Dépendances :** Sprint 9

**Risques :**
- Découverte de bugs critiques en fin de projet
- Performances insuffisantes
- Documentation incomplète

---

## Gestion des risques globaux

### Risques techniques majeurs

1. **Temps de calcul excessif**
   - Mitigation : Optimisation des paramètres, utilisation de GPU, tests sur sous-échantillons

2. **Qualité des images insuffisante**
   - Mitigation : Guide d'acquisition strict, validation automatique, reprise si nécessaire

3. **Toits complexes non gérés**
   - Mitigation : Tests sur cas variés, intervention manuelle possible, documentation des limitations

4. **Précision métrique insuffisante**
   - Mitigation : Plusieurs références métriques, validation croisée, documentation de l'incertitude

### Risques de planning

1. **Sprints dépassant la durée prévue**
   - Mitigation : Buffers intégrés, priorisation des fonctionnalités, itérations courtes

2. **Dépendances bloquantes**
   - Mitigation : Tests parallèles, alternatives identifiées, communication régulière

## Métriques de succès

- **Précision des mesures :** <5% d'erreur sur les aires, <2 cm sur les longueurs
- **Taux de succès :** >80% des toits simples traités automatiquement
- **Temps de traitement :** <4 heures pour un toit moyen (SfM+MVS)
- **Couverture fonctionnelle :** Tous les types de toits simples (2 versants, L) gérés

## Points de validation

À la fin de chaque sprint :
- Revue de code
- Tests unitaires et d'intégration
- Validation des livrables
- Documentation à jour
- Rétrospective et ajustements

## Communication et reporting

- **Daily standup :** Quotidien (si équipe) ou auto-évaluation
- **Sprint review :** Fin de chaque sprint
- **Sprint planning :** Début de chaque sprint
- **Rétrospective :** Fin de chaque sprint

## Références

- [README.md](README.md) - Vue d'ensemble du projet
- [02_methodologie.md](02_methodologie.md) - Méthodologie détaillée
- [04_outils.md](04_outils.md) - Outils utilisés
- [05_acquisition.md](05_acquisition.md) - Spécifications d'acquisition
- [06_reconstruction.md](06_reconstruction.md) - Pipeline de reconstruction
- [07_extraction.md](07_extraction.md) - Extraction des pans
- [08_avantages_limitations.md](08_avantages_limitations.md) - Analyse critique
