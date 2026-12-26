# Découpage et composition des séries de « Repérer un maximum : variations et extrémums » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2 = 'Variations et extrémums', 'Fonctions affines'
S = [
 # ── Partie 1 : variations et extrémums ───────────────────────────────────────────────────
 dict(p=P1, g='Sens de variation et tableau de variations', r='variations', t='Cours', m=[('93bc8b5e', 1, [3])], ecrire=[
  ('C1', 1, "Carte « Sens de variation » : f croissante sur I : pour tous a < b de I, f(a) ⩽ f(b) (la courbe monte de gauche à droite) ; décroissante : f(a) ⩾ f(b) ; monotone = croissante ou décroissante sur tout I ; le tableau de variations résume : flèches, et images aux bornes et aux changements de sens — 2-345"),
  ('C2', 2, "Vrai ou faux : « f croissante sur [0 ; 5] ⟹ f(1) ⩽ f(4) » (vrai) ; « f(0) < f(3) ⟹ f croissante sur [0 ; 3] » (faux, deux valeurs ne suffisent pas) ; « dans un tableau de variations, une flèche vers le bas signifie que f est négative » (faux) ; « une fonction croissante sur [0 ; 2] et sur [2 ; 5] est croissante sur [0 ; 5] » (vrai) ; « un tableau de valeurs de la calculatrice prouve le sens de variation » (faux, il le fait conjecturer) (vrai/faux, 5 var.) — 2-473")],
  note="4 questions, 3 neuves : aucun Cours de variations publié (2de ni collège). 93bc8b5e v3 (« f croissante sur I, a < b : que déduire ? ») est un « à savoir » à choix : en Cours."),
 dict(p=P1, g='Sens de variation et tableau de variations', r='variations', t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Comment décrire les variations ? » : courbe → regarder si elle monte ou descend de gauche à droite ; tableau → lire les flèches ; formule → tableau de valeurs ou courbe de la calculatrice, et c'est une conjecture ; comparer f(u) et f(v) → u et v dans un même intervalle où f est monotone, sinon on ne peut pas conclure ; fonction affine → signe de m (pièges : lire de droite à gauche, croire qu'un tableau de valeurs prouve, comparer à travers un changement de sens) (choix simple, 5 var.) — 2-349"),
  ('M2', 1, "Étapes à ranger : dresser le tableau de variations d'une fonction lue sur sa courbe (ensemble de définition sur la ligne des x ; abscisses où la courbe change de sens ; images aux bornes et en ces points ; flèches) (ranger, 2 var.) — 2-349")],
  note="3 questions, sans calcul."),
 dict(p=P1, g='Sens de variation et tableau de variations', r='variations', t='Applications',
  m=[('93bc8b5e', 2, [0, 1, 2]), ('9e35f8ba', 2), ('3810a06c', 2), ('7f82d15a', 1, [1]), ('852e04db', 2)], ecrire=[
  ('A1', 2, "« Conjecturer les variations avec la calculatrice » : un tableau de valeurs de la calculatrice (pas 0,5) d'une fonction donnée par sa formule ; sur quel intervalle semble-t-elle croissante ? ; un tableau trop grossier qui cache un changement de sens (resserrer le pas) ; vers quelle valeur de x semble se trouver le maximum ? (tableau vertical, 3 var., 3 erreurs prévues par case) — 2-351")],
  note="11 questions : croissante ou décroissante sur un intervalle de la courbe (2-345) ; lire un tableau de variations (2-473) ; relier courbe et tableau (2-349, deux sens) ; compléter le tableau lu sur la courbe (7f82d15a v1) ; comparer des images avec le tableau (2-473) ; conjecturer avec la calculatrice (A1, 2-351, aucun modèle publié). À compléter : 9e35f8ba v0, v1 ; 7f82d15a v1."),
 dict(p=P1, g='Extrémums', r='extremums', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Maximum, minimum » : M est le maximum de f sur I s'il existe a dans I avec f(a) = M et f(x) ⩽ M pour tout x de I (« atteint en a ») ; minimum de même ; le maximum est une valeur de f, pas une abscisse ; sur un intervalle fermé, il se lit à un changement de sens ou à une borne — 2-346"),
  ('C4', 2, "Vrai ou faux : « si f(x) ⩽ 7 pour tout x de I, alors 7 est le maximum de f sur I » (faux, il faut qu'il soit atteint) ; « le maximum de f sur [−2 ; 5] est atteint en x = 3 : le maximum vaut 3 » (faux) ; « un minimum peut être atteint à une borne de l'intervalle » (vrai) ; « une fonction croissante sur [a ; b] a pour maximum f(b) » (vrai) ; « le maximum sur [0 ; 2] est aussi le maximum sur [0 ; 10] » (faux) (vrai/faux, 5 var.) — 2-346")],
  note="3 questions, toutes neuves."),
 dict(p=P1, g='Extrémums', r='extremums', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Où chercher le maximum ? » : sur un tableau → comparer les valeurs au bout des flèches montantes (sommets et bornes) ; sur une courbe → le point le plus haut, puis lire son ordonnée (la valeur) et son abscisse (où il est atteint) ; sur un sous-intervalle → ne garder que la partie du tableau sur cet intervalle ; fonction croissante sur [a ; b] → f(b) ; problème concret → modéliser par une fonction, puis lire le maximum sur sa courbe ou son tableau (pièges : donner l'abscisse pour le maximum, garder un sommet hors de l'intervalle) (choix simple, 5 var.) — 2-350")],
  note="2 questions, sans calcul."),
 dict(p=P1, g='Extrémums', r='extremums', t='Applications',
  m=[('39154ac5', 2), ('e372112e', 3)], ecrire=[],
  note="5 questions : maximum et minimum lus sur une courbe, et où ils sont atteints (2-350) ; sur un tableau de variations, sur tout l'intervalle ou une partie, encadrer f(x) (2-346). À compléter : 39154ac5 v0, v1 ; e372112e v0, v1."),
 dict(p=P1, g='Extrémums', r='extremums', t='Problèmes', m=[], ecrire=[
  ('P1', 3, "« Problème d'optimisation » : aire maximale d'un enclos rectangulaire de périmètre fixé (courbe de A(x), dimensions et aire maximales) ; hauteur maximale d'une balle et instant (courbe) ; bénéfice B(x) d'un artisan donné par son tableau de variations (nombre d'objets et bénéfice maximal) ; volume d'une boîte découpée dans une plaque (tableau de valeurs de la calculatrice, encadrer x du maximum) (4 var., 3 erreurs prévues par case) — 2-353")],
  note="3 questions, toutes neuves : aucun modèle publié d'optimisation (les problèmes de courbe de 2de et 3e demandent des images et des antécédents, pas un maximum)."),
 dict(p=P1, g='Approcher un maximum ou une longueur', r='Généralités sur les fonctions', t='Algorithmes',
  m=[('d01cf16b', 3), ('f34d0f5f', 2), ('3cacefc5', 1, [0]), ('5a0a2ea8', 1)], ecrire=[],
  note="7 questions, les deux « exemples d'algorithme » du BO et la boucle while : maximum par balayage (faire tourner, compléter, interpréter, 2-361) ; longueur d'une portion de courbe par une ligne brisée (2-362) ; faire tourner puis écrire une boucle while (2-413, 2-227 ; 3cacefc5 est déjà au ch. 4, v0 ici). Pas de dichotomie : aucun modèle publié, et pour un maximum elle n'est pas au programme courant ; voir question 3. À compléter : d01cf16b v0, f34d0f5f v0, 3cacefc5 v0."),
 dict(p=P1, g=None, r='Généralités sur les fonctions', t='Bilan',
  m=[('93bc8b5e', 1, [0, 1, 2]), ('9e35f8ba', 1), ('3810a06c', 1), ('7f82d15a', 1, [1]), ('852e04db', 1),
     ('39154ac5', 1), ('e372112e', 1)], ecrire=[('A1', 1, ''), ('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('C4', 1, ''), ('M3', 1, ''), ('P1', 1, '')],
  note="7 de l'existant + 7 neufs évaluables → 14. Rangé sous « Généralités sur les fonctions », nœud commun lu en base à « variations » et « extremums ». Sans la série Algorithmes."),
 # ── Partie 2 : fonctions affines ──────────────────────────────────────────────────────────
 dict(p=P2, g="Coefficient directeur et ordonnée à l'origine", r="coefficient directeur et ordonnée à l'origine", t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « f(x) = mx + p » : p = f(0), ordonnée à l'origine (la droite coupe l'axe des ordonnées en (0 ; p)) ; m = (f(b) − f(a))/(b − a) pour tous a ≠ b, taux d'accroissement, le même partout : quand x augmente de 1, f(x) augmente de m ; quand x augmente de h, de m × h ; sur la droite : 1 vers la droite, m vers le haut — 2-347"),
  ('C6', 2, "Vrai ou faux : « pour f(x) = 3 − 2x, l'ordonnée à l'origine est −2 » (faux) ; « si f(x) = 4x + 1, quand x augmente de 1, f(x) augmente de 4 » (vrai) ; « m = (f(b) − f(a))/(b − a) dépend des nombres a et b choisis » (faux) ; « la droite de f(x) = mx + p passe par le point (0 ; p) » (vrai) ; « si f(2) = 5 et f(4) = 9, alors m = 2 » (vrai) (vrai/faux, 5 var.) — 2-474")],
  note="3 questions, toutes neuves. Le vocabulaire du collège (2d29792b) est en Préparation."),
 dict(p=P2, g="Coefficient directeur et ordonnée à l'origine", r="coefficient directeur et ordonnée à l'origine", t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Comment trouver m ou p ? » : deux images connues → m = quotient des différences (pas l'inverse) ; droite tracée → avancer de 1 (ou d'un nombre entier d'unités) et compter la montée ; expression 3 − 2x → coefficient de x, −2 ; expression 2(x − 3) → développer d'abord ; p → calculer f(0), ou lire où la droite coupe l'axe des ordonnées (pièges : (b − a)/(f(b) − f(a)), lire p sur l'axe des abscisses, prendre le premier nombre écrit) (choix simple, 5 var.) — 2-347")],
  note="2 questions, sans calcul."),
 dict(p=P2, g="Coefficient directeur et ordonnée à l'origine", r="coefficient directeur et ordonnée à l'origine", t='Applications',
  m=[('c64028b0', 1), ('0d0e88f5', 1), ('b9771108', 1), ('51a8db37', 2), ('9414e0a3', 2, [3, 4, 5, 6, 7]), ('7d6cf480', 2, [0, 3, 4])], ecrire=[
  ('A2', 2, "« m comme taux d'accroissement » : x augmente de h, de combien augmente f(x) ? ; tableau de valeurs à pas constant → m et p ; contexte (forfait et prix au kilomètre) : que représentent m et p ? que vaut m ? (3 var., 3 erreurs prévues par case) — 2-347")],
  note="11 questions : lire p, m entier, m fractionnaire, puis l'expression sur la droite (3e, 51a8db37) ; m et p sur une expression à réduire (9414e0a3 v3 à v7) ; m par deux points ou deux images (7d6cf480 v0, v3, v4, 2de) ; m comme taux d'accroissement (A2, neuf). Les modèles de 2de à images fixes (09f0c9ec, ae0ad163, 30 variations) sont écartés au profit des droites tracées de 3e. À compléter : c64028b0, 0d0e88f5, b9771108 (toutes variations)."),
 dict(p=P2, g="Sens de variation et signe d'une fonction affine", r='variations et signe', t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Variations et signe de mx + p » : m > 0 : f croissante, la droite monte ; m < 0 : décroissante, elle descend ; m = 0 : constante ; f(x) = 0 pour x = −p/m ; f(x) est du signe de m à droite de −p/m, du signe contraire à gauche (tableau de signes) — 2-348, 2-352"),
  ('C8', 2, "Vrai ou faux : « f(x) = −3x + 5 est croissante car 5 > 0 » (faux) ; « f(x) = 2x − 6 est négative sur ]−∞ ; 3[ » (vrai) ; « la droite d'une fonction affine décroissante coupe l'axe des abscisses à droite de l'origine » (faux, ça dépend de p) ; « f(x) = 4 − x est décroissante » (vrai) ; « une fonction affine croissante est positive » (faux) (vrai/faux, 5 var.) — 2-352")],
  note="3 questions, toutes neuves."),
 dict(p=P2, g="Sens de variation et signe d'une fonction affine", r='variations et signe', t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Que regarder ? » : sens de variation → le signe de m seulement ; signe de f(x) → la racine −p/m et le signe de m ; f(x) = 5 − 2x → m = −2 (coefficient de x, pas le premier nombre) ; position de la droite → m pour la pente, p pour la hauteur à l'origine ; comparer f(1,2) et f(1,7) → le sens de variation, sans calculer (pièges : regarder p, prendre −m/p pour la racine) (choix simple, 5 var.) — 2-352")],
  note="2 questions, sans calcul."),
 dict(p=P2, g="Sens de variation et signe d'une fonction affine", r='variations et signe', t='Démonstrations',
  m=[('6fc38e87', 4)], ecrire=[],
  note="4 questions, la démonstration du BO (2-357) : calculer f(b) − f(a), justifier son signe, conclure, ranger les étapes. À compléter : 6fc38e87 v0."),
 dict(p=P2, g="Sens de variation et signe d'une fonction affine", r='variations et signe', t='Applications',
  m=[('7c0ee046', 3), ('272665a9', 2), ('6670b161', 2), ('4f887f53', 1, [6])], ecrire=[],
  note="8 questions : sens de variation d'une expression, compléter le tableau de variations sur [c ; d] (2-348) ; signes de m et p lus sur une droite sans graduations (2-348) ; sens de variation, racine et signe, sur l'expression, la droite ou le tableau de signes (2-352) ; comparer deux images par le sens de variation (4f887f53 v6). À compléter : 6670b161 v0, v1 (case « x = ? »)."),
 dict(p=P2, g='Équations et inéquations f(x) = k', r='équations', t='Applications',
  m=[('75fe996a', 1, [0, 1, 2]), ('d49de3f3', 2), ('a55ad3b4', 2), ('aeaff491', 2)], ecrire=[],
  note="7 questions, les quatre points f(x) = k et f(x) < k : graphiquement (2-339, 2-456), par le calcul (2-455, 2-457). 75fe996a n'a que des images fixes (30 variations) : v0 à v2 seulement. Pas de Cours ni de Méthodes : ceux de la résolution graphique (ch. 2) et des équations (ch. 7) existent. À compléter : 75fe996a v0 à v2, d49de3f3, a55ad3b4, aeaff491 (toutes variations)."),
 dict(p=P2, g='Équations et inéquations f(x) = k', r='équations', t='Problèmes',
  m=[('2d014bcb', 3)], ecrire=[],
  note="3 questions : salle de sport, location de voiture, facture d'eau (exprimer f(x), une image, résoudre f(x) = k en contexte). Déjà dans les Problèmes du ch. 2 : sa maîtrise compte dans les deux."),
 dict(p=P2, g=None, r='Fonctions affines', t='Bilan',
  m=[('51a8db37', 1), ('9414e0a3', 1, [3, 4, 5, 6, 7]), ('7d6cf480', 1, [0, 3, 4]), ('7c0ee046', 1), ('272665a9', 1), ('6670b161', 1),
     ('d49de3f3', 1), ('a55ad3b4', 1), ('aeaff491', 1), ('2d014bcb', 1)], ecrire=[('A2', 1, ''), ('C6', 1, ''), ('M4', 1, ''), ('C8', 1, ''), ('M5', 1, '')],
  note="10 de l'existant + 5 neufs évaluables → 15. Rangé sous « Fonctions affines », nœud commun aux trois groupes. Sans la démonstration."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["3"]) : modèles publiés de 3e.
