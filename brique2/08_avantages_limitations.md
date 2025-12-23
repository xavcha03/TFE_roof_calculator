# Avantages et limitations

## Vue d'ensemble

Cette section présente une analyse critique de l'approche photogrammétrique pour le métrage de toiture, en détaillant ses avantages principaux ainsi que ses limitations et défis.

## Avantages principaux

### Haute précision et fidélité

La reconstruction photogrammétrique fournit un modèle 3D détaillé du toit, permettant des mesures très précises. On peut obtenir des superficies et distances avec une précision centimétrique, validée par de nombreuses études.

La densité du nuage (plusieurs millions de points possibles) capture finement la géométrie réelle, y compris des détails comme la planéité réelle des pans, les légères irrégularités, etc., ce qui dépasse largement la précision d'un relevé manuel classique.

### Sécurité et accessibilité

Aucune intervention physique sur le toit n'est nécessaire pour obtenir les dimensions : on travaille à distance via des photos. Cela évite d'avoir à monter sur le toit avec tous les risques que cela comporte.

Par drone, on peut aisément atteindre des toitures hautes ou difficiles d'accès sans nacelle ni échafaudage. C'est un avantage énorme en termes de sécurité du personnel et de coûts logistiques.

### Rapidité d'exécution (sur le terrain)

La prise de vue d'une série de photos ne prend que quelques minutes à quelques dizaines de minutes selon la taille du bâtiment. Un pilote de drone expérimenté, par exemple, peut en une seule mission capturer l'ensemble des vues nécessaires d'une toiture moyenne en ~15 minutes.

Même depuis le sol, un opérateur faisant le tour de la maison peut photographier toutes les faces en peu de temps. Cette rapidité de collecte est un atout par rapport au métrage traditionnel qui pourrait nécessiter plusieurs heures sur place.

### Coût réduit et matériel minimal

La méthode ne requiert qu'un appareil photo numérique standard (ou un drone équipé d'une caméra), sans équipement spécialisé onéreux. De plus, les logiciels employés sont open-source ou gratuits, évitant l'achat de licences.

En comparaison avec un relevé laser (LiDAR) par exemple, la photogrammétrie est beaucoup plus économique : un drone grand public suffit, là où un scanner laser terrestre coûte cher. Cela rend la solution attractive économiquement pour un usage dans un TFE et au-delà.

### Reproductibilité et traçabilité

Les résultats du métrage sont vérifiables a posteriori. Puisque l'on conserve le nuage de points 3D, il est toujours possible de revenir dessus pour contrôler une mesure ou en extraire une nouvelle.

Cela offre une traçabilité des données : dans le cadre d'un TFE, on peut montrer le modèle 3D comme preuve des mesures avancées. En outre, si le même bâtiment doit être mesuré de nouveau (par exemple après des travaux, ou pour comparer l'évolution), il suffit de reprendre des photos et de reprojeter le nuage ; on peut même rejouer le même plan de vol automatisé pour obtenir des données très similaires, garantissant une excellente comparaison dans le temps.

### Robustesse aux erreurs locales

Grâce à l'utilisation de nombreuses images et à l'intégration des redondances, la méthode tolère relativement bien certaines erreurs ou bruit. Par exemple :
- Quelques points de correspondance erronés seront éliminés par RANSAC lors de l'orientation
- Des zones moins texturées seront reconstituées via d'autres vues plus favorables

Le modèle final résulte d'un ajustement global minimisant l'erreur quadratique, ce qui tend à lisser les petites imprécisions. De plus, même en cas d'échec partiel (par ex. un petit détail non reconstruit), cela n'affecte pas le reste du modèle : les pans principaux restent exploitables.

Cette robustesse globale est un avantage important dans un contexte de métrage où l'on cherche à fiabiliser chaque mesure.

### Méthode polyvalente et extensible

Enfin, le choix de la photogrammétrie offre une grande flexibilité. Les mêmes données peuvent servir à d'autres fins :
- Visualisation 3D pour le client
- Inspection de pathologies du toit via le modèle
- Etc.

