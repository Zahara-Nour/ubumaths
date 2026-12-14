# Découpage et composition des séries de « Mesurer une ouverture : les angles » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre : « Grandeurs et mesures › Angles » (97a91bc8) et ses enfants « mesure en degrés » (8bbc723f), « construction »
# (af1a8e34) ; « Géométrie › Figures planes › médiatrice et bissectrice » (4f60ebf4) ; « Algorithmique ›
# Préalgorithmique » (3854295b). Partie 1 tout sous « Angles » ; partie 2 sous « médiatrice et bissectrice ».
P1, P2 = 'Nommer, mesurer, construire un angle', "La bissectrice d'un angle"
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Vocabulaire des angles', r='Angles', t='Cours', m=[('c8741112', 3, [4, 5, 6])], ecrire=[
  "C1. Carte : un angle (sommet, deux côtés, notation $\\widehat{xOy}$ avec le sommet au milieu) et sa nature d'après sa mesure : nul 0°, aigu entre 0° et 90°, droit 90°, obtus entre 90° et 180°, plat 180°, plein 360° (figures) — 6-168",
  "C2. Carte : angles adjacents (même sommet, un côté commun, de part et d'autre de ce côté), opposés par le sommet (côtés dans le prolongement l'un de l'autre), supplémentaires (somme 180°) ; figures — 6-168",
  "C3. Vrai ou faux, 3 var. : « dans $\\widehat{ABC}$, le sommet de l'angle est $B$ » (vrai) ; « un angle obtus mesure plus de 180° » (faux) ; « deux angles supplémentaires sont toujours adjacents » (faux) ×2 — 6-168"],
  note="2 cartes + 5 questions. c8741112 v5 (nul, droit, plat, plein : combien de degrés ?), v6 (aigu, obtus : entre … et …), v7 (nom d'après la mesure) : des « À savoir », donc en Cours."),
 dict(p=P1, g='Vocabulaire des angles', r='Angles', t='Applications', m=[('c8741112', 3, [0, 1, 3]), ('6ff9a5e2', 2)], ecrire=[],
  note="5 questions : nature d'un angle dessiné (v1), adjacents ou opposés par le sommet (v2), noter l'angle de sommet A dans un triangle (v4) ; tous les noms d'un même angle (6ff9a5e2, 2 des 3 figures)."),
 dict(p=P1, g='Calculer un angle sur une figure', r='Angles', t='Méthodes', m=[], ecrire=[
  "M1. « [AD) partage l'angle droit (ou plat) $\\widehat{BAC}$ ; on connaît $\\widehat{BAD}$. Comment trouver $\\widehat{DAC}$ ? » choix simple, 2 var. : 90° − $\\widehat{BAD}$ / 180° − $\\widehat{BAD}$ (pièges : l'autre des deux ; $\\widehat{BAD}$ + 90° ; le mesurer au rapporteur), mesure tirée ×2 — 6-168",
  "M2. « La figure n'est pas en vraie grandeur. Pour connaître $\\widehat{DAC}$, que faire ? » choix simple : le calculer avec les mesures données (pièges : le mesurer au rapporteur sur la figure ; l'estimer à l'œil ; on ne peut pas le savoir) ×1 — 6-168"],
  note="3 questions : choisir le calcul avant 47ec40d1, où on le fait ; et savoir qu'on ne mesure pas une figure à main levée."),
 dict(p=P1, g='Calculer un angle sur une figure', r='Angles', t='Applications', m=[('47ec40d1', 6), ('c8741112', 1, [2])], ecrire=[],
  note="7 questions : les 6 variations de 47ec40d1 (complément à 90°, à 180°, différence, angle droit ou plat partagé en angles égaux, somme de trois angles) et le supplémentaire d'un angle (c8741112 v3)."),
 dict(p=P1, g='Mesurer un angle', r='mesure en degrés', t='Cours', m=[], ecrire=[
  "C4. Carte : le degré et le rapporteur (centre du rapporteur sur le sommet, un 0 sur un côté, lire où passe l'autre côté sur la graduation qui part de ce 0 ; estimer d'abord : aigu ou obtus) ; figure — 6-169",
  "C5. Vrai ou faux, 3 var. : « la mesure d'un angle dépend de la longueur de ses côtés » (faux) ; « on pose le centre du rapporteur sur le sommet de l'angle » (vrai) ; « un angle obtus se lit sur la graduation qui donne moins de 90° » (faux) ×2 — 6-169"],
  note="1 carte + 2 questions : la mesure ne dépend pas de la longueur des côtés (erreur fréquente), le bon placement du rapporteur."),
 dict(p=P1, g='Mesurer un angle', r='mesure en degrés', t='Méthodes', m=[], ecrire=[
  "M3. « Mesurer un angle au rapporteur » : 3 étapes à ranger (placer le centre du rapporteur sur le sommet ; aligner un 0 sur un côté ; lire, sur la graduation qui part de ce 0, où passe l'autre côté) ×1 — 6-169",
  "M4. « L'angle est obtus. Sur le rapporteur, l'autre côté passe entre les nombres 50 et 130. Quelle est sa mesure ? » choix simple : 130° (pièges : 50° ; 180° ; on ne peut pas savoir), nombres tirés, aigu ou obtus ×1 — 6-169"],
  note="2 questions : l'ordre des gestes et le choix de la graduation (l'erreur la plus courante), avant 3be08965."),
 dict(p=P1, g='Mesurer un angle', r='mesure en degrés', t='Applications', m=[('87623856', 2), ('3be08965', 4)], ecrire=[],
  note="6 questions : estimer sans rapporteur (×2) ; lire un rapporteur posé, mesurer avec le rapporteur à poser (les 4 variations)."),
 dict(p=P1, g='Construire un angle', r='construction', t='Méthodes', m=[], ecrire=[
  "M5. « Construire la demi-droite [Oy) telle que $\\widehat{xOy} = 65°$ » : 4 étapes à ranger (placer le centre du rapporteur en O ; aligner un 0 sur [Ox) ; marquer un point à 65° sur la graduation qui part de ce 0 ; tracer la demi-droite d'origine O qui passe par ce point), mesure tirée ×1 — 6-170"],
  note="1 question, avant 2291c83c."),
 dict(p=P1, g='Construire un angle', r='construction', t='Applications', m=[('2291c83c', 3)], ecrire=[],
  note="3 questions, les 3 variations : construire un angle de mesure donnée (côté horizontal vers la droite, vers la gauche, oblique)."),
 dict(p=P1, g='Programmer un chemin', r='Préalgorithmique', t='Algorithmes', m=[('94d75415', 6)], ecrire=[],
  note="6 questions, les 6 variations : faire tracer un chemin à la tortue (3 à 6 traits), mener un robot dans un couloir (avancer, pivoter d'un quart de tour). Point 6-197, réparti dans ce chapitre (tourner d'un angle donné). Hors bilan."),
 dict(p=P1, g=None, r='Angles', t='Bilan', m=[('c8741112', 3, [0, 1, 2]), ('6ff9a5e2', 1), ('47ec40d1', 2, [1, 5]), ('87623856', 1), ('3be08965', 2, [1, 3]), ('2291c83c', 1, [2])], ecrire=[],
  note="10 de l'existant + les 7 neufs évaluables de la partie (C3, M1, M2, C5, M3, M4, M5) → 17. Ni la tortue ni le robot (règle : pas d'algorithme dans un bilan)."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g="Bissectrice d'un angle", r='médiatrice et bissectrice', t='Cours', m=[('e60b68f8', 1, [1])], ecrire=[
  "C6. Carte : la bissectrice d'un angle (la demi-droite qui part du sommet et partage l'angle en deux angles de même mesure ; chacun mesure la moitié de l'angle ; codage) ; figure — 6-171",
  "C7. Vrai ou faux, 3 var. : « la bissectrice d'un angle de 70° fait 35° avec chacun de ses côtés » (vrai, mesure tirée) ; « une demi-droite qui part du sommet est toujours la bissectrice de l'angle » (faux) ; « la bissectrice partage l'angle en deux angles de même mesure » (vrai) ×2 — 6-171"],
  note="1 carte + 3 questions. e60b68f8 v2 (« qu'est-ce que la bissectrice ? », à choix) est un « À savoir », donc en Cours."),
 dict(p=P2, g="Bissectrice d'un angle", r='médiatrice et bissectrice', t='Méthodes', m=[], ecrire=[
  "M6. « Construire la bissectrice d'un angle $\\widehat{xOy}$ au compas » : 3 étapes à ranger (arc de centre O qui coupe [Ox) en M et [Oy) en N ; deux arcs de même rayon, de centres M et N, qui se coupent en P ; tracer [OP)) ×1 — 6-172",
  "M7. « Construire la bissectrice d'un angle de 64° au rapporteur : que faire ? » choix simple : construire, à partir d'un côté, un angle de 32° (pièges : un angle de 64° ; un angle de 128° ; joindre le sommet au milieu d'un segment qui relie deux points pris au hasard sur les côtés), mesure paire tirée ×1 — 6-172"],
  note="2 questions : les deux manières de construire (compas, rapporteur), avant 03bf0d26."),
 dict(p=P2, g="Bissectrice d'un angle", r='médiatrice et bissectrice', t='Applications', m=[('e60b68f8', 4, [0, 2, 3, 4]), ('03bf0d26', 2)], ecrire=[],
  note="6 questions : est-ce la bissectrice ? (v1, 3 cas), l'angle entier d'après la moitié (v3), la moitié d'après l'angle (v4), le tableau (v5) ; construire la bissectrice au compas (les 2 variations)."),
 dict(p=P2, g=None, r='médiatrice et bissectrice', t='Bilan', m=[('e60b68f8', 3, [0, 2, 3]), ('03bf0d26', 1)], ecrire=[],
  note="4 de l'existant + les 3 neufs évaluables de la partie (C7, M6, M7) → 7. Une partie d'un seul groupe : un bilan court."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM2"]).
PREPARATION = [
 dict(titre='Les angles au CM2', m=[('8da9f669', 2, [0, 2]), ('4c1ce174', 1, [0]), ('97f2374b', 1, [0]), ('a741e3dd', 2, [0, 2])],
  note="6 questions de CM1-CM2 : sommet d'un angle, aigu, droit ou obtus (8da9f669 v1, v3) ; noter un angle marqué (4c1ce174 v1) ; le plus grand de deux angles aux côtés de longueurs différentes (97f2374b v1) ; quel angle mesure 90° (a741e3dd v1), un angle de N° est-il aigu, droit ou obtus (v3)."),
]

# Modèles publiés retenus sans erreur prévue sur une case (question:specs, variations depuis 1) : à compléter.
ERREURS_A_ECRIRE = {
 'c8741112 v3': "supplémentaire d'un angle de a° : 180 − a",
 'e60b68f8 v3': "angle entier d'après la moitié : 2c",
}

ECARTES = {
 'a741e3dd v2, v4': "plier un angle droit, angle d'un rectangle (CM2) : sans erreur prévue, et doublés par la carte C1",
 '5834743b': "codes d'angles et de longueurs égaux (CM2) : sert le ch. 12 (triangles particuliers) plus que celui-ci",
 '4c1ce174 v2, v3': "sommet de l'angle noté, quel angle est noté (CM) : doublés par c8741112 v4 et 6ff9a5e2 en 6e",
 '7a3e2bc9, 4e98c2d6, e4b77481': "angles d'un triangle : ch. 12",
}