PREPARATION = [
 dict(titre='Fonctions affines (3e)', m=[('2d29792b', 1), ('0d43f797', 2), ('15ddcc75', 2, [1, 2, 3, 4, 5]), ('b213f446', 1)],
  note="6 questions : vocabulaire (coefficient directeur, ordonnée à l'origine), reconnaître une fonction affine, calculer une image (variations qui ont leurs erreurs prévues), tracer la droite. Aucun Cours de fonctions affines au collège (seulement les fonctions linéaires)."),
]

QUESTIONS = [
 "Emprunter cinq modèles de 3e (droites tracées : c64028b0, 0d0e88f5, b9771108, 51a8db37 ; expression : 9414e0a3) dans « Coefficient directeur et ordonnée à l'origine », plutôt que les deux modèles de 2de à images fixes (09f0c9ec, ae0ad163) ; niveauxAcceptes: [\"3\"] ? Recommandation : oui.",
 "Préparation : une série « Fonctions affines (3e) », niveauxPreparation: [\"3\"] ? Recommandation : oui.",
 "Dichotomie : le BO cite « balayage, dichotomie » pour approcher un extremum ; seul le balayage a un modèle. En écrire un pour la dichotomie (sur la recherche d'un maximum, via le signe de f(x + h) − f(x)) ? Recommandation : non (la dichotomie est faite pour une solution de f(x) = 0, ch. 12 et 1re ; ici elle forcerait un procédé hors du cours).",
]
