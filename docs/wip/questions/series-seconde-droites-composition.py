# Découpage et composition des séries de « Décrire une droite par un calcul : les équations de droites » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2 = 'Équations de droites', 'Positions relatives'
S = [
 # ── Partie 1 : équations de droites ───────────────────────────────────────────────────────
 dict(p=P1, g='Vecteur directeur et pente', r='vecteur directeur', t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Vecteur directeur, pente » : u non nul dirige d s'il est colinéaire à AB pour deux points A, B de d ; tout multiple non nul de u dirige aussi d ; d non parallèle à l'axe des ordonnées : pente m = (y_B − y_A)/(x_B − x_A), la même pour tous A ≠ B, et (1 ; m) dirige d ; quand x augmente de 1, y augmente de m ; d parallèle à l'axe des ordonnées : pas de pente, (0 ; 1) la dirige — 2-311"),
  ('C2', 2, "Vrai ou faux : « (2 ; −6) et (−1 ; 3) dirigent la même droite » (vrai) ; « la pente de (AB) est (x_B − x_A)/(y_B − y_A) » (faux) ; « une droite parallèle à l'axe des ordonnées a pour pente 0 » (faux, elle n'en a pas) ; « une droite de pente −2 descend de gauche à droite » (vrai) ; « (1 ; m) est un vecteur directeur de la droite de pente m » (vrai) (vrai/faux, 5 var.) — 2-311")],
  note="3 questions, toutes neuves : aucun Cours de vecteur directeur ni de pente de droite publié (ceux du ch. 8 parlent de fonctions affines, ceux de 3e de lecture de a et b, en Préparation)."),
 dict(p=P1, g='Vecteur directeur et pente', r='vecteur directeur', t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Comment trouver la pente ou un vecteur directeur ? » : deux points → le vecteur AB, et la pente Δy/Δx ; droite tracée → partir d'un point, avancer de 1 (ou de q) et compter la montée ; y = mx + p → m, et (1 ; m) ; ax + by + c = 0 → (−b ; a), et m = −a/b si b ≠ 0 ; droite x = c → pas de pente, (0 ; 1) (pièges : Δx/Δy, (a ; b) pris pour vecteur directeur, p pris pour la pente) (choix simple, 5 var.) — 2-442")],
  note="2 questions, sans calcul."),
 dict(p=P1, g='Vecteur directeur et pente', r='vecteur directeur', t='Applications',
  m=[('7d6cf480', 2, [0, 1, 2, 3]), ('f381c646', 2), ('49df6491', 2), ('2540ca82', 2), ('36c21f21', 2), ('7d605742', 1, [0, 1])], ecrire=[],
  note="11 questions : pente par deux points, droite verticale sans pente (7d6cf480 v0 à v3 ; v4, fonction affine, est au ch. 8) ; pente lue sur un graphique, associer droites et équations réduites (f381c646) ; pente lue sur une équation réduite ou cartésienne (49df6491, 2-442) ; vecteur directeur lu sur un graphique (2540ca82, 2-444) ou sur une équation (36c21f21, 2-443) ; reconnaître des vecteurs directeurs (7d605742 v0, v1 ; v2, tracer, va au groupe suivant). À compléter : 7d6cf480 v1 ; f381c646 v0, v1 ; 49df6491 v0, v1 ; 2540ca82 v0, v1."),
 dict(p=P1, g='Équation réduite, équation cartésienne', r='équations de droites', t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Équations d'une droite » : toute droite a une équation cartésienne ax + by + c = 0, (a ; b) ≠ (0 ; 0), et (−b ; a) la dirige ; elle n'est pas unique (multiplier par un réel non nul) ; une droite non parallèle à l'axe des ordonnées a une seule équation réduite y = mx + p (m pente, p ordonnée à l'origine) ; parallèle à l'axe des ordonnées : x = c ; M(x ; y) est sur d si et seulement si ses coordonnées vérifient l'équation — 2-312"),
  ('C4', 2, "Vrai ou faux : « 2x − y + 3 = 0 et −4x + 2y − 6 = 0 sont deux équations de la même droite » (vrai) ; « une droite a une seule équation cartésienne » (faux) ; « la droite x = 3 a une équation réduite de la forme y = mx + p » (faux) ; « la droite y = −2x + 5 coupe l'axe des ordonnées au point (0 ; 5) » (vrai) ; « A(1 ; 4) est sur la droite y = 3x + 1 car 3 × 1 + 1 = 4 » (vrai) (vrai/faux, 5 var.) — 2-439")],
  note="3 questions, toutes neuves."),
 dict(p=P1, g='Équation réduite, équation cartésienne', r='équations de droites', t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« Que faire ? » : un point est-il sur d → remplacer x et y par ses coordonnées dans l'équation ; tracer y = mx + p → placer (0 ; p), puis avancer de 1 et monter de m ; tracer ax + by + c = 0 → isoler y (b ≠ 0), ou chercher deux points ; passer de la cartésienne à la réduite → isoler y, diviser par b ; de la réduite à la cartésienne → tout passer dans un membre (pièges : oublier de diviser par b, échanger x et y, lire p pour la pente) (choix simple, 5 var.) — 2-316")],
  note="2 questions, sans calcul."),
 dict(p=P1, g='Équation réduite, équation cartésienne', r='équations de droites', t='Applications',
  m=[('7f308eb4', 2), ('7c0f1c1a', 3), ('f5585668', 2), ('8d4bd94d', 2), ('2cfae58d', 2), ('7d605742', 1, [2])], ecrire=[],
  note="12 questions : point sur une droite, ordonnée d'un point, réduite tirée d'une cartésienne, x = c (7f308eb4, 2-439) ; point sur la droite, c pour qu'un point y soit, cartésienne tirée d'une réduite (7c0f1c1a, 2-312) ; équation réduite lue sur un graphique (f5585668) ; tracer une droite donnée par son équation réduite (8d4bd94d, 2-316) ou cartésienne (2cfae58d, 2-445) ; tracer par un point et un vecteur directeur (7d605742 v2). À compléter : 7f308eb4 v2, v3."),
 dict(p=P1, g='Équation réduite, équation cartésienne', r='équations de droites', t='Démonstrations',
  m=[('c6a96fbf', 4)], ecrire=[],
  note="4 questions, la démonstration du BO (2-320) : coordonnées de AM, M ∈ d ⟺ det(AM, u) = 0, développer, ranger les étapes. À compléter : c6a96fbf v0, v2."),
 dict(p=P1, g='Déterminer une équation de droite', r='équations de droites', t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Quelle démarche ? » : deux points → pente par le quotient, puis p avec un des points (ou det(AM, AB) = 0) ; un point et un vecteur directeur → det(AM, u) = 0 ; un point et la pente → p = y_A − m x_A ; parallèle à une droite donnée → même pente (ou même vecteur directeur) ; deux points de même abscisse → x = c (pièges : p = y_A, droite qui passe par un seul des deux points) (choix simple, 5 var.) — 2-314"),
  ('M4', 1, "Étapes à ranger : équation réduite de (AB) par deux points (pente ; remplacer dans y = mx + p ; trouver p avec A ; vérifier avec B ; conclure), puis équation cartésienne par det(AM, AB) = 0 (ranger, 2 var.) — 2-314")],
  note="3 questions, sans calcul."),
 dict(p=P1, g='Déterminer une équation de droite', r='équations de droites', t='Applications',
  m=[('6e074f0e', 3, [0, 1, 2, 3]), ('e6552232', 2), ('d8a958ba', 2), ('1354f768', 1)], ecrire=[],
  note="8 questions, les trois cas du BO : deux points, droites verticale et horizontale (6e074f0e v0 à v3, 2-314 ; v4, fonction affine, est au ch. 8) ; un point et la pente, parallèle à une droite donnée (e6552232, 2-441) ; un point et un vecteur directeur (d8a958ba, 2-440) ; tracer par un point et sa pente (1354f768). À compléter : 6e074f0e v0 à v2 ; e6552232 v0, v1."),
 dict(p=P1, g='Déterminer une équation de droite', r='équations de droites', t='Problèmes', m=[], ecrire=[
  ('P1', 3, "« Une droite dans une situation » : température qui baisse régulièrement avec l'altitude (deux relevés → équation, température à une altitude donnée) ; cap d'un bateau sur une carte repérée (droite par deux positions : passe-t-il par la bouée ? équation) ; tarif de taxi lu par deux courses (prise en charge et prix au km, prix d'une course) (3 var., 3 erreurs prévues par case) — 2-314")],
  note="3 questions, toutes neuves : aucun problème de droite en contexte en 2de (ceux du ch. 8 sont des fonctions affines données par leur formule)."),
 dict(p=P1, g='Déterminer une équation de droite', r='équations de droites', t='Algorithmes',
  m=[('9a05a09f', 3)], ecrire=[],
  note="3 questions, l'exemple d'algorithme du BO (2-322) : valeurs renvoyées par equation(xA, yA, xB, yB), compléter la ligne de p, le cas xA == xB. À compléter : 9a05a09f v0."),
 dict(p=P1, g=None, r='Géométrie repérée', t='Bilan',
  m=[('7d6cf480', 1, [0, 1, 2, 3]), ('f381c646', 1), ('49df6491', 1), ('2540ca82', 1), ('36c21f21', 1), ('7d605742', 1, [0, 1]),
     ('7f308eb4', 1), ('7c0f1c1a', 1), ('f5585668', 1), ('8d4bd94d', 1), ('2cfae58d', 1),
     ('6e074f0e', 1, [0, 1, 2, 3]), ('e6552232', 1), ('d8a958ba', 1), ('1354f768', 1)],
  ecrire=[('C2', 1, ''), ('M1', 1, ''), ('C4', 1, ''), ('M2', 1, ''), ('M3', 1, ''), ('M4', 1, ''), ('P1', 1, '')],
  note="15 de l'existant + 7 neufs évaluables → 22. Rangé sous « Géométrie repérée », nœud commun lu en base à « vecteur directeur » et « équations de droites ». Sans la démonstration ni l'algorithme."),
 # ── Partie 2 : positions relatives ─────────────────────────────────────────────────────────
 dict(p=P2, g='Points alignés', r='colinéarité', t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Comment savoir si A, B, C sont alignés ? » : coordonnées → det(AB, AC) = 0 ; équation de (AB) connue → C vérifie-t-elle l'équation ? ; pentes → (AB) et (AC) ont-elles la même pente ? (elles ont A en commun) ; déterminant non nul → non alignés ; sur un dessin → seulement une conjecture (pièges : det calculé sur les points et non les vecteurs, pentes de (AB) et (CD), « presque aligné » sur la figure) (choix simple, 5 var.) — 2-317")],
  note="2 questions, sans calcul. Pas de Cours : le critère de colinéarité est au ch. 6 (« Déterminant et colinéarité · Cours »)."),
 dict(p=P2, g='Points alignés', r='colinéarité', t='Applications',
  m=[('7a3b209d', 2), ('6514d084', 2)], ecrire=[],
  note="4 questions : alignés ? et ordonnée qui aligne, par l'équation de (AB) (7a3b209d, neuf dans les séries) ; par le déterminant (6514d084, déjà au ch. 6 : sa maîtrise compte dans les deux). À compléter : 7a3b209d v1."),
 dict(p=P2, g='Points alignés', r='colinéarité', t='Algorithmes',
  m=[('6564c2bf', 3)], ecrire=[],
  note="3 questions, l'exemple d'algorithme du BO (2-321) : valeur de det, compléter la ligne du déterminant, valeur renvoyée. À compléter : 6564c2bf v0."),
 dict(p=P2, g='Droites parallèles ou sécantes', r='intersection de deux droites', t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Deux droites » : d et d' sont parallèles si et seulement si leurs vecteurs directeurs sont colinéaires (déterminant nul) ; non verticales : parallèles si et seulement si elles ont la même pente ; confondues = parallèles avec un point commun ; sinon sécantes, en un seul point dont les coordonnées vérifient les deux équations (y = m x + p = m' x + p') — 2-318"),
  ('C6', 2, "Vrai ou faux : « y = 3x + 1 et y = 3x − 4 sont parallèles » (vrai) ; « y = 2x + 5 et y = −2x + 5 sont parallèles » (faux) ; « deux droites de même ordonnée à l'origine sont confondues » (faux) ; « 2x − y + 1 = 0 et 4x − 2y + 7 = 0 sont parallèles » (vrai) ; « le point d'intersection de y = x + 1 et y = 2x se trouve en résolvant x + 1 = 2x » (vrai) (vrai/faux, 5 var.) — 2-318")],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Droites parallèles ou sécantes', r='intersection de deux droites', t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Que comparer, que résoudre ? » : deux équations réduites → comparer les pentes ; deux cartésiennes → déterminant des vecteurs directeurs (−b ; a) ; (AB) et (CD) → det(AB, CD) ; point d'intersection de deux réduites → résoudre mx + p = m'x + p', puis calculer y ; point lu sur un graphique à coordonnées non entières → le calculer par les équations (pièges : comparer les ordonnées à l'origine, s'arrêter à x, vecteur (a ; b)) (choix simple, 5 var.) — 2-319")],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Droites parallèles ou sécantes', r='intersection de deux droites', t='Applications',
  m=[('c23f5a94', 2), ('336451af', 1), ('f53ad892', 1, [1]), ('718b7183', 2), ('b04072b2', 2)], ecrire=[],
  note="8 questions : parallèles ou sécantes par les équations, m pour qu'elles soient parallèles (c23f5a94, 2-318) ; par les expressions de deux fonctions affines (336451af, six variations d'un même énoncé : une question) ; ordonnée de D pour (AB) // (CD) (f53ad892 v1, la v0 est au ch. 6) ; point d'intersection par le calcul (718b7183, 2-319) puis lu ou calculé sur un graphique (b04072b2). À compléter : c23f5a94 v2."),
 dict(p=P2, g='Droites parallèles ou sécantes', r='intersection de deux droites', t='Problèmes', m=[], ecrire=[
  ('P2', 3, "« Quand les droites se croisent » : deux tarifs (abonnement + prix unitaire) donnés par leurs droites : pour combien d'entrées coûtent-ils autant ? ; deux cyclistes partis à des heures différentes (distance = vitesse × temps) : où et quand se rejoignent-ils ? ; deux routes rectilignes sur un plan repéré, par deux points chacune : coordonnées du carrefour (3 var., 3 erreurs prévues par case) — 2-319")],
  note="3 questions, toutes neuves : aucun problème d'intersection en contexte publié (2a98fb0b, position relative par une inéquation, est au ch. 7)."),
 dict(p=P2, g=None, r='Géométrie', t='Bilan',
  m=[('7a3b209d', 1), ('6514d084', 1), ('c23f5a94', 1), ('336451af', 1), ('f53ad892', 1, [1]), ('718b7183', 1), ('b04072b2', 1)],
  ecrire=[('M5', 1, ''), ('C6', 1, ''), ('M6', 1, ''), ('P2', 1, '')],
  note="7 de l'existant + 4 neufs évaluables → 11. Nœud commun lu en base à « colinéarité » (sous Vecteurs) et « intersection de deux droites » (sous Géométrie repérée) : « Géométrie ». Sans l'algorithme."),
 dict(p=P2, g='Pour aller plus loin', r='Géométrie repérée', t='Problèmes',
  m=[('64f54fc1', 3), ('8009fb19', 3)], ecrire=[],
  note="6 questions, les deux approfondissements du BO, hors bilan : points équidistants d'un point et de l'axe des abscisses (64f54fc1, 2-323, de 1re spé et 2de) ; partie du plan décrite par des inégalités (8009fb19, 2-324). À compléter : 8009fb19 v0, v1."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["3"]) : modèles publiés de 3e.
PREPARATION = [
 dict(titre='Lire une droite (3e)', m=[('d4886570', 1), ('5f352295', 2), ('bd86ee42', 2), ('51a8db37', 1)],
  note="6 questions : carte « lire a et b sur la droite », vrai ou faux, la démarche de lecture, puis lire l'expression d'une fonction affine sur sa droite. Différente de la Préparation du ch. 8 (vocabulaire, image, tracer)."),
]
