# Découpage et composition des séries de « Calculer angles et longueurs dans tout triangle : le produit scalaire » (1re spé)
# m = (id8, quantité) ou (id8, quantité, [variations retenues]) ; « ecrire » = modèles à écrire (lettre du lot, ce qu'il
# demande, point) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2, P3 = 'Calculer un produit scalaire', 'Angles et longueurs', 'Lieux de points et problèmes'
EX, PR, AL, LP, PS = 'expressions du produit scalaire', 'propriétés', 'angles et longueurs', 'lieux de points', 'Produit scalaire'
S = [
 # ── Partie 1 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Projection et cosinus', r=EX, t='Cours', m=[('7bf472bc', 2), ('4f8c7b91', 1, [0])], ecrire=[
  "A1 · Carte : produit scalaire par la projection orthogonale (AB⃗·AC⃗ = AB × AH, signe selon le sens de AH⃗) et par le cosinus (u⃗·v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos(u⃗, v⃗)) — 1SPE-310",
  "A2 · Signe du produit scalaire : angle aigu → positif, obtus → négatif, droit → nul ; lu sur la position du projeté H (même sens que AB⃗ ou non) (choix, 3 var.) ×2 — 1SPE-412"],
  note="~6 questions : remplacer AC⃗ par son projeté (7bf472bc, 2 var.), u⃗·v⃗ = ‖u⃗‖‖v⃗‖cos (4f8c7b91 v0 ; v1, le cosinus, va au Cours d'Al-Kashi)."),
 dict(p=P1, g='Projection et cosinus', r=EX, t='Applications', m=[('e25be0a4', 2), ('b4a813ae', 2), ('9c7f7ef0', 3), ('ba8ae428', 2), ('f114cc04', 2)], ecrire=[],
  note="11 questions : par projection sur un quadrillage, sur une figure graduée, avec le pied de la hauteur ; par les normes et l'angle (angles remarquables), dans un parallélogramme. Rien à écrire."),
 dict(p=P1, g='Coordonnées en base orthonormée', r=EX, t='Cours', m=[('24ca7584', 2), ('8bc17308', 1, [2]), ('d43747e1', 1, [2])], ecrire=[
  "B1 · Carte : en base orthonormée, u⃗·v⃗ = xx' + yy', ‖u⃗‖ = √(x² + y²), x = u⃗·i⃗ et y = u⃗·j⃗ — 1SPE-313"],
  note="~5 questions : la formule et sa condition (base orthonormée), la norme, l'abscisse comme produit scalaire (les variations à choix seules)."),
 dict(p=P1, g='Coordonnées en base orthonormée', r=EX, t='Applications', m=[('fe407c88', 4), ('8bc17308', 2, [0, 1]), ('d43747e1', 2, [0, 1])], ecrire=[],
  note="8 questions : produit scalaire par les coordonnées (vecteurs, points, figure, bilinéarité), norme, coordonnées et produits scalaires avec i⃗, j⃗. Rien à écrire."),
 dict(p=P1, g='Bilinéarité et symétrie', r=PR, t='Cours', m=[('6ba40e95', 1, [2])], ecrire=[
  "C1 · Règles de calcul : (k u⃗)·v⃗ = k (u⃗·v⃗), u⃗·(v⃗ + w⃗) = u⃗·v⃗ + u⃗·w⃗, u⃗·u⃗ = ‖u⃗‖² ; pièges : (u⃗ + v⃗)·w⃗ = u⃗·w⃗ × v⃗·w⃗, (k u⃗)·(k v⃗) = k (u⃗·v⃗) (choix, 3 var.) ×2 — 1SPE-312",
  "C2 · Carte : symétrie, bilinéarité, carré scalaire — 1SPE-413"],
  note="~4 questions. Aucun Cours sur la bilinéarité aujourd'hui (6ba40e95 v2 : AB⃗·AC⃗ = AC⃗·AB⃗)."),
 dict(p=P1, g='Bilinéarité et symétrie', r=PR, t='Applications', m=[('d520539a', 3), ('6ba40e95', 2, [0, 1])], ecrire=[],
  note="5 questions : développer (a u⃗ + b v⃗)·(c u⃗ + d v⃗), Chasles dans un triangle, symétrie. Série courte : rien à ajouter."),
 dict(p=P1, g='Orthogonalité', r=PR, t='Cours', m=[('52a3ad9b', 2), ('9af16245', 2)], ecrire=[
  "D1 · Carte : u⃗ et v⃗ orthogonaux ⇔ u⃗·v⃗ = 0 ; en base orthonormée, xx' + yy' = 0 ; le vecteur nul est orthogonal à tout vecteur ; (AB) ⊥ (CD) ⇔ AB⃗·CD⃗ = 0 — 1SPE-311"],
  note="~5 questions : caractérisation, critère en base orthonormée, un vecteur orthogonal à u⃗(x ; y)."),
 dict(p=P1, g='Orthogonalité', r=PR, t='Méthodes', m=[], ecrire=[
  "D2 · Pour démontrer que (AB) et (CD) sont perpendiculaires, ou que ABC est rectangle en A : quel calcul ? (produit scalaire nul ; pièges : déterminant nul = colinéarité, AB = CD, Pythagore sans les longueurs) (choix, 3 var.) ×2 — 1SPE-318",
  "D3 · Démontrer que ABC est rectangle en A à partir des coordonnées : étapes à ranger (coordonnées de AB⃗ et AC⃗, produit scalaire, il est nul, conclure) — 1SPE-318"],
  note="Aucune Méthode aujourd'hui : ~3 questions."),
 dict(p=P1, g='Orthogonalité', r=PR, t='Applications', m=[('f2cc01fc', 4), ('2bfbf2fc', 4)], ecrire=[],
  note="8 questions : orthogonaux ou non (coordonnées, normes et angle, points, droites), trouver m pour l'orthogonalité ou un triangle rectangle. Rien à écrire."),
 dict(p=P1, g=None, r=PS, t='Bilan', m=[('7bf472bc', 1), ('4f8c7b91', 1, [0]), ('e25be0a4', 1), ('9c7f7ef0', 1), ('ba8ae428', 1), ('f114cc04', 1), ('24ca7584', 1), ('fe407c88', 1), ('8bc17308', 1), ('d43747e1', 1), ('d520539a', 1), ('6ba40e95', 1), ('52a3ad9b', 1), ('9af16245', 1), ('f2cc01fc', 1), ('2bfbf2fc', 1)], ecrire=[],
  note="16 de l'existant + 3 neufs à choix (A2, C1, D2) → ~19. Ni carte ni étapes à ranger."),
 # ── Partie 2 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Carré scalaire et normes', r=AL, t='Cours', m=[('1608d73f', 1, [0]), ('1ef71e63', 1, [0])], ecrire=[
  "E1 · Produit scalaire à partir des normes : u⃗·v⃗ = ½(‖u⃗ + v⃗‖² − ‖u⃗‖² − ‖v⃗‖²) = ½(‖u⃗‖² + ‖v⃗‖² − ‖u⃗ − v⃗‖²) ; dans un triangle, AB⃗·AC⃗ = ½(AB² + AC² − BC²) ; pièges de signe et du ½ (choix, 3 var.) ×2 — 1SPE-416",
  "E2 · Carte : ‖u⃗ + v⃗‖² et ‖u⃗ − v⃗‖² développés, produit scalaire à partir des normes — 1SPE-315"],
  note="~5 questions : les deux développements (variations à choix) et la formule des normes."),
 dict(p=P2, g='Carré scalaire et normes', r=AL, t='Applications', m=[('74363137', 3), ('1608d73f', 2, [1, 2]), ('1ef71e63', 2, [1, 2]), ('d787d8c0', 3), ('affe59f7', 1)], ecrire=[],
  note="11 questions : norme d'une somme ou d'une différence, retrouver ‖u⃗‖², produit scalaire à partir de trois normes ou des trois côtés d'un triangle. Un peu plus d'une dizaine : deux gestes inverses (des normes au produit, du produit aux normes)."),
 dict(p=P2, g='Choisir la méthode de calcul', r=EX, t='Méthodes', m=[], ecrire=[
  "F1 · On connaît … : quelle expression du produit scalaire utiliser ? (une figure avec un angle droit → projection ; des coordonnées → xx' + yy' ; deux normes et l'angle → cosinus ; les trois côtés → normes) (choix, 4 var.) ×4 — 1SPE-321"],
  note="Aucune Méthode aujourd'hui : ~4 questions. C'est la capacité du BO « calculer en choisissant une méthode adaptée »."),
 dict(p=P2, g='Choisir la méthode de calcul', r=EX, t='Applications', m=[('b73923a1', 5)], ecrire=[],
  note="5 questions : carré, triangle équilatéral, rectangle, losange : plusieurs produits scalaires par figure, chacun par sa méthode. Rien à écrire."),
 dict(p=P2, g="Al-Kashi et calcul d'angles", r=AL, t='Cours', m=[('71205949', 2), ('4f8c7b91', 1, [1])], ecrire=[
  "G1 · Carte : formule d'Al-Kashi (et Pythagore comme cas particulier), cos(u⃗, v⃗) = u⃗·v⃗ / (‖u⃗‖ × ‖v⃗‖) — 1SPE-316"],
  note="~4 questions : la formule, le cas du triangle rectangle, le cosinus de l'angle de deux vecteurs."),
 dict(p=P2, g="Al-Kashi et calcul d'angles", r=AL, t='Méthodes', m=[], ecrire=[
  "G2 · Dans un triangle, on connaît … : que peut-on calculer, et avec quoi ? (deux côtés et l'angle compris → le troisième côté, Al-Kashi ; les trois côtés → un angle, Al-Kashi ; les coordonnées des sommets → un angle, produit scalaire puis cosinus) (choix, 3 var.) ×2 — 1SPE-319",
  "G3 · Mesurer l'angle BAC à partir des coordonnées de A, B, C : étapes à ranger (AB⃗·AC⃗, AB et AC, cos BAC, la calculatrice donne l'angle) — 1SPE-319"],
  note="Aucune Méthode aujourd'hui : ~3 questions."),
 dict(p=P2, g="Al-Kashi et calcul d'angles", r=AL, t='Applications', m=[('f7c15433', 3), ('721324f9', 3), ('bf5dadf6', 4), ('18ff9913', 1)], ecrire=[],
  note="11 questions : un angle ou une longueur par Al-Kashi (valeur exacte, arrondi, randonneurs), l'angle de deux vecteurs (coordonnées, figure), l'aire d'un triangle par le projeté. Rien à écrire."),
 dict(p=P2, g="Al-Kashi et calcul d'angles", r=AL, t='Démonstrations', m=[('e8011f4e', 4)], ecrire=[],
  note="4 questions : la démonstration d'Al-Kashi du BO (322), entière. Hors bilan. Rien à écrire."),
 dict(p=P2, g=None, r=PS, t='Bilan', m=[('1608d73f', 1), ('1ef71e63', 1), ('74363137', 1), ('d787d8c0', 1), ('b73923a1', 1), ('71205949', 1), ('f7c15433', 1), ('721324f9', 1), ('bf5dadf6', 1), ('18ff9913', 1)], ecrire=[],
  note="10 de l'existant + 3 neufs à choix (E1, F1, G2) → ~13. Sans la démonstration d'Al-Kashi."),
 # ── Partie 3 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=None, r=LP, t='Cours', titre='Lieux de points', m=[], ecrire=[
  "H1 · Avec I milieu de [AB] : MA⃗·MB⃗ = MI² − IA² ; MA⃗·MB⃗ = 0 ⇔ M est sur le cercle de diamètre [AB] (angle AMB droit, ou M = A, M = B) ; pièges : MI² + IA², cercle de rayon AB (choix, 3 var.) ×2 — 1SPE-317",
  "H2 · Carte : transformation de MA⃗·MB⃗, cercle de diamètre [AB] — 1SPE-317"],
  note="Aucun Cours aujourd'hui : ~3 questions."),
 dict(p=P3, g=None, r=LP, t='Applications', titre='Lieux de points', m=[('044a3ae3', 3), ('a6f0ca3f', 3)], ecrire=[],
  note="6 questions : centre et rayon du cercle de diamètre [AB] (coordonnées), ensemble des points M tels que MA⃗·MB⃗ = k. Série courte : rien à ajouter."),
 dict(p=P3, g=None, r=LP, t='Démonstrations', titre='Lieux de points', m=[('dbdf02be', 4)], ecrire=[],
  note="4 questions : la démonstration du BO (323), entière. Hors bilan."),
 dict(p=P3, g='Problèmes géométriques', r=PS, t='Problèmes', m=[('6058963e', 6), ('ed2c1c0b', 1)], ecrire=[
  "J1 · Travail d'une force : W = F⃗·AB⃗ = F × AB × cos θ (chariot tiré par une corde, θ donné ; force et déplacement en coordonnées) (case, 3 var.) — 1SPE-436",
  "J2 · Charpente : un toit triangulaire de dimensions données, angle au faîtage par Al-Kashi, arrondi au degré (case, 2 var.) — 1SPE-436"],
  note="~9 questions : démonstrations guidées dans un carré, un rectangle (perpendicularité des droites DI et AJ, diagonales), droite d'Euler dans un repère ; plus deux problèmes en contexte."),
 dict(p=P3, g='Pour aller plus loin', r=PS, t='Problèmes', m=[('4664114e', 3), ('d33f98d5', 4), ('d4db2207', 4)], ecrire=[],
  note="11 questions : les trois approfondissements du BO (loi des sinus, hauteurs concourantes, médianes et centre de gravité). En fin de partie, hors bilan. Rien à écrire."),
 dict(p=P3, g=None, r=PS, t='Bilan', m=[('044a3ae3', 1), ('a6f0ca3f', 1), ('6058963e', 2, [2, 3])], ecrire=[],
  note="4 de l'existant + 3 neufs (H1, J1, J2) → ~7. Court, comme la partie ; sans démonstration ni approfondissement."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["2", "3", "4"]).
