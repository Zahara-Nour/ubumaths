# Découpage et composition des séries de « Décrire un déplacement : les vecteurs » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2 = 'Vecteurs et opérations', 'Vecteurs dans un repère'
S = [
 # ── Partie 1 : sans repère ────────────────────────────────────────────────────────────────
 dict(p=P1, g='Égalité de vecteurs et milieu', r='égalité de vecteurs', t='Cours',
  m=[('2228d79e', 2), ('37a1b7ab', 2, [0, 3])], ecrire=[
  "C1 Carte « Égalité de vecteurs » : le vecteur AB→ = déplacement de A vers B (direction, sens, longueur) ; u→ = v→ ⇔ même direction, même sens, même longueur ; AB→ = DC→ ⇔ ABCD parallélogramme (éventuellement aplati) ; vecteur nul AA→ = 0→ ; I milieu de [AB] ⇔ AI→ = IB→ — 2-287",
  "C2 Vrai ou faux : « AB→ = BA→ » (faux) ; « deux vecteurs de même longueur sont égaux » (faux) ; « si AB→ = DC→, ABCD est un parallélogramme » (vrai, éventuellement aplati) ; « AB→ = 0→ ⇔ A = B » (vrai) ; « I milieu de [AB] ⇔ AI→ = BI→ » (faux) (vrai/faux, 5 var.) ×2 — 2-288"],
  note="7 questions : la carte, deux vrai/faux, le vecteur nul (2228d79e, choix) et « I milieu de [AB] si et seulement si… », « IA→ + IB→ = ? » (37a1b7ab v0, v3, choix)."),
 dict(p=P1, g='Égalité de vecteurs et milieu', r='égalité de vecteurs', t='Applications',
  m=[('ac50c946', 2), ('7d07b0c2', 2), ('37a1b7ab', 2, [1, 2])], ecrire=[],
  note="6 questions : reconnaître un vecteur égal sur un quadrillage, dans un parallélogramme ; placer l'extrémité d'un représentant ; milieu et vecteurs sur la figure. 37a1b7ab v1, v2 à compléter."),
 dict(p=P1, g='Somme de vecteurs', r='somme et relation de Chasles', t='Cours', m=[], ecrire=[
  "C3 Carte « Somme de vecteurs » : u→ + v→ = enchaîner les deux déplacements ; relation de Chasles AB→ + BC→ = AC→ ; règle du parallélogramme AB→ + AD→ = AC→ (ABCD parallélogramme) ; opposé −AB→ = BA→ ; u→ − v→ = u→ + (−v→) — 2-297",
  "C4 Vrai ou faux : « AB→ + BC→ = AC→ » (vrai) ; « AB→ + AC→ = BC→ » (faux) ; « ‖u→ + v→‖ = ‖u→‖ + ‖v→‖ toujours » (faux) ; « ABCD parallélogramme : AB→ + AD→ = AC→ » (vrai) ; « AB→ − AC→ = CB→ » (vrai) (vrai/faux, 5 var.) ×2 — 2-297"],
  note="3 questions, toutes neuves : aucun Cours de somme publié (2de ni 3e)."),
 dict(p=P1, g='Somme de vecteurs', r='somme et relation de Chasles', t='Applications',
  m=[('51192dc4', 3), ('d157dfb2', 2)], ecrire=[],
  note="5 questions : tracer u→ + v→ à partir de représentants de même origine (2-297, geste de tracé) ; simplifier par la relation de Chasles (3e, d157dfb2 : le BO dit Chasles « abordée en troisième », il sert à tout le calcul vectoriel de 2de)."),
 dict(p=P1, g='Produit par un réel et colinéarité', r='Vecteurs', t='Cours',
  m=[('da5554a9', 1, [1])], ecrire=[
  "C5 Carte « Produit par un réel, colinéarité » : k·u→ a la direction de u→, le même sens si k > 0, le sens contraire si k < 0, une longueur |k| fois celle de u→ ; u→ et v→ colinéaires ⇔ v→ = k·u→ (u→ ≠ 0→) ; 0→ est colinéaire à tout vecteur ; tout vecteur s'écrit x·i→ + y·j→ avec i→, j→ non colinéaires — 2-289, 2-290, 2-291",
  "C6 Vrai ou faux : « −2u→ a le sens de u→ » (faux) ; « ‖3u→‖ = 3‖u→‖ » (vrai) ; « deux vecteurs colinéaires sont égaux » (faux) ; « 0→ est colinéaire à tout vecteur » (vrai) ; « si v→ = −u→, u→ et v→ sont colinéaires » (vrai) (vrai/faux, 5 var.) ×2 — 2-290"],
  note="4 questions : la carte, deux vrai/faux, « u→ = k v→ : colinéaires de même sens ? » (da5554a9 v1, choix)."),
 dict(p=P1, g='Produit par un réel et colinéarité', r='Vecteurs', t='Applications',
  m=[('8d099a87', 2), ('da5554a9', 2, [0, 2]), ('1422eeb1', 1)], ecrire=[],
  note="5 questions : reconnaître k·u→ et un vecteur colinéaire sur quadrillage, trouver k ; écrire w→ = a·i→ + b·j→ (2-291). 8d099a87 v1 et 1422eeb1 à compléter. Rangé sous « Vecteurs » : produit, colinéarité et combinaison linéaire sont trois sous-notions."),
 dict(p=P1, g=None, r='Vecteurs', t='Bilan',
  m=[('2228d79e', 1), ('37a1b7ab', 2), ('ac50c946', 1), ('7d07b0c2', 1), ('51192dc4', 1), ('d157dfb2', 1), ('8d099a87', 1), ('da5554a9', 2), ('1422eeb1', 1)], ecrire=[],
  note="11 de l'existant + 3 neufs évaluables (vrai/faux C2, C4, C6) → 14. Rangé sous « Vecteurs », nœud commun aux trois groupes."),
 dict(p=P1, g='Pour aller plus loin', r='Vecteurs', t='Problèmes',
  m=[('6bd8366f', 3), ('d4db2207', 2, [0, 1, 2])], ecrire=[],
  note="Approfondissements du BO, hors bilan, 5 questions : barycentre de deux ou trois points (2-305) ; l'isobarycentre est sur les médianes (2-309, sans le « ranger les étapes » v3). 6bd8366f v0 à v2 et d4db2207 v0, v2 à compléter."),
 # ── Partie 2 : dans un repère ────────────────────────────────────────────────────────────
 dict(p=P2, g="Base et coordonnées d'un vecteur", r='coordonnées', t='Cours',
  m=[('09007e44', 2)], ecrire=[
  "C7 Carte « Base et coordonnées » : base orthonormée (i→ ⊥ j→, ‖i→‖ = ‖j→‖ = 1) ; u→ = x·i→ + y·j→ ⇔ u→(x ; y) ; lire : x = déplacement horizontal, y = vertical ; vecteur position OM→ (x ; y) ⇔ M(x ; y) — 2-292, 2-434",
  "C8 Vrai ou faux : « u→ = 3i→ − j→ a pour coordonnées (3 ; −1) » (vrai) ; « u→ = 2j→ a pour coordonnées (2 ; 0) » (faux) ; « deux vecteurs égaux ont les mêmes coordonnées » (vrai) ; « les coordonnées de u→ dépendent de l'origine du représentant » (faux) ; « une base orthogonale est toujours orthonormée » (faux) (vrai/faux, 5 var.) ×2 — 2-434"],
  note="5 questions : la carte, deux vrai/faux, base orthonormée ou non (09007e44, choix)."),
 dict(p=P2, g="Base et coordonnées d'un vecteur", r='coordonnées', t='Applications',
  m=[('583398f7', 3), ('22e8272e', 2), ('dd286c93', 3)], ecrire=[],
  note="8 questions : coordonnées depuis x·i→ + y·j→ et l'inverse ; lire les coordonnées sur un repère ; tracer un représentant (geste de tracé). 583398f7 et 22e8272e à compléter."),
 dict(p=P2, g='Calculer avec des coordonnées', r='Vecteurs', t='Cours', m=[], ecrire=[
  "C9 Carte « Calculer avec des coordonnées » : AB→ (x_B − x_A ; y_B − y_A) ; u→ + v→ (x + x' ; y + y') ; k·u→ (kx ; ky) ; u→ = v→ ⇔ mêmes coordonnées ; en base orthonormée ‖u→‖ = √(x² + y²) — 2-294, 2-300, 2-436, 2-293",
  "C10 Vrai ou faux : « AB→ (x_A − x_B ; y_A − y_B) » (faux) ; « 3u→ a pour coordonnées (3x ; 3y) » (vrai) ; « ‖u→‖ = x + y » (faux) ; « ‖u→‖ = √(x² + y²) dans n'importe quelle base » (faux) ; « u→(2 ; −1) + v→(−2 ; 1) = 0→ » (vrai) (vrai/faux, 5 var.) ×2 — 2-294"],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Calculer avec des coordonnées', r='Vecteurs', t='Méthodes', m=[], ecrire=[
  "M1 « Quel calcul ? » : on connaît A et B, on cherche AB→ → x_B − x_A ; on connaît A et AB→, on cherche B → x_A + x ; image de A par la translation de vecteur u→ → A + u→ ; D tel que ABCD parallélogramme → AB→ = DC→ donc D = C − AB→ ; longueur d'un vecteur → √(x² + y²) (pièges : x_A − x_B, B = A − u→, AB→ = CD→, x + y) (choix simple, 5 var.) ×3 — 2-294"],
  note="3 questions, sans calcul : choisir la formule."),
 dict(p=P2, g='Calculer avec des coordonnées', r='Vecteurs', t='Applications',
  m=[('5a97d95a', 3), ('b9f06686', 3), ('f26e24b9', 2), ('cf08f061', 2)], ecrire=[],
  note="10 questions : AB→, point d'arrivée, translation (2-294) ; somme, différence, au + bv→ (2-300) ; k·u→, trouver k (2-436) ; norme (2-293). À compléter : 5a97d95a v0 à v2, b9f06686 v0 à v3, f26e24b9 v0 à v2, cf08f061 v0 à v3. Rangé sous « Vecteurs » : coordonnées et norme sont deux sous-notions."),
 dict(p=P2, g='Distance et milieu', r='milieu et distance', t='Cours', m=[], ecrire=[
  "C11 Carte « Distance et milieu » : repère orthonormé : AB = ‖AB→‖ = √((x_B − x_A)² + (y_B − y_A)²) ; milieu I de [AB] : (x_A + x_B)/2, (y_A + y_B)/2 ; diagonales d'un parallélogramme : même milieu ; un repère non orthonormé ne donne pas les distances — 2-301, 2-302",
  "C12 Vrai ou faux : « AB = √((x_B − x_A)² + (y_B − y_A)²) dans un repère orthonormé » (vrai) ; « AB = (x_B − x_A) + (y_B − y_A) » (faux) ; « le milieu de [AB] a pour coordonnées ((x_B − x_A)/2 ; …) » (faux) ; « ABCD est un parallélogramme ⇔ [AC] et [BD] ont le même milieu » (vrai) ; « AB = BA » (vrai) (vrai/faux, 5 var.) ×2 — 2-301"],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Distance et milieu', r='milieu et distance', t='Applications',
  m=[('576e8aed', 2, [0, 1]), ('59f818c4', 3), ('11bce2bf', 1, [5])], ecrire=[],
  note="6 questions : distance (valeur exacte), milieu, l'extrémité connaissant le milieu, centre d'un parallélogramme (2-301, 2-302) ; périmètre d'un quadrilatère en cm et mm (11bce2bf v5, automatisme 2-401 relié au chapitre)."),
 dict(p=P2, g='Distance et milieu', r='milieu et distance', t='Problèmes',
  m=[('576e8aed', 2, [2, 3, 4])], ecrire=[],
  note="2 questions : triangle rectangle ou non (réciproque de Pythagore), point sur un cercle (même distance au centre)."),
 dict(p=P2, g='Déterminant et colinéarité', r='colinéarité', t='Cours', m=[], ecrire=[
  "C13 Carte « Déterminant et colinéarité » : base orthonormée : det(u→, v→) = xy' − x'y ; u→ et v→ colinéaires ⇔ det(u→, v→) = 0 ⇔ coordonnées proportionnelles ; A, B, C alignés ⇔ AB→ et AC→ colinéaires ; (AB) ∥ (CD) ⇔ AB→ et CD→ colinéaires — 2-295, 2-435",
  "C14 Vrai ou faux : « det(u→, v→) = xy' + x'y » (faux) ; « det(u→, v→) = 0 ⇔ u→ et v→ colinéaires » (vrai) ; « det(AB→, AC→) = 0 ⇔ A, B, C alignés » (vrai) ; « det(u→, v→) = det(v→, u→) » (faux, c'est l'opposé) ; « u→(2 ; 3) et v→(4 ; 6) sont colinéaires » (vrai) (vrai/faux, 5 var.) ×2 — 2-435"],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Déterminant et colinéarité', r='colinéarité', t='Applications',
  m=[('930711ec', 3), ('84227334', 2), ('6514d084', 2), ('f53ad892', 2)], ecrire=[],
  note="9 questions : calculer un déterminant (entiers, fraction, det(AB→, AC→)) ; colinéaires ? trouver m (2-435) ; trois points alignés ? trouver x (2-303) ; deux droites parallèles ? (2-437). À compléter : 930711ec v0 à v2, 84227334 v1, 6514d084 v1, f53ad892 v1."),
 dict(p=P2, g='Déterminant et colinéarité', r='colinéarité', t='Démonstrations',
  m=[('835b0d8b', 4), ('bd2b748e', 4)], ecrire=[],
  note="8 questions : les deux démonstrations du BO (nullité du déterminant, proportionnalité des coordonnées), chacune en 4 étapes (dont « ranger les étapes »). À compléter : 835b0d8b v0, v1, bd2b748e v0, v2."),
 dict(p=P2, g='Problèmes de géométrie', r='Vecteurs', t='Méthodes', m=[], ecrire=[
  "M2 « Quelle méthode ? » : montrer que A, B, C sont alignés → det(AB→, AC→) = 0 ; que ABCD est un parallélogramme → AB→ = DC→ (ou même milieu des diagonales) ; qu'un triangle est rectangle → les trois longueurs et Pythagore ; qu'il est isocèle → deux longueurs ; que (AB) ∥ (CD) → det(AB→, CD→) = 0 ; sans repère, I milieu → AI→ = IB→ et la relation de Chasles (pièges : longueurs pour l'alignement, AB→ = CD→ pour ABCD, colinéarité pour l'angle droit) (choix simple, 6 var.) ×3 — 2-493"],
  note="3 questions, sans calcul : choisir l'outil (vecteurs, coordonnées, longueurs) selon ce qu'on veut démontrer. 2-493 n'a encore aucun modèle publié."),
 dict(p=P2, g='Problèmes de géométrie', r='Vecteurs', t='Problèmes',
  m=[('67c491ca', 3), ('9bc52d3e', 2, [0, 3]), ('f60d5079', 3)], ecrire=[],
  note="8 questions : parallélogramme, trapèze ou ni l'un ni l'autre ; quatrième sommet d'un parallélogramme (et la chasse au trésor) ; nature d'un triangle ou d'un parallélogramme (2-494). Tous ont leurs erreurs prévues."),
 dict(p=P2, g=None, r='Géométrie', t='Bilan',
  m=[('09007e44', 1), ('583398f7', 1), ('22e8272e', 1), ('dd286c93', 1), ('5a97d95a', 2), ('b9f06686', 2), ('f26e24b9', 1), ('cf08f061', 1),
     ('576e8aed', 1, [0, 1]), ('59f818c4', 1), ('930711ec', 1), ('84227334', 1), ('6514d084', 1), ('f53ad892', 1), ('9bc52d3e', 1, [0, 3]), ('f60d5079', 1)], ecrire=[],
  note="18 de l'existant + 6 neufs évaluables (C8, C10, M1, C12, C14, M2) → 24. Aucune démonstration (835b0d8b, bd2b748e écartés). Nœud commun lu en base : « Géométrie » (branche), les groupes étant sous « Vecteurs » et « Géométrie repérée »."),
 dict(p=P2, g='Pour aller plus loin', r='Géométrie', t='Problèmes',
  m=[('574142b3', 2, [0, 1, 2]), ('b1b7bfc1', 2), ('13908afe', 2), ('31177044', 2)], ecrire=[],
  note="Approfondissements du BO, hors bilan, 8 questions : formule des coordonnées du milieu (2-306), hauteurs concourantes (2-307), médiatrices et cercle circonscrit (2-310), aire ½ab sin C (2-308). À compléter : 574142b3 v1, v2, b1b7bfc1 v1, 31177044 v2. Rangement : pas de nœud commun (aire sous « Grandeurs et mesures ») → « Géométrie »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["3"]) : modèles publiés de 3e.
PREPARATION = [
 dict(titre='Vecteurs et translations (3e)', m=[('435230fc', 1), ('5acd7521', 1), ('ff3bd841', 3), ('787cc937', 3)],
  note="6 questions : vecteur égal, opposé, nul (ff3bd841) ; enchaîner deux translations, vecteur somme sur quadrillage (787cc937). Ouverte par 2 cartes de Cours de 3e (435230fc, 5acd7521, chantier series-3e-vecteurs, validé par David le 2026-12-15)."),
]

QUESTIONS = [
 "Emprunter un modèle de 3e en Applications (d157dfb2, « Relation de Chasles », groupe Somme de vecteurs, et au bilan de la partie 1), niveauxAcceptes: [\"3\"] ? Recommandation : oui.",
 "Bilan de la partie 2 sous « Géométrie » (branche) : c'est le nœud commun lu en base (Vecteurs et Géométrie repérée). Recommandation : oui ; sinon « Vecteurs » (4 groupes sur 5).",
 "« Pour aller plus loin » de la partie 2 sous « Géométrie » : ses quatre modèles sont sous Géométrie repérée, Figures planes et Aires (Grandeurs et mesures), sans nœud commun. Recommandation : oui.",
 "Préparation : une série de 3e, niveauxPreparation: [\"3\"] ? Recommandation : oui.",
]
