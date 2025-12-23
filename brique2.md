la profondeur de chaque pixel en comparant les images (stéréovision multivue). Concrètement,
le logiciel identifie automatiquement des points homologues supplémentaires par corrélation
d’intensité entre plusieurs photos d’une même zone . On obtient ainsi un nuage de points
dense beaucoup plus fourni couvrant toute la surface du toit et son environnement
(typiquement des centaines de milliers à plusieurs millions de points) . Cette densification
ajoute les petits détails et la géométrie fine du toit qui n’étaient pas présents dans le nuage
clairsemé initial. Il est possible aussi de générer un maillage 3D à partir de ce nuage dense (par
exemple via la triangulation Poisson ou Delaunay), puis de le texturer en projetant les images
d’origine , mais dans notre cas l’étape de maillage n’est pas indispensable pour le métrage. Le
résultat principal attendu est un nuage de points dense et détaillé représentant la toiture.
Alignement métrique et orientation du modèle : Par défaut, la reconstruction
photogrammétrique est calculée dans une échelle arbitraire (et un repère arbitraire). En effet,
sans information de dimension connue, le modèle 3D obtenu a la bonne forme générale mais
n’est pas à l’échelle réelle : il possède les proportions relatives correctes, mais pas d’unité de
mesure absolue . Pour obtenir un nuage de points métrique, il faut appliquer un facteur
d’échelle. Cela peut se faire en mesurant une distance connue dans la scène (par exemple la
longueur d’un pan de toit mesurée manuellement, ou la portée d’un élément dont on connaît les
dimensions) et en ajustant le nuage en conséquence. Une méthode courante consiste à placer
une barre d’échelle ou une cible de dimension connue visible sur quelques photos , ou à
utiliser des points de contrôle au sol (GCP) si l’on dispose de coordonnées mesurées.
Alternativement, certains logiciels exploitent les métadonnées GPS des images (dans le cas d’un
drone) pour approximer l’échelle et l’orientation géoréférencée, mais la précision dépend de la
qualité du GPS. Dans notre pipeline, on veillera donc à introduire une référence de longueur
afin d’aligner le modèle dans une unité métrique fiable. On profite également de cette étape
pour éventuellement réorienter le modèle reconstruit (par exemple, pivoter le nuage pour que
le plan du sol soit horizontal et les faîtages de toit alignés à l’horizontale), car l’orientation initiale
issue de SfM est elle aussi arbitraire . Après ces réglages, on obtient un nuage de points
scaleé et correctement orienté, prêt pour l’extraction des mesures.
(À l’issue de ces étapes, on dispose donc d’un nuage de points 3D métrique représentant fidèlement la toiture.)
Justification académique et technique du choix
Plusieurs raisons motivent le choix de cette méthode photogrammétrique multi-images pour le
métrage de toitures :
Précision obtenue : La photogrammétrie permet d’atteindre une grande précision dans les
mesures 3D. Utilisée correctement (bon recouvrement, calibration optimisée), elle fournit des
résultats avec une précision de l’ordre du centimètre, y compris pour des objets de la taille
d’une maison . Certaines applications de photogrammétrie par drone annoncent même des
précisions de ±1 mm par pixel dans les meilleures conditions . Cette exactitude est suffisante
(et souvent bien supérieure) pour le métrage de toiture, où l’on mesure généralement des
longueurs et des surfaces avec une tolérance de quelques centimètres.
Reproductibilité et rigueur scientifiques : Les algorithmes utilisés (SfM, MVS, etc.) sont issus
de la recherche en vision par ordinateur et photogrammétrie, et sont standardisés. En utilisant
des outils open-source reconnus, on s’appuie sur des méthodes éprouvées, publiées et
vérifiables par la communauté. Les résultats sont donc reproductibles : en reprenant les mêmes
images en entrée et les mêmes paramètres, on obtiendra le même nuage de points. De plus, il
8
9 10
11
4.
12
13
14
•
15
16
•
2
est possible de répéter les acquisitions (par exemple effectuer un même plan de vol drone à
intervalles réguliers) afin de comparer l’évolution d’une structure dans le temps, avec une grande
cohérence des données . Cette reproductibilité garantit la fiabilité des métrés obtenus et
permet de valider la méthode de manière académique.
Robustesse de la méthode : La combinaison de multiples images apporte une certaine
robustesse aux imprécisions individuelles. Le pipeline SfM intègre des procédures de filtrage
d’erreurs (par ex. le recours à RANSAC pour éliminer les appariements aberrants lors de la mise
en correspondance des points ). L’ajustement de faisceaux minimise l’erreur globalement sur
toutes les observations, ce qui confère une bonne robustesse aux défauts de mesure ou à un
léger bruit dans les données. En outre, si une image est floue ou peu contrastée dans une zone,
une autre image recouvrant la même zone pourra compenser – la redondance des vues renforce
donc la résilience aux données défaillantes. Globalement, la photogrammétrie est considérée
comme fiable tant que les conditions de prise de vue respectent les bonnes pratiques (sujets
fixes, bonne texture, etc.).
Solutions open-source reconnues : Un atout majeur est le recours à des bibliothèques open-
source de référence (telles que COLMAP, AliceVision/Meshroom, Open3D…). Ces projets sont le
fruit de nombreuses contributions académiques et bénéficient d’une validation par la
communauté scientifique. Par exemple, COLMAP est un logiciel de photogrammétrie de pointe,
largement utilisé dans l’industrie et la recherche pour reconstruire des nuages de points
denses à partir d’images . L’utiliser assure de s’aligner sur l’état de l’art du domaine, sans
avoir à réinventer manuellement des algorithmes complexes. De même, Meshroom (basé sur
AliceVision) est développé par des institutions reconnues et a été adopté pour des applications
exigeantes (patrimoine, VFX, etc.), garantissant un certain niveau de qualité et de
reproductibilité des résultats. Le fait que ces outils soient open-source offre transparence (on
peut connaître les algorithmes en détail), réutilisabilité et possibilité d’adaptation aux besoins
spécifiques du projet. Techniquement, cela signifie aussi l’absence de coût de licence, et la
possibilité d’intégrer ces bibliothèques dans nos propres scripts, ce qui est un avantage pour un
projet TFE.
Richesse des données produites : Contrairement à une mesure manuelle ou à une méthode
plus simpliste, la photogrammétrie fournit un jeu de données 3D complet (nuage de points/
maillage) du toit et de son environnement proche. Ceci permet non seulement d’extraire les
mesures demandées (pentes, surfaces, longueurs) avec précision, mais aussi d’effectuer d’autres
analyses si nécessaire (visualisation 3D, détection d’anomalies, etc.), le tout à partir du même
jeu de données. Cette polyvalence confère une valeur ajoutée académique (multiplicité des
exploitations possibles) et technique (on peut revenir dans le nuage de points pour mesurer un
détail supplémentaire sans retourner sur site).
En somme, cette méthode photogrammétrique offre un compromis optimal entre précision,
robustesse et coût pour le métrage automatisé des toitures, en s’appuyant sur des approches
scientifiquement validées et des logiciels de référence.
Outils logiciels et bibliothèques utilisés
Pour implémenter cette solution, on s’appuie sur plusieurs outils open-source éprouvés :
COLMAP – Outil de photogrammétrie SfM/MVS en C++ développé à l’origine à l’ETH Zurich.
COLMAP offre toute la chaîne de reconstruction 3D automatique : détection de features,
17
•
18
•
19
•
•
3
appariement, reconstruction sparse, densification, etc. Il est considéré comme une référence
académique et intègre des algorithmes de pointe (SIFT, bundle adjustment, etc.). Son code
source ouvert a permis à la communauté de le tester sur de nombreux jeux de données ; c’est
aujourd’hui un standard de facto pour la reconstruction par images multiples . On peut
l’utiliser via une interface graphique ou en ligne de commande, ce qui est pratique pour
automatiser certaines étapes. Dans notre projet, COLMAP peut être mobilisé pour effectuer
l’orientation des photos et la génération du nuage de points dense de la toiture de façon
reproductible.
Meshroom (AliceVision) – Il s’agit d’une application avec interface graphique qui repose sur la
bibliothèque photogrammétrique AliceVision. Meshroom propose un pipeline nodal prêt à
l’emploi pour la reconstruction 3D à partir d’images, très similaire à COLMAP dans les principes
(calibration, match, SfM, MVS…). L’avantage de Meshroom est sa convivialité : il permet de
visualiser et d’ajuster le flux de traitement via des nodes. Il utilise des algorithmes open-source
reconnus (AKAZE, etc.) et a fait ses preuves dans des domaines comme l’archéologie ou les effets
spéciaux. Par exemple, des chercheurs ont suivi de près son évolution et l’ont adopté dès qu’il a
supporté des fonctionnalités avancées comme la mise à l’échelle via des cibles codées . Pour
notre usage, Meshroom offre une alternative tout-en-un pour obtenir le nuage de points si l’on
privilégie une interface user-friendly, tout en restant dans l’open-source.
Open3D – Bibliothèque open-source en Python/C++ dédiée au traitement de données 3D
(nuages de points, maillages, etc.). Open3D fournit des outils efficaces pour visualiser, filtrer et
segmenter les nuages de points. En particulier, elle implémente des algorithmes de détection
de primitives géométriques comme les plans via RANSAC . Dans ce projet, Open3D sera
utilisée en phase de post-traitement du nuage de points dense : pour charger le nuage,
éventuellement le nettoyer (éliminer les points aberrants ou le sol si nécessaire), et surtout pour
extraire automatiquement les plans de toiture (grâce à sa fonction de segmentation de plan).
C’est une librairie réputée pour sa performance et sa facilité d’utilisation en Python, ce qui
facilitera l’intégration de la détection des pans de toit dans notre pipeline automatisé.
(En résumé, COLMAP/Meshroom serviront à produire le nuage de points métrique à partir des photos, et
Open3D servira à exploiter ce nuage pour en extraire les mesures de toiture.)
Données d’entrée attendues
Type de données : L’entrée de cette brique est un jeu de photographies numériques du bâtiment
ciblé (principalement son toit). Les images doivent être au format standard (.jpg, .png…), en haute
résolution (plusieurs mégapixels, typiquement ~12 MP ou plus par photo pour capter les détails des
tuiles par exemple). On privilégiera des images en couleur avec métadonnées EXIF (notamment focale,
dimensions du capteur) afin d’aider à la calibration interne si possible.
Conditions de prise de vue : Les photos doivent être prises sous différents angles autour de la
maison. Il est recommandé d’effectuer un tour complet du bâtiment en photographiant chaque face
du toit selon plusieurs points de vue. Par exemple, pour une maison à deux versants, on prendra des
vues de face et de chaque côté, en biais, de manière à voir chaque versant sous au moins 2-3 angles.
Idéalement, on combinera des vues obliques (prises à hauteur du toit ou en plongée légère) et, si
accessible, quelques vues nadirales (verticales) pour capturer le faîtage et les arêtes supérieures. Si un
drone est disponible, on peut effectuer un vol circulaire autour du toit (orbital flight) à une inclinaison de
30–45° par rapport à l’horizontale, puis éventuellement un vol au-dessus (prises zénithales) pour les
zones centrales du toit.
19
•
20
•
21
4
Recouvrement et nombre d’images : Un recouvrement important des images est crucial. On vise au
moins ~60% de recouvrement entre deux photos successives (c’est-à-dire que la majorité de chaque
photo couvre une partie déjà visible sur la précédente) afin de garantir assez de points communs. Plus
les images se chevauchent, plus l’alignement sera fiable. De même, il faut un recouvrement vertical si
l’on a plusieurs « cercles » de prise de vue à différentes hauteurs (par exemple, un recouvrement de
~30% entre une bande de photos prises au sol et une bande de photos prises en élévation). En pratique,
pour une maison individuelle, quelques douzaines de photos peuvent être nécessaires pour bien tout
couvrir. Par exemple, une séquence de 20–30 images pourrait convenir pour un petit toit simple, tandis
qu’un toit complexe (à multiples pans, lucarnes) pourrait nécessiter 40–60 images ou plus pour ne rien
oublier. Il vaut mieux multiplier les prises (quitte à éliminer ensuite les redondantes) que manquer une
zone critique.
Exigences de qualité : Les images doivent être nettes (pas de flou de bougé), bien exposées (pas de
zones complètement blanches ou noires qui feraient perdre des détails) et si possible prises dans des
conditions de lumière homogène. On évitera par exemple les prises de vue en plein contre-jour très
contrasté, ou un toit mi-ombragé mi-ensoleillé, car cela pourrait compliquer la correspondance de
points. Il est recommandé de désactiver les réglages automatiques extrêmes (comme le flash, ou les
HDR exagérés) qui pourraient altérer l’apparence des photos entre elles. Toutes les images d’un même
ensemble doivent montrer une scène figée (pas de mouvement important entre deux clichés). En
particulier, on fera attention aux éléments mobiles : par exemple, éviter qu’une personne ou une voiture
apparaisse à un endroit différent sur deux photos se chevauchant, ou qu’un arbre en mouvement
occulte le toit sur l’une des vues. Pour la toiture, on s’assurera qu’aucun grand objet (échafaudage, grue)
ne change de place entre les prises.
Angles particuliers : Pour garantir la complétude de la reconstruction, chaque pan de toit doit être vu
sous différents angles. Les zones critiques sont notamment les arêtes et faîtages – il faut des photos où
ces lignes de crête se détachent bien (par ex., en se plaçant un peu en hauteur, ou en utilisant un drone,
plutôt qu’uniquement depuis le sol). De même, les zones à l’ombre doivent finir par être vues sur
d’autres images où elles sont éclairées, si possible. En bref, couvrir toutes les faces visibles du toit, de
près comme de loin, assurera un nuage de points final complet.
Enfin, pour l’échelle métrique, il peut être judicieux d’inclure dans une des photos une mesure étalon
(par exemple, placer une règle ou un objet de longueur connue sur le toit ou dans la scène au moment
de la capture). Ce n’est pas strictement obligatoire (on peut aussi mesurer a posteriori une distance
caractéristique dans le nuage et l’utiliser pour l’échelle), mais cela facilite l’alignement métrique évoqué
plus haut. Par exemple, on pourrait poser une bande de papier graduée le long d’un pan de toit
accessible avant de le photographier, ou utiliser la largeur connue d’une tuile standard si le toit en est
couvert, comme référence.
Extraction automatique des pans de toiture à partir du nuage de
points
Une fois le nuage de points 3D métrique obtenu pour la scène, l’objectif est d’en extraire les plans
correspondant aux pans de la toiture. Cette extraction peut être automatisée ou semi-automatisée en
utilisant des algorithmes de segmentation géométrique. Notre approche utilise principalement la
détection de plans par RANSAC (Random Sample Consensus), éventuellement couplée à un traitement
complémentaire pour isoler spécifiquement les pans de toit.
1. Pré-traitement du nuage : Avant la détection de plans, on peut appliquer un filtrage du nuage de
points. Si le nuage couvre l’ensemble du bâtiment et son environnement, il est utile de restreindre la
4
5
zone d’analyse aux points correspondant au toit. Par exemple, on peut éliminer les points du sol et des
façades en coupant le nuage en hauteur (tout point en dessous du niveau du toit est ignoré), ou en
sélectionnant grossièrement une région d’intérêt englobant le toit. Ce pré-filtrage (qui peut être fait à la
main ou via un critère de hauteur) évite que l’algorithme détecte d’autres plans non pertinents (tels que
le sol horizontal ou les murs verticaux) à la place des pans de toiture.
2. Détection d’un premier plan (pan de toit) : On utilise la fonction de segmentation de plan fournie
par Open3D (ou équivalent) sur le nuage filtré. Cet algorithme RANSAC va chercher le plan le plus
étendu dans le nuage de points. Concrètement, il fonctionne par essais aléatoires : il sélectionne
aléatoirement 3 points du nuage et calcule le plan passant par ces 3 points, puis il compte combien de
points du nuage se trouvent à proximité de ce plan. En répétant un grand nombre d’itérations, il
identifie le plan qui a le plus grand support (le plus de points coplanaires) . Les paramètres à
régler sont notamment : le seuil de distance pour qu’un point soit considéré sur le plan (par exemple
on peut fixer 0,01 m soit 1 cm, ou quelques centimètres selon la précision du nuage), le nombre
minimal de points pour définir un plan (3 points pour un plan), et le nombre d’itérations RANSAC à
effectuer (souvent 1000+ pour avoir de bonnes chances de trouver le meilleur plan) . L’algorithme
renvoie l’équation du plan trouvé (coefficients a, b, c, d du plan ax+by+cz+d=0) ainsi que la liste des
points inliers appartenant à ce plan . Ces points inliers forment un groupe que l’on peut colorer
ou isoler pour visualiser le pan de toit détecté.
3. Extraction des autres pans (itération) : Une toiture comporte en général plusieurs versants plans.
Pour détecter les plans suivants, on applique une approche itérative : on retire du nuage les points
appartenant au premier plan détecté (par exemple, on les marque comme “assignés” ou on les
supprime du nuage de travail), puis on relance l’algorithme de détection de plan le plus étendu sur le
reste des points. Le deuxième plan ainsi trouvé correspondra normalement au pan de toit suivant le
plus grand. On réitère le processus jusqu’à ce qu’aucun autre grand plan ne soit trouvé (selon un critère
d’arrêt, par ex. si le nombre de points restants est trop faible pour former un pan significatif). Cette
méthode gloutonne va extraire successivement les N plus grands plans du nuage – dans le cas d’un toit
simple à deux versants, on trouvera deux grands plans inclinés ; pour un toit plus complexe (par ex. en
L ou avec plusieurs annexes), on pourra en trouver davantage. Chaque plan détecté est stocké
(coefficients, points affiliés).
4. Critères de validation des plans : Tous les plans trouvés par RANSAC ne correspondent pas
forcément à des pans de toiture utiles. Il convient d’appliquer des critères pour identifier ceux qui
représentent la toiture. Un critère important est l’orientation du plan : les pans de toit ont
généralement une inclinaison intermédiaire (ni parfaitement horizontaux, ni verticaux à 90°). On peut
calculer la normale de chaque plan détecté (le vecteur (a,b,c) normal au plan) et examiner son angle
par rapport à la verticale. Par exemple, un plan horizontal (sol) aurait une normale (0,0,1) verticale ; un
mur vertical aurait une normale horizontale (~90° d’inclinaison). Un pan de toiture incliné à 30–60°
donnera une normale inclinée d’autant par rapport à l’axe vertical. On pourra donc filtrer : exclure tout
plan dont la normale est trop proche de l’horizontale (<=~10°, possiblement le sol) ou trop proche de la
verticale (>=~80°, typiquement un mur). De plus, on peut utiliser la hauteur moyenne du plan : un pan
de toit sera élevé (hauteur proche du faîtage), contrairement au sol (bas) ou à un étage inférieur. En
combinant inclinaison et altitude, on identifie efficacement les plans candidats correspondant au toit.
Enfin, un autre critère est la taille (surface) du plan en nombre de points : les pans principaux auront
un grand nombre de points inliers, alors que des petits plans parasites (par ex. un plan détecté sur
quelques tuiles ou sur un chien-assis) n’auront que peu d’inliers. On peut donc ignorer les plans dont le
nombre de points est en-dessous d’un certain seuil (pour éliminer les détections de plans trop petits ou
non significatifs).
22 23
24
25 26
6
5. Extraction finale des mesures : Une fois les plans de toiture identifiés (et idéalement un plan par
versant de toit), on peut en déduire les mesures souhaitées. Chaque groupe de points appartenant à
un pan peut être projeté sur le plan pour calculer la forme 2D du pan (par exemple son polygon
d’emprise). On peut ainsi calculer l’aire de chaque pan de toit (en m²) en faisant l’aire du convexe des
points projetés ou via le maillage triangulaire de ces points. On peut aussi calculer la pente du toit en
regardant l’inclinaison de la normale du plan par rapport à l’horizontale. De plus, connaissant l’équation
du plan et l’étendue des points, on peut trouver les lignes d’intersection entre plans (faîtages et arêtes)
en calculant l’intersection de deux plans détectés adjacents, ce qui fournit les longueurs de faîtage ou
de arête si besoin. Ces opérations peuvent être automatisées ou nécessiter une petite intervention (par
exemple, identifier manuellement quelles arêtes correspondent au pourtour du toit).
Méthodes et réglages : L’approche décrite utilise RANSAC, qui est un bon compromis entre simplicité et
efficacité. Il existe d’autres méthodes de segmentation planaires : la transformée de Hough 3D, ou la
croissance régionale à partir des normales locales, sont également documentées pour extraire des
plans dans un nuage . La croissance régionale, par exemple, consiste à choisir un point, à lui
associer ses voisins dont la normale est similaire, et ainsi de suite pour étendre une région plane tant
que la planéité locale reste dans un certain seuil. Cette approche peut parfois mieux segmenter des
plans voisins que RANSAC (qui tend à trouver les plus grands plans globaux). Néanmoins, RANSAC a
l’avantage de la robustesse aux outliers et au bruit, et il fonctionne bien même si le nuage comporte
des imperfections. Les seuils RANSAC (distance d’inlier) devront possiblement être ajustés
expérimentalement : trop faible, on risque de ne pas inclure tous les points d’un pan (surtout si le nuage
est un peu bruité) ; trop élevé, on pourrait faire fusionner deux plans distincts ou inclure du bruit. Une
valeur de l’ordre de quelques centimètres a priori est un bon départ pour un nuage de toiture (par ex.
0,05 m si la précision du nuage est ~1–2 cm). On pourra affiner ce seuil en observant les résultats :
l’erreur de plan (distance moyenne des inliers au plan) doit rester faible sans exclure excessivement de
points du pan.
6. Intervention semi-automatique potentielle : Dans certains cas, l’extraction automatique pourra
nécessiter une intervention manuelle (d’où le terme semi-automatique). Par exemple, si le bâtiment
comporte des éléments architecturaux complexes (lucarnes, toits courbes, etc.), l’algorithme pourrait
détecter trop de plans ou confondre des surfaces. L’utilisateur peut alors avoir à sélectionner
manuellement un ensemble de points correspondant à un pan particulier pour guider l’algorithme, ou
à valider/invalider certains plans proposés. Une approche semi-automatique pourrait consister à
afficher le nuage et permettre à l’opérateur de cliquer trois points sur un pan de toit pour initier la
détection d’un plan local via RANSAC contraint, garantissant ainsi de trouver le pan voulu. De même, un
post-traitement manuel peut être utile pour nettoyer les contours des pans détectés (par exemple,
tracer proprement la bordure du toit si nécessaire pour la présentation des résultats, car un nuage de
points peut donner des bords irréguliers).
En résumé, l’extraction des pans de toiture s’effectue grâce à des techniques de segmentation plane du
nuage de points. Ces techniques sont bien maîtrisées : par exemple Open3D intègre nativement une
fonction de détection du plus grand plan via RANSAC . En combinant une itération de ce procédé et
des critères géométriques, on parvient à isoler automatiquement les différentes surfaces planes
constituant le toit, fournissant ainsi une base pour calculer les métrés (aires de pans, pentes, longueurs
de faîtages, etc.).
27
21
7
Avantages et limitations de cette approche pour le métrage de
toiture
Avantages principaux :
Haute précision et fidélité – La reconstruction photogrammétrique fournit un modèle 3D détaillé
du toit, permettant des mesures très précises. On peut obtenir des superficies et distances avec
une précision centimétrique, validée par de nombreuses études . La densité du nuage
(plusieurs millions de points possibles) capture finement la géométrie réelle, y compris des
détails comme la planéité réelle des pans, les légères irrégularités, etc., ce qui dépasse
largement la précision d’un relevé manuel classique.
Sécurité et accessibilité – Aucune intervention physique sur le toit n’est nécessaire pour obtenir les
dimensions : on travaille à distance via des photos. Cela évite d’avoir à monter sur le toit avec
tous les risques que cela comporte. Par drone, on peut aisément atteindre des toitures hautes
ou difficiles d’accès sans nacelle ni échafaudage . C’est un avantage énorme en termes de
sécurité du personnel et de coûts logistiques.
Rapidité d’exécution (sur le terrain) – La prise de vue d’une série de photos ne prend que quelques
minutes à quelques dizaines de minutes selon la taille du bâtiment. Un pilote de drone
expérimenté, par exemple, peut en une seule mission capturer l’ensemble des vues nécessaires
d’une toiture moyenne en ~15 minutes. Même depuis le sol, un opérateur faisant le tour de la
maison peut photographier toutes les faces en peu de temps. Cette rapidité de collecte est un
atout par rapport au métrage traditionnel qui pourrait nécessiter plusieurs heures sur place.
Coût réduit et matériel minimal – La méthode ne requiert qu’un appareil photo numérique
standard (ou un drone équipé d’une caméra), sans équipement spécialisé onéreux. De plus, les
logiciels employés sont open-source ou gratuits, évitant l’achat de licences. En comparaison avec
un relevé laser (LiDAR) par exemple, la photogrammétrie est beaucoup plus économique : un
drone grand public suffit, là où un scanner laser terrestre coûte cher. Cela rend la solution
attractive économiquement pour un usage dans un TFE et au-delà.
Reproductibilité et traçabilité – Les résultats du métrage sont vérifiables a posteriori. Puisque l’on
conserve le nuage de points 3D, il est toujours possible de revenir dessus pour contrôler une
mesure ou en extraire une nouvelle. Cela offre une traçabilité des données : dans le cadre d’un
TFE, on peut montrer le modèle 3D comme preuve des mesures avancées. En outre, si le même
bâtiment doit être mesuré de nouveau (par exemple après des travaux, ou pour comparer
l’évolution), il suffit de reprendre des photos et de reprojeter le nuage ; on peut même rejouer le
même plan de vol automatisé pour obtenir des données très similaires , garantissant une
excellente comparaison dans le temps.
Robustesse aux erreurs locales – Grâce à l’utilisation de nombreuses images et à l’intégration des
redondances, la méthode tolère relativement bien certaines erreurs ou bruit. Par exemple,
quelques points de correspondance erronés seront éliminés par RANSAC lors de l’orientation,
des zones moins texturées seront reconstituées via d’autres vues plus favorables, etc. Le modèle
final résulte d’un ajustement global minimisant l’erreur quadratique, ce qui tend à lisser les
petites imprécisions. De plus, même en cas d’échec partiel (par ex. un petit détail non
reconstruit), cela n’affecte pas le reste du modèle : les pans principaux restent exploitables.
Cette robustesse globale est un avantage important dans un contexte de métrage où l’on
cherche à fiabiliser chaque mesure.
•
15
•
28
•
•
•
17
•
8
Méthode polyvalente et extensible – Enfin, le choix de la photogrammétrie offre une grande
flexibilité. Les mêmes données peuvent servir à d’autres fins (visualisation 3D pour le client,
inspection de pathologies du toit via le modèle, etc.). De plus, les outils open-source permettent
d’ajuster ou d’améliorer le pipeline selon les besoins : on pourrait intégrer un traitement
d’orthophoto, ou coupler le nuage avec d’autres données (par exemple, ajouter un scan laser si
disponible, etc.). Cette adaptabilité est un avantage dans le cadre d’un TFE exploratoire, où l’on
peut tester des variantes sans être enfermé dans une solution propriétaire figée.
Limitations et défis :
Conditions de prise de vue contraignantes – La qualité du résultat dépend fortement de la qualité
des images d’entrée. Il faut donc une acquisition rigoureuse (bonne luminosité, éviter la pluie
ou le brouillard, pas de flou, etc.). Dans certains cas, il peut être difficile d’obtenir tous les angles
souhaités (par exemple en milieu urbain dense où l’accès autour du bâtiment est limité, ou si des
obstacles empêchent de voir certaines portions du toit). Si des zones du toit ne peuvent être
photographiées (par exemple un angle mort depuis le sol, ou une partie masquée par un arbre),
le nuage de points sera incomplet à cet endroit. La méthode requiert donc parfois d’importants
moyens de prise de vue (usage d’un drone, perche télescopique, montée à une fenêtre
opposée, etc.) pour garantir la couverture de 100% du toit, ce qui n’est pas toujours trivial.
Temps de calcul et ressources – La photogrammétrie est une méthode lourde en calcul. Le
traitement SfM + MVS sur des dizaines de photos haute résolution peut prendre plusieurs
heures de calcul, surtout sans GPU performant. Cela peut être un inconvénient dans un contexte
de production rapide. De plus, manipuler un nuage de millions de points demande de la
mémoire et un processeur graphique pour visualiser confortablement. Dans le cadre du TFE, il
faudra s’assurer de disposer de ressources de calcul suffisantes (par ex. utiliser un PC de bureau
avec GPU, ou recourir à un service en ligne si nécessaire). Ce temps de traitement fait que la
méthode photogrammétrique n’est pas instantanée – contrairement à une mesure manuelle
immédiate – et peut nécessiter une phase de post-traitement importante dans le workflow du
projet.
Dépendance à la texture – Les algorithmes de correspondance visuelle ont besoin de textures ou
motifs sur les surfaces pour bien fonctionner. Or, certaines toitures peuvent présenter de
grandes zones unies ou répétitives : par exemple, un toit en zinc neuf (surface unie et
réfléchissante) ou un toit recouvert de gravier uniforme manquent de points caractéristiques
pour la triangulation. De même, une surface très sombre et matte peut manquer de
caractéristiques détectables. Dans ces cas, la densification risque de produire du bruit ou des
trous sur les zones peu texturées . C’est une limite inhérente à la photogrammétrie : pas de
texture visuelle = difficulté à reconstruire. Des approches existent (projecteurs de motif, etc.),
mais hors du cadre d’une solution simple. Il faut en être conscient : par exemple, un toit en tuiles
offrira généralement suffisamment de texture (motif des tuiles, joints), tandis qu’un toit en
ardoise uniforme pourrait être plus problématique, et un toit en verre réfléchissant quasiment
impossible à reconstruire correctement par photogrammétrie (à cause des reflets).
Absence d’échelle sans référence – Comme mentionné, si aucune référence métrique n’est fournie,
le modèle photogrammétrique est à échelle arbitraire. Oublier d’inclure ou de mesurer une
référence se traduirait par des métrés erronés (il faut alors estimer l’échelle a posteriori, ce qui
introduit une incertitude). Même en incluant une référence, il y a une propagation des erreurs :
si l’on cale le modèle sur une seule distance connue, on suppose l’ensemble de la reconstructijon
sans distorsion, ce qui n’est jamais parfaitement vrai. Par exemple, sur un grand toit, une petite
erreur angulaire de calibration pourrait faire que les mesures sur de longues distances aient un
•
•
•
•
29
•
9
léger biais. En photogrammétrie, l’échelle absolue est donc toujours un point faible par rapport à
un relevé terrestre à l’aide d’un télémètre laser par exemple. Une façon de mitiger cela est
d’utiliser plusieurs distances de référence (plusieurs GCP) et/ou de vérifier certaines mesures
clés manuellement pour évaluer l’erreur résiduelle.
Bruit et précision relative – Même si la photogrammétrie est précise en moyenne, le nuage de
points final contient du bruit. Les points ne sont pas exactement sur les plans : il peut y avoir
quelques centimètres d’écart ça et là à cause des imprécisions de correspondance ou de la
résolution limitée des images. Cela signifie que les plans extraits par RANSAC ne colleront pas
parfaitement à chaque point : il y aura un écart type (par exemple ±2 cm). Pour un métrage de
surface, ce niveau de bruit est généralement acceptable, mais il faut le garder à l’esprit lorsqu’on
annonce les résultats. Par exemple, l’aire d’un pan de toit calculée pourra fluctuer légèrement si
on recompute avec un seuil différent ou après nettoyage du nuage. Cette incertitude est plus
grande que celle d’une mesure directe (par ex. ruban) sur une seule dimension, mais reste dans
des limites raisonnables pour de la prise de cotes globale (on parle de % d’erreur très faibles).
Par ailleurs, comparé à un nuage LiDAR, un nuage photogrammétrique peut être moins
uniforme et moins précis sur les arêtes vives et les petites structures – les points ayant
tendance à “baver” un peu autour des arêtes à cause de l’interpolation pixel, etc. Ainsi, la
détection des lignes d’arête (faîtages) peut être un peu moins nette qu’avec un scanner laser.
C’est une limitation à noter si l’on vise des plans d’exécution très détaillés : il peut être
nécessaire de retoucher manuellement certains contours obtenus.
Complexité des toitures réelles – Les toits présentent parfois des formes complexes (lucarnes,
toitures à géométrie non plane, végétation…). Un toit n’est pas toujours une simple combinaison
de grands plans propres. Par exemple, des tuiles disjointes ou un toit végétalisé introduisent de
la rugosité sur ce qui est supposé être un plan. Le nuage de points va refléter cette rugosité
(chaque tuile, chaque touffe d’herbe) ce qui complique la tâche de RANSAC – il peut détecter une
multitude de micro-plans au lieu d’un grand plan unique. On doit alors lisser ou filtrer ces détails
(par ex. en diminuant la résolution du nuage, ou en ignorant les petits segments). De plus, si le
toit comporte des éléments non plans (une coupole, un toit cintré), la méthode actuelle ne les
reconstruira pas fidèlement car elle part de l’hypothèse de plans. Ce serait une limitation dans le
cas (rare) de toitures courbes ou organiques : la photogrammétrie les reconstruira (puisqu’elle
reconstruit tout), mais l’extraction par plans ratachera mal ces surfaces (elles apparaîtront
comme plusieurs petits plans approximant la courbure).
Intervention manuelle possible – Malgré l’automatisation poussée, il reste souvent nécessaire
d’effectuer un contrôle humain en fin de processus. Par exemple, vérifier que les plans détectés
correspondent bien aux pans de toit réels et pas à un autre élément. Il peut arriver que
l’algorithme identifie un plan sur un mur si le filtrage a mal isolé le toit, ou sur une clôture plane
dans le jardin visible sur les photos. Une vérification et éventuellement une correction
(supprimer un plan parasite, relancer RANSAC sur une zone localisée) font partie des limitations
pratiques. Cependant, cette intervention reste minime comparée à un relevé 100% manuel. On
parle donc de semi-automatisation : l’ordinateur fait les étapes lourdes, l’opérateur n’a plus qu’à
valider et peaufiner le résultat.
En conclusion, la Brique 2 – Reconstruction simple par photogrammétrie multi-image apporte une
solution précise, documentée et relativement robuste à la problématique du métrage de toiture. Elle
s’appuie sur des outils et méthodes largement reconnus académiquement et techniquement, ce qui
garantit la fiabilité des résultats pour un projet de TFE. Néanmoins, comme toute méthode, elle
comporte des conditions d’application et des limites (qualité des images, temps de calcul, cas
complexes) qu’il convient de maîtriser. Les avantages en termes de sécurité, de coût et de précision en
•
30
•
•
10
font un choix judicieux pour automatiser le métrage, tout en sachant gérer ses quelques contraintes
pour en tirer le meilleur dans le contexte du projet.
Qu’est-ce que la photogrammétrie ? | Solutions de scan profes