PREPARATION = [
 dict(titre='Vecteurs et distances dans un repère orthonormé', m=[('5a97d95a', 2, [0, 2]), ('cf08f061', 2), ('576e8aed', 2, [0, 1]), ('09007e44', 1)],
  note="7 questions de 2de : coordonnées de AB⃗, norme d'un vecteur, distance entre deux points, base orthonormée ou non."),
 dict(titre='Cosinus et Pythagore dans un triangle rectangle', m=[('dbd5debf', 2), ('57c73be1', 2), ('22d947f4', 2)],
  note="6 questions : écrire cos, sin, tan d'un angle et calculer une longueur ou un angle (3e) ; Pythagore (4e), cas particulier d'Al-Kashi. Titre distinct de la Préparation de la trigonométrie, déjà en prod."),
]

ECARTES = {
 '31177044': "aire ½ab sin C (2de) : utile, mais le chapitre fait l'aire par le projeté (18ff9913) ; la loi des sinus est en « Pour aller plus loin »",
}

QUESTIONS = [
 "1. Trois parties (Calculer un produit scalaire · Angles et longueurs · Lieux de points et problèmes), ou deux, la troisième fondue dans la deuxième (bilan coupé en Bilan 1 et Bilan 2) ? Recommandation : trois, chacune avec son bilan (le 3e est court, ~7 q.).",
 "2. « Choisir la méthode de calcul » (capacité 321) en groupe à part, au début de la partie 2, une fois les quatre expressions vues (dont celle par les normes) ? Recommandation : oui.",
 "3. Problèmes en contexte : J1 travail d'une force (le BO rattache le produit scalaire au travail en physique), J2 angle d'une charpente par Al-Kashi ? Recommandation : les deux.",
 "4. « Pour aller plus loin » : la démonstration des médianes (d4db2207, modèle 2de et 1re spé, rangé sous Vecteurs) avec la loi des sinus et les hauteurs ; notion de la série = Produit scalaire ? Recommandation : oui.",
 "5. Préparation : deux séries de 2de, 3e et 4e (niveauxPreparation [\"2\", \"3\", \"4\"]) ? Les valeurs exactes de cos 30°, 45°, 60° viennent du chapitre de trigonométrie (même année) : pas en Préparation.",
]