De plus, les outils open-source permettent d'ajuster ou d'améliorer le pipeline selon les besoins : on pourrait intégrer un traitement d'orthophoto, ou coupler le nuage avec d'autres données (par exemple, ajouter un scan laser si disponible, etc.). Cette adaptabilité est un avantage dans le cadre d'un TFE exploratoire, où l'on peut tester des variantes sans être enfermé dans une solution propriétaire figée.

## Limitations et défis

### Conditions de prise de vue contraignantes

La qualité du résultat dépend fortement de la qualité des images d'entrée. Il faut donc une acquisition rigoureuse (bonne luminosité, éviter la pluie ou le brouillard, pas de flou, etc.).

Dans certains cas, il peut être difficile d'obtenir tous les angles souhaités :
- En milieu urbain dense où l'accès autour du bâtiment est limité
- Si des obstacles empêchent de voir certaines portions du toit

Si des zones du toit ne peuvent être photographiées (par exemple un angle mort depuis le sol, ou une partie masquée par un arbre), le nuage de points sera incomplet à cet endroit. La méthode requiert donc parfois d'importants moyens de prise de vue (usage d'un drone, perche télescopique, montée à une fenêtre opposée, etc.) pour garantir la couverture de 100% du toit, ce qui n'est pas toujours trivial.

### Temps de calcul et ressources

La photogrammétrie est une méthode lourde en calcul. Le traitement SfM + MVS sur des dizaines de photos haute résolution peut prendre plusieurs heures de calcul, surtout sans GPU performant. Cela peut être un inconvénient dans un contexte de production rapide.

De plus, manipuler un nuage de millions de points demande de la mémoire et un processeur graphique pour visualiser confortablement. Dans le cadre du TFE, il faudra s'assurer de disposer de ressources de calcul suffisantes (par ex. utiliser un PC de bureau avec GPU, ou recourir à un service en ligne si nécessaire).

Ce temps de traitement fait que la méthode photogrammétrique n'est pas instantanée – contrairement à une mesure manuelle immédiate – et peut nécessiter une phase de post-traitement importante dans le workflow du projet.

### Dépendance à la texture

Les algorithmes de correspondance visuelle ont besoin de textures ou motifs sur les surfaces pour bien fonctionner. Or, certaines toitures peuvent présenter de grandes zones unies ou répétitives :
- Un toit en zinc neuf (surface unie et réfléchissante)
- Un toit recouvert de gravier uniforme
- Ces surfaces manquent de points caractéristiques pour la triangulation

De même, une surface très sombre et matte peut manquer de caractéristiques détectables. Dans ces cas, la densification risque de produire du bruit ou des trous sur les zones peu texturées.

C'est une limite inhérente à la photogrammétrie : pas de texture visuelle = difficulté à reconstruire. Des approches existent (projecteurs de motif, etc.), mais hors du cadre d'une solution simple.

**Exemples :**
- Un toit en tuiles offrira généralement suffisamment de texture (motif des tuiles, joints)
- Un toit en ardoise uniforme pourrait être plus problématique
- Un toit en verre réfléchissant quasiment impossible à reconstruire correctement par photogrammétrie (à cause des reflets)

### Absence d'échelle sans référence

Comme mentionné, si aucune référence métrique n'est fournie, le modèle photogrammétrique est à échelle arbitraire. Oublier d'inclure ou de mesurer une référence se traduirait par des métrés erronés (il faut alors estimer l'échelle a posteriori, ce qui introduit une incertitude).

Même en incluant une référence, il y a une propagation des erreurs : si l'on cale le modèle sur une seule distance connue, on suppose l'ensemble de la reconstruction sans distorsion, ce qui n'est jamais parfaitement vrai. Par exemple, sur un grand toit, une petite erreur angulaire de calibration pourrait faire que les mesures sur de longues distances aient un léger biais.

En photogrammétrie, l'échelle absolue est donc toujours un point faible par rapport à un relevé terrestre à l'aide d'un télémètre laser par exemple. Une façon de mitiger cela est d'utiliser plusieurs distances de référence (plusieurs GCP) et/ou de vérifier certaines mesures clés manuellement pour évaluer l'erreur résiduelle.

### Bruit et précision relative

Même si la photogrammétrie est précise en moyenne, le nuage de points final contient du bruit. Les points ne sont pas exactement sur les plans : il peut y avoir quelques centimètres d'écart ça et là à cause des imprécisions de correspondance ou de la résolution limitée des images.

Cela signifie que les plans extraits par RANSAC ne colleront pas parfaitement à chaque point : il y aura un écart type (par exemple ±2 cm). Pour un métrage de surface, ce niveau de bruit est généralement acceptable, mais il faut le garder à l'esprit lorsqu'on annonce les résultats.

Par exemple, l'aire d'un pan de toit calculée pourra fluctuer légèrement si on recompute avec un seuil différent ou après nettoyage du nuage. Cette incertitude est plus grande que celle d'une mesure directe (par ex. ruban) sur une seule dimension, mais reste dans des limites raisonnables pour de la prise de cotes globale (on parle de % d'erreur très faibles).

