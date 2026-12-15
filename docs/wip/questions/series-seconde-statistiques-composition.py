# Découpage et composition des séries de « Comparer deux séries : moyenne, médiane, dispersion » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2 = 'Indicateurs de position et de dispersion', 'Séries regroupées en classes'
S = [
 # ── Partie 1 : indicateurs de position et de dispersion ─────────────────────────────────
 dict(p=P1, g='Moyenne', r='moyenne', t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Moyenne : linéarité, ajout d'une valeur » : moyenne = somme des valeurs / effectif total, donc somme = effectif × moyenne ; si on ajoute b à chaque valeur, la moyenne augmente de b ; si on multiplie chaque valeur par a, la moyenne est multipliée par a (ax + b → am + b) ; ajouter une valeur plus grande que la moyenne la fait monter, plus petite la fait baisser, égale la laisse — 2-369"),
  ('C2', 2, "Vrai ou faux : « si on ajoute 2 points à chaque note, la moyenne augmente de 2 » (vrai) ; « si on double chaque valeur, la moyenne augmente de 2 » (faux) ; « ajouter à une série une valeur égale à sa moyenne ne change pas la moyenne » (vrai) ; « une série de 10 valeurs de moyenne 12 a pour somme 120 » (vrai) ; « la moyenne de deux groupes est toujours la moyenne de leurs deux moyennes » (faux, sauf effectifs égaux) (vrai/faux, 5 var.) — 2-371")],
  note="3 questions, toutes neuves : aucun Cours de moyenne en 2de ni au collège (8190200a, 5e, « Quelles phrases sont vraies », écarté : niveau de plus pour une question)."),
 dict(p=P1, g='Moyenne', r='moyenne', t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Moyenne : que faire ? » : on connaît la moyenne et l'effectif, on ajoute une valeur → retrouver la somme (n × m), ajouter, diviser par n + 1 ; chaque valeur transformée en ax + b → transformer la moyenne, sans recalculer ; deux groupes de moyennes connues → pondérer par les effectifs, pas la moyenne des moyennes ; note à obtenir pour atteindre une moyenne → somme visée moins somme actuelle ; série en tableau d'effectifs → moyenne pondérée (pièges : diviser par n au lieu de n + 1, moyenne des moyennes) (choix simple, 5 var.) — 2-371")],
  note="2 questions, sans calcul."),
 dict(p=P1, g='Moyenne', r='moyenne', t='Applications',
  m=[('ba0925ce', 3), ('a4de4154', 5), ('7bb351d0', 2, [0, 2])], ecrire=[],
  note="10 questions : linéarité (+ b, conversion de notes, Celsius → Fahrenheit, 2-369) ; ajout ou retrait d'une valeur, valeur à ajouter, sens de variation sans calcul (2-371) ; note à obtenir et moyenne de deux groupes (7bb351d0, 4e). À compléter : ba0925ce v1, v2 ; a4de4154 v1 ; 7bb351d0 v0, v2."),
 dict(p=P1, g='Médiane et quartiles', r='Indicateurs', t='Cours',
  m=[('2eef19dd', 1), ('afacba84', 1), ('f9145921', 2, [1, 2]), ('476e70f2', 1, [1]), ('82ba1365', 1, [0]), ('e8990535', 1, [0])], ecrire=[],
  note="7 questions, aucune à écrire : cartes de la médiane et des quartiles (3e) ; vrai/faux (la médiane n'est pas toujours une valeur, une valeur extrême ne la change pas, 2-479 ; la moitié des valeurs entre Q1 et Q3) ; interpréter Q1 ou Q3 (82ba1365 v0, 2-402) et la médiane (e8990535 v0, 4e) : « à savoir » à choix, donc en Cours."),
 dict(p=P1, g='Médiane et quartiles', r='Indicateurs', t='Méthodes',
  m=[('f51430d2', 2), ('fd34227a', 2), ('e647533a', 1)], ecrire=[],
  note="5 questions (3e), aucune à écrire : rang de la médiane (effectif pair ou impair), rang de Q1 et de Q3, étapes pour trouver la médiane d'un tableau d'effectifs."),
 dict(p=P1, g='Médiane et quartiles', r='Indicateurs', t='Applications',
  m=[('3c411c3b', 5), ('82ba1365', 1, [1]), ('e8990535', 1, [1])], ecrire=[],
  note="7 questions : médiane après l'ajout ou le retrait d'une valeur, valeur à ajouter pour une médiane donnée (2-479) ; « au moins combien de valeurs ⩽ Q1 » (2-402) ; « au moins combien ⩾ la médiane » (4e). À compléter : 3c411c3b v0 à v2 ; e8990535 v1."),
 dict(p=P1, g='Écart type', r='écart-type', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Écart type » : σ mesure la dispersion des valeurs autour de la moyenne ; σ = racine carrée de la moyenne des carrés des écarts à la moyenne ; même unité que les valeurs ; σ = 0 si et seulement si toutes les valeurs sont égales ; on le calcule avec la calculatrice ou un tableur ; ajouter b à chaque valeur ne change pas σ, multiplier par a > 0 le multiplie par a — 2-370"),
  ('C4', 2, "Vrai ou faux : « un écart type peut être négatif » (faux) ; « plus l'écart type est grand, plus les valeurs sont dispersées autour de la moyenne » (vrai) ; « si on ajoute 3 à chaque valeur, l'écart type augmente de 3 » (faux) ; « deux séries de même moyenne ont le même écart type » (faux) ; « si toutes les valeurs sont égales, l'écart type est nul » (vrai) (vrai/faux, 5 var.) — 2-370")],
  note="3 questions, toutes neuves : aucun Cours d'écart type en 2de (ceux de 1re spé parlent de variables aléatoires)."),
 dict(p=P1, g='Écart type', r='écart-type', t='Applications',
  m=[('ef92701a', 4)], ecrire=[],
  note="4 questions : calculer σ (5 et 8 valeurs, moyenne donnée), comparer deux écarts types sans calcul, moyenne et σ d'un tableau d'effectifs. Pas de Méthodes : aucune démarche à choisir. À compléter : ef92701a v0, v1."),
 dict(p=P1, g='Moyenne et écart type en Python', r='Indicateurs', t='Algorithmes',
  m=[('4ce02817', 3), ('f77e86cf', 2)], ecrire=[],
  note="5 questions, les deux points du BO (2-233, 2-417) : faire tourner une fonction qui renvoie une moyenne (simple, avec randint, pondérée) puis un écart type. À compléter : 4ce02817 v0, v2 ; f77e86cf v1."),
 dict(p=P1, g='Comparer deux séries', r='Indicateurs', t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Comparer deux séries » : comparer leur position (moyenne ou médiane) et leur dispersion (écart type ou écart interquartile Q3 − Q1) ; on compare des indicateurs de même nature : le couple moyenne – écart type, ou le couple médiane – écart interquartile ; la médiane et l'écart interquartile ne sont pas sensibles aux valeurs extrêmes ; les boîtes à moustaches mettent ce couple sous les yeux — 2-382, 2-483"),
  ('C6', 2, "Vrai ou faux : « la série qui a le plus grand écart type a les meilleurs résultats » (faux) ; « une valeur très grande change la moyenne, mais pas la médiane » (vrai) ; « l'écart interquartile est la différence entre la plus grande et la plus petite valeur » (faux, c'est l'étendue) ; « pour comparer deux séries, on peut comparer la moyenne de l'une à la médiane de l'autre » (faux) ; « deux séries peuvent avoir la même médiane et des dispersions très différentes » (vrai) (vrai/faux, 5 var.) — 2-483")],
  note="3 questions, toutes neuves."),
 dict(p=P1, g='Comparer deux séries', r='Indicateurs', t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« Quel couple d'indicateurs ? » : la série a des valeurs extrêmes → médiane et écart interquartile ; on connaît moyenne et écart type → ce couple ; deux boîtes à moustaches → position de la médiane, largeur de la boîte ; « qui est le plus régulier ? » → la dispersion, pas la position ; « qui a les meilleurs résultats ? » → la position (pièges : prendre l'écart type pour un niveau, mélanger moyenne et écart interquartile) (choix simple, 5 var.) — 2-483")],
  note="2 questions, sans calcul."),
 dict(p=P1, g='Comparer deux séries', r='Indicateurs', t='Applications',
  m=[('893eb3cd', 3), ('6b2b7055', 3), ('b73677c8', 3, [0, 1, 2, 3, 4])], ecrire=[],
  note="9 questions, les trois capacités du BO : moyenne – écart type (2-382), médiane – écart interquartile (2-483), boîtes à moustaches données (2-484). À compléter : 6b2b7055 v0."),
 dict(p=P1, g='Comparer deux séries', r='Indicateurs', t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Choisir en comparant deux séries » : deux archers (5 ou 6 scores, moyenne et σ à la calculatrice, lequel sélectionner pour la régularité ?) ; deux machines qui remplissent des paquets (moyenne visée, σ donné : laquelle régler ?) ; deux lignes de bus (médiane et écart interquartile des retards donnés par leurs quartiles : laquelle est la plus fiable ?) (3 var., une case de calcul et un choix justifié, 3 erreurs prévues par case d'écriture) — 2-382")],
  note="2 questions, toutes neuves : aucun problème de comparaison publié en 2de (3afa8d97, 4e, compare des moyennes et des étendues)."),
 dict(p=P1, g=None, r='Indicateurs', t='Bilan',
  m=[('ba0925ce', 1), ('a4de4154', 1), ('7bb351d0', 1, [0, 2]), ('f9145921', 1, [1, 2]), ('82ba1365', 1), ('e8990535', 1, [1]),
     ('3c411c3b', 1), ('f51430d2', 1), ('ef92701a', 1), ('893eb3cd', 1), ('6b2b7055', 1), ('b73677c8', 1)],
  ecrire=[('C2', 1, ''), ('M1', 1, ''), ('C4', 1, ''), ('C6', 1, ''), ('M2', 1, ''), ('P1', 1, '')],
  note="12 de l'existant + 6 neufs évaluables → 18. Rangé sous « Indicateurs », nœud commun aux groupes (moyenne, écart-type et Indicateurs). Sans la série Algorithmes ni les cartes."),
 # ── Partie 2 : séries regroupées en classes ─────────────────────────────────────────────
 dict(p=P2, g='Histogramme et polygone des fréquences cumulées', r='Représenter des données', t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Histogramme, polygone des fréquences cumulées » : série continue regroupée en classes de même amplitude ; histogramme : un rectangle par classe, de hauteur proportionnelle à l'effectif ; polygone des fréquences cumulées croissantes : on relie les points (borne supérieure de la classe ; fréquence cumulée), en partant de (borne inférieure de la 1re classe ; 0) ; on y lit une estimation de la médiane (fréquence 0,5) et des quartiles (0,25 et 0,75) — 2-372, 2-480"),
  ('C8', 2, "Vrai ou faux : « dans un histogramme à classes de même amplitude, le plus haut rectangle est la classe de plus grand effectif » (vrai) ; « le polygone des fréquences cumulées croissantes peut redescendre » (faux) ; « le dernier point du polygone a pour ordonnée 1 (ou 100 %) » (vrai) ; « on place la fréquence cumulée d'une classe au centre de la classe » (faux, à sa borne supérieure) ; « la médiane se lit à l'abscisse du point d'ordonnée 0,5 » (vrai) (vrai/faux, 5 var.) — 2-480")],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Histogramme et polygone des fréquences cumulées', r='Représenter des données', t='Applications',
  m=[('7ca1d2da', 3), ('7a56029d', 4, [0, 1, 2, 3, 4])], ecrire=[],
  note="7 questions : lire un histogramme (effectif d'une classe, classe modale, proportion, 2-372) ; lire un polygone des fréquences cumulées (fréquence au plus, médiane, quartiles, 2-480). 77305937 (classes inégales, l'aire fait l'effectif) écarté : le BO dit « classes de même amplitude ». À compléter : 7ca1d2da v0, v1 ; 7a56029d v0, v1."),
 dict(p=P2, g="Moyenne et médiane d'une série en classes", r='Indicateurs', t='Cours', m=[], ecrire=[
  ('C9', 1, "Carte « Série en classes : moyenne et médiane » : si la répartition est uniforme dans chaque classe, chaque valeur est remplacée par le centre de sa classe, et la moyenne est la moyenne pondérée des centres ; on connaît la moyenne de chaque classe → moyenne pondérée de ces moyennes par les effectifs ; la classe médiane est celle où l'effectif cumulé dépasse la moitié de l'effectif total ; on estime la médiane en supposant la répartition uniforme dans la classe médiane (proportionnalité) — 2-481"),
  ('C10', 2, "Vrai ou faux : « la classe médiane est la classe qui a le plus grand effectif » (faux) ; « la moyenne calculée avec les centres des classes est une valeur approchée » (vrai) ; « la moyenne d'une série en classes est la moyenne des centres des classes » (faux, pondérée par les effectifs) ; « la médiane estimée se trouve dans la classe médiane » (vrai) ; « le centre de la classe [10 ; 20[ est 15 » (vrai) (vrai/faux, 5 var.) — 2-381")],
  note="3 questions, toutes neuves."),
 dict(p=P2, g="Moyenne et médiane d'une série en classes", r='Indicateurs', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Série en classes : que faire ? » : moyenne de chaque classe connue → moyenne pondérée par les effectifs ; seulement les effectifs → centres des classes ; médiane → effectifs cumulés, puis la classe où l'on dépasse N/2 ; estimer la médiane → proportionnalité dans la classe médiane ; médiane sur un polygone → abscisse du point d'ordonnée 0,5 (pièges : moyenne des centres sans les effectifs, classe de plus grand effectif) (choix simple, 5 var.) — 2-380"),
  ('M4', 1, "Étapes à ranger : estimer la médiane d'une série en classes (effectif total ; effectifs cumulés croissants ; classe médiane ; proportion de N/2 restant à atteindre dans la classe ; borne inférieure + cette proportion × amplitude) (ranger, 2 var.) — 2-482")],
  note="3 questions, sans calcul."),
 dict(p=P2, g="Moyenne et médiane d'une série en classes", r='Indicateurs', t='Applications',
  m=[('03d8f171', 1), ('90e2e7d8', 1), ('b7c71958', 1), ('8d94fd69', 1)], ecrire=[
  ('A1', 2, "« Série en classes lue sur un histogramme » : moyenne par les centres des classes lue sur un histogramme ; classe médiane lue sur un histogramme ; médiane estimée à partir d'un tableau d'effectifs cumulés (3 var., 3 erreurs prévues par case) — 2-481")],
  note="6 questions, les quatre points (2-380, 2-481, 2-381, 2-482) : les quatre modèles publiés n'ont qu'une variation chacun (tirée), d'où A1 sur une représentation graphique. À compléter : 03d8f171, 90e2e7d8, 8d94fd69 (v0)."),
 dict(p=P2, g="Moyenne et médiane d'une série en classes", r='Indicateurs', t='Problèmes', m=[], ecrire=[
  ('P2', 2, "« Comparer deux séries en classes » : deux histogrammes (temps de course de deux classes) : laquelle a la plus grande moyenne estimée ? ; deux polygones des fréquences cumulées (durées de vie de deux ampoules) : médianes lues, laquelle choisir ? ; tableau en classes de deux usines (moyenne estimée, classe médiane) (3 var., 3 erreurs prévues par case d'écriture) — 2-484")],
  note="2 questions, toutes neuves : la comparaison sur des représentations graphiques données (2-484), en classes."),
 dict(p=P2, g=None, r='Statistiques', t='Bilan',
  m=[('7ca1d2da', 1), ('7a56029d', 1), ('03d8f171', 1), ('90e2e7d8', 1), ('b7c71958', 1), ('8d94fd69', 1)],
  ecrire=[('C8', 1, ''), ('C10', 1, ''), ('M3', 1, ''), ('M4', 1, ''), ('A1', 1, ''), ('P2', 1, '')],
  note="6 de l'existant + 6 neufs évaluables → 12. Rangé sous « Statistiques », nœud commun lu en base à « Représenter des données » et « Indicateurs »."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["4", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Moyenne, médiane et quartiles (4e, 3e)',
  m=[('db441365', 1), ('c2497d96', 2, [0, 1]), ('96992ea8', 2), ('6acde723', 1), ('acaa7317', 2), ('1bd7378d', 2, [0, 1])],
  note="10 questions : carte de la boîte à moustaches (3e) en tête ; moyenne pondérée d'un tableau ou d'un diagramme (4e) ; médiane d'une série à effectifs ; effectifs cumulés (pour le polygone) ; quartiles ; lire une boîte à moustaches (3e). Variations qui ont leurs erreurs prévues."),
]

QUESTIONS = [
 "Emprunter dix modèles du collège (3e : cartes de la médiane et des quartiles, vrai/faux, rangs de la médiane et des quartiles ; 4e : 7bb351d0 « Problèmes avec les indicateurs », e8990535 « Interpréter la médiane ») ; niveauxAcceptes: [\"3\", \"4\"] ? Recommandation : oui (aucun Cours ni aucune Méthode de médiane et de quartiles en 2de, et le BO les dit acquis du cycle 4).",
 "Préparation : une série « Moyenne, médiane et quartiles (4e, 3e) », niveauxPreparation: [\"4\", \"3\"] ? Recommandation : oui.",
 "Deux parties : « Indicateurs de position et de dispersion » (moyenne, médiane et quartiles, écart type, Python, comparer deux séries) et « Séries regroupées en classes » (histogramme et polygone, moyenne et médiane en classes). Recommandation : oui (le BO sépare « Statistiques à une variable » et « Regroupement par classes »).",
]