Par ailleurs, comparé à un nuage LiDAR, un nuage photogrammétrique peut être moins uniforme et moins précis sur les arêtes vives et les petites structures – les points ayant tendance à "baver" un peu autour des arêtes à cause de l'interpolation pixel, etc. Ainsi, la détection des lignes d'arête (faîtages) peut être un peu moins nette qu'avec un scanner laser. C'est une limitation à noter si l'on vise des plans d'exécution très détaillés : il peut être nécessaire de retoucher manuellement certains contours obtenus.

### Complexité des toitures réelles

Les toits présentent parfois des formes complexes (lucarnes, toitures à géométrie non plane, végétation…). Un toit n'est pas toujours une simple combinaison de grands plans propres.

**Exemples de complexité :**
- Des tuiles disjointes ou un toit végétalisé introduisent de la rugosité sur ce qui est supposé être un plan
- Le nuage de points va refléter cette rugosité (chaque tuile, chaque touffe d'herbe) ce qui complique la tâche de RANSAC – il peut détecter une multitude de micro-plans au lieu d'un grand plan unique

On doit alors lisser ou filtrer ces détails (par ex. en diminuant la résolution du nuage, ou en ignorant les petits segments).

De plus, si le toit comporte des éléments non plans (une coupole, un toit cintré), la méthode actuelle ne les reconstruira pas fidèlement car elle part de l'hypothèse de plans. Ce serait une limitation dans le cas (rare) de toitures courbes ou organiques : la photogrammétrie les reconstruira (puisqu'elle reconstruit tout), mais l'extraction par plans ratachera mal ces surfaces (elles apparaîtront comme plusieurs petits plans approximant la courbure).

### Intervention manuelle possible

Malgré l'automatisation poussée, il reste souvent nécessaire d'effectuer un contrôle humain en fin de processus. Par exemple, vérifier que les plans détectés correspondent bien aux pans de toit réels et pas à un autre élément.

Il peut arriver que l'algorithme identifie un plan sur un mur si le filtrage a mal isolé le toit, ou sur une clôture plane dans le jardin visible sur les photos. Une vérification et éventuellement une correction (supprimer un plan parasite, relancer RANSAC sur une zone localisée) font partie des limitations pratiques.

Cependant, cette intervention reste minime comparée à un relevé 100% manuel. On parle donc de semi-automatisation : l'ordinateur fait les étapes lourdes, l'opérateur n'a plus qu'à valider et peaufiner le résultat.

## Conclusion

La Brique 2 – Reconstruction simple par photogrammétrie multi-image apporte une solution précise, documentée et relativement robuste à la problématique du métrage de toiture. Elle s'appuie sur des outils et méthodes largement reconnus académiquement et techniquement, ce qui garantit la fiabilité des résultats pour un projet de TFE.

Néanmoins, comme toute méthode, elle comporte des conditions d'application et des limites (qualité des images, temps de calcul, cas complexes) qu'il convient de maîtriser. Les avantages en termes de sécurité, de coût et de précision en font un choix judicieux pour automatiser le métrage, tout en sachant gérer ses quelques contraintes pour en tirer le meilleur dans le contexte du projet.

## Références

- Pour la justification académique : [03_justification.md](03_justification.md)
- Pour les conditions d'acquisition : [05_acquisition.md](05_acquisition.md)
- Pour la méthodologie : [02_methodologie.md](02_methodologie.md)




