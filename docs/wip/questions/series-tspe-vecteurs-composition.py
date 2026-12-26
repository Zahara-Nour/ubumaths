# Découpage et composition des séries de « Se repérer et se déplacer dans l'espace : les vecteurs » (Tle spé)
# m = (id8, quantité) ou (id8, quantité, [variations retenues]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
# Aucun titre de groupe ne reprend une série déjà en prod (« Combinaisons » existe au Dénombrement : on écrit
# « Combinaisons linéaires »).
P1, P2 = 'Vecteurs, droites et plans', 'Bases, repères et positions relatives'
S = [
 # ── Partie 1 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Combinaisons linéaires', r="vecteurs de l'espace", t='Cours', m=[], ecrire=[
  "Carte : vecteur de l'espace (comme dans le plan : direction, sens, norme), translation de vecteur u⃗, relation de Chasles, combinaison linéaire a·u⃗ + b·v⃗ + c·w⃗ — TSPE-326",
  "Choix sur les combinaisons linéaires et les translations : ABDC parallélogramme ⇔ AB⃗ = CD⃗ ; la translation de u⃗ puis celle de v⃗ = la translation de u⃗ + v⃗ ; « 2u⃗ − v⃗ est une combinaison linéaire de u⃗ et v⃗ » ; pièges : AB⃗ = DC⃗ / ordre des sommets, u⃗ − v⃗ (3 var.) ×2 — TSPE-327"],
  note="~3 questions. TSPE-326 et 327 (connaissances) n'ont aucun modèle publié."),
 dict(p=P1, g='Combinaisons linéaires', r="vecteurs de l'espace", t='Applications', m=[('7ce9936b', 5), ('d7a361ca', 3)], ecrire=[],
  note="8 questions : représenter une combinaison linéaire sur un cube, un pavé, un tétraèdre (5 var.) ; exprimer un vecteur à l'aide des arêtes (3 var., TSPE-335, rangé sous « coplanarité et décomposition » mais c'est ici qu'on s'en sert). Rien à écrire."),
 dict(p=P1, g='Droites et colinéarité', r='colinéarité et alignement', t='Cours', m=[('d3ae0ac1', 2)], ecrire=[
  "Carte : vecteur directeur d'une droite (tout vecteur non nul colinéaire en est un), droite = un point + un vecteur directeur, u⃗ et v⃗ colinéaires ⇔ v⃗ = k·u⃗, A, B, C alignés ⇔ AB⃗ et AC⃗ colinéaires — TSPE-329",
  "Vrai ou faux : une droite a un seul vecteur directeur (faux) ; 3u⃗ dirige la même droite que u⃗ (vrai) ; deux droites parallèles ont des vecteurs directeurs colinéaires (vrai) ; le vecteur nul est colinéaire à tout vecteur (vrai) (4 var.) ×2 — TSPE-550"],
  note="~5 questions. d3ae0ac1 (la droite est l'ensemble des M tels que AM⃗ = t·u⃗ ; ce qui détermine une droite) est une question de cours."),
 dict(p=P1, g='Droites et colinéarité', r='colinéarité et alignement', t='Applications', m=[('affceacd', 3), ('40ddef82', 1)], ecrire=[
  "Sur le cube ou le pavé : quel vecteur dirige la droite (…) ? (choix sur la figure, pièges : vecteur d'une droite parallèle à un autre plan, vecteur orthogonal) (3 var.) ×2 — TSPE-328"],
  note="~6 questions : coefficient de colinéarité, paramètre pour la colinéarité, point aligné (3 var.) ; trois points alignés ? (1 var.) ; plus le neuf (TSPE-328 n'a aucun modèle)."),
 dict(p=P1, g='Plans et coplanarité', r='coplanarité et décomposition', t='Cours', m=[('66685cd0', 2)], ecrire=[
  "Carte : plan = un point + deux vecteurs non colinéaires (AM⃗ = s·u⃗ + t·v⃗), direction d'un plan, plans parallèles = même direction, u⃗, v⃗, w⃗ coplanaires ⇔ w⃗ = a·u⃗ + b·v⃗ (u⃗, v⃗ non colinéaires) — TSPE-331",
  "Choix sur la direction et la coplanarité : deux plans parallèles ont la même direction ; trois points définissent toujours un plan (faux s'ils sont alignés) ; quatre points d'une même face sont coplanaires ; w⃗ = 2u⃗ − v⃗ ⇒ coplanaires (4 var.) ×2 — TSPE-330"],
  note="~5 questions. 66685cd0 (le plan par A dirigé par u⃗, v⃗ ; ce qui détermine un plan) est une question de cours."),
 dict(p=P1, g='Plans et coplanarité', r='coplanarité et décomposition', t='Applications', m=[('ac94a453', 3), ('a45a315b', 1, [0])], ecrire=[
  "Sur le cube : les vecteurs u⃗, v⃗, w⃗ (arêtes, diagonales de faces) sont-ils coplanaires ? (choix oui / non, avec la raison) (3 var.) ×2 — TSPE-330"],
  note="~6 questions : décomposer w⃗ sur u⃗ et v⃗, D dans le plan (ABC), points du plan (3 var.) ; quatre points coplanaires sur le cube (a45a315b, variation 0 seule : la 1, droite parallèle à un plan, va en partie 2)."),
 dict(p=P1, g='Alignement et coplanarité', r='Espace', t='Méthodes', m=[], ecrire=[
  "Quelle démarche ? montrer que A, B, C sont alignés (AB⃗ et AC⃗ colinéaires) ; que D est dans le plan (ABC) (AD⃗ = a·AB⃗ + b·AC⃗) ; que (d) est parallèle au plan P (vecteur directeur combinaison de deux vecteurs de P) ; que quatre points sont coplanaires (choix simple, 4 var.) ×3 — TSPE-339",
  "Montrer que D appartient au plan (ABC) avec des coordonnées : ranger les étapes (AB⃗, AC⃗, AD⃗ ; poser le système sur deux coordonnées ; résoudre ; vérifier la troisième ; conclure) (étapes à ranger, 2 var.) ×2 — TSPE-339"],
  note="~5 questions, la seule série de Méthodes de la partie : choisir la démarche sans faire le calcul. Aucune Méthode aujourd'hui."),
 dict(p=P1, g=None, r='Espace', t='Bilan', m=[('7ce9936b', 1), ('d7a361ca', 1), ('d3ae0ac1', 1), ('affceacd', 1), ('40ddef82', 1), ('66685cd0', 1), ('ac94a453', 1), ('a45a315b', 1, [0])], ecrire=[],
  note="8 de l'existant + les 7 neufs évaluables de la partie (sans les cartes) → ~15. Ni démonstration, ni programme."),
 dict(p=P1, g='Pour aller plus loin', r='combinaison linéaire', t='Problèmes', m=[('77581bce', 3), ('27203b17', 3), ('e50f68d0', 3)], ecrire=[],
  note="9 questions, hors bilan : barycentres de trois ou quatre points, associativité (bimédianes d'un tétraèdre), fonction vectorielle de Leibniz — les approfondissements du BO (TSPE-340, 554, 341). Rangés sous « Vecteurs > combinaison linéaire » (branche des vecteurs du plan) : voir la question 2."),
 # ── Partie 2 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Bases et décomposition', r='coplanarité et décomposition', t='Cours', m=[], ecrire=[
  "Carte : base d'un plan (deux vecteurs non colinéaires), base de l'espace (trois vecteurs non coplanaires), décomposition unique w⃗ = x·i⃗ + y·j⃗ + z·k⃗ — TSPE-333",
  "Vrai ou faux : trois vecteurs deux à deux non colinéaires forment une base (faux) ; trois vecteurs dont l'un est nul ne forment pas une base (vrai) ; la décomposition sur une base est unique (vrai) (3 var.) ×2 — TSPE-553"],
  note="~3 questions. Aucun modèle de cours aujourd'hui sur les bases."),
 dict(p=P2, g='Bases et décomposition', r='coplanarité et décomposition', t='Applications', m=[('4c19f2cb', 3), ('f9df1cd9', 3), ('63669e60', 3)], ecrire=[],
  note="9 questions : deux vecteurs, base d'un plan ? trois vecteurs, base de l'espace ? lire la décomposition d'un vecteur dans une base sur le cube (3 var. chacun). Rien à écrire."),
 dict(p=P2, g='Repères et coordonnées', r='coordonnées', t='Cours', m=[], ecrire=[
  "Carte : repère (O ; i⃗, j⃗, k⃗), coordonnées d'un point (OM⃗ = x·i⃗ + y·j⃗ + z·k⃗), d'un vecteur, de AB⃗ (x_B − x_A, …), du milieu — TSPE-332",
  "Choix : coordonnées de AB⃗ (B − A et non A − B), du milieu (moyenne, pas demi-différence), de A + u⃗ (image par la translation) (3 var.) ×2 — TSPE-332"],
  note="~3 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P2, g='Repères et coordonnées', r='coordonnées', t='Applications', m=[('d2ad4df0', 4), ('d6938108', 6), ('158e5e1a', 2)], ecrire=[],
  note="12 questions, un peu plus que la dizaine : coordonnées d'un sommet, d'un centre de face, d'un milieu dans un repère du cube (4 var.) ; AB⃗, combinaison, milieu, image, parallélogramme, AM⃗ = a·AB⃗ + b·AC⃗ (6 var.) ; translations (2 var., TSPE-549, rangé sous « vecteurs de l'espace » mais tout en coordonnées). Chaque variation est un geste différent : je garderais tout."),
 dict(p=P2, g='Positions relatives', r='positions relatives et intersections', t='Cours', m=[], ecrire=[
  "Carte : deux droites (coplanaires : sécantes ou parallèles ; non coplanaires), une droite et un plan (sécants, parallèles, contenue), deux plans (sécants selon une droite, parallèles) — TSPE-336",
  "Vrai ou faux : deux droites sans point commun sont parallèles (faux : non coplanaires) ; une droite et un plan sans point commun sont parallèles (vrai) ; deux plans distincts non parallèles se coupent selon une droite (vrai) ; deux droites parallèles à un même plan sont parallèles (faux) (4 var.) ×2 — TSPE-552"],
  note="~3 questions."),
 dict(p=P2, g='Positions relatives', r='positions relatives et intersections', t='Méthodes', m=[], ecrire=[
  "Quelle démarche ? (d) parallèle au plan P (une droite de P parallèle à (d)) ; deux plans parallèles (deux droites sécantes de l'un parallèles à l'autre) ; deux droites non coplanaires (supposer un plan commun et trouver une contradiction) ; intersection de deux plans (deux points communs) (choix simple, 4 var.) ×3 — TSPE-551"],
  note="~3 questions. Choisir la démarche, sans la mener."),
 dict(p=P2, g='Positions relatives', r='positions relatives et intersections', t='Applications', m=[('d6d9d5f7', 3), ('f61cd451', 3), ('14a02a32', 3), ('a45a315b', 1, [1])], ecrire=[],
  note="10 questions sur le cube et le pavé : deux droites, une droite et un plan, deux plans (3 var. chacun) ; droite parallèle à un plan (a45a315b, variation 1). Rien à écrire."),
 dict(p=P2, g="Configurations de l'espace", r='Espace', t='Problèmes', m=[], ecrire=[
  "Tétraèdre ABCD, I et J milieux de [AB] et [AC] : (IJ) est-elle parallèle au plan (BCD) ? cases (IJ⃗ = ½ BC⃗) puis choix de la conclusion (2 var. : milieux, points aux tiers) ×2 — TSPE-339",
  "Pavé ou cube, points définis par des combinaisons linéaires (AI⃗ = ⅓ AB⃗ + …) : décomposer IJ⃗ et IK⃗ sur la base des arêtes, puis conclure alignés / coplanaires / non (cases + choix, 2 var.) ×2 — TSPE-339"],
  note="~4 questions. TSPE-339 n'a qu'un modèle (a45a315b), déjà dans les Applications : deux problèmes à plusieurs étapes."),
 dict(p=P2, g=None, r='Espace', t='Bilan', m=[('4c19f2cb', 1), ('f9df1cd9', 1), ('63669e60', 1), ('d2ad4df0', 1), ('d6938108', 1), ('158e5e1a', 1), ('d6d9d5f7', 1), ('f61cd451', 1), ('14a02a32', 1), ('a45a315b', 1, [1])], ecrire=[],
  note="10 de l'existant + les 6 neufs évaluables de la partie (sans les cartes) → ~16. Ni démonstration, ni programme."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["2"]) : modèles publiés de 2de.
PREPARATION = [
 dict(titre='Calculer avec les vecteurs du plan', m=[('51192dc4', 2), ('8d099a87', 2), ('da5554a9', 2), ('1422eeb1', 1)],
  note="7 questions de 2de : somme de deux vecteurs (Chasles), produit par un réel, vecteurs colinéaires sur la figure, écrire un vecteur avec deux vecteurs non colinéaires : ce que le chapitre étend à l'espace."),
 dict(titre='Coordonnées et colinéarité dans le plan', m=[('5a97d95a', 2), ('37a1b7ab', 2), ('9bc52d3e', 1), ('84227334', 2), ('6514d084', 2)],
  note="9 questions de 2de : coordonnées de AB⃗, milieu, quatrième sommet d'un parallélogramme, critère de colinéarité, trois points alignés : les mêmes calculs, avec une coordonnée de plus."),
]

ECARTES = {
 '68b13d33': "trois vecteurs forment-ils une base, par un système (TSPE-371) : ch. 10",
 '0027cea7': "coordonnées d'un vecteur dans une base, par un système (TSPE-566) : ch. 10",
 'b9696ffd': "intersection de deux plans (TSPE-374) : ch. 10",
 '833cf1f1': "interpréter les solutions d'un système (TSPE-568) : ch. 10",
 '0808e518': "intersection d'une droite et d'un plan (TSPE-372) : ch. 10",
 '35c6fad0': "position relative de deux droites en repère (TSPE-567) : ch. 10",
 '3bace561': "positions relatives en repère (TSPE-567) : ch. 10",
 '6c2e48c3': "représentation paramétrique (TSPE-365) : ch. 10",
 '33be404b': "représentation paramétrique (TSPE-366) : ch. 10",
 '0003deae': "vecteur directeur de (AB), en vue de la représentation paramétrique (TSPE-365) : ch. 10",
 '6564c2bf': "alignement en Python (2de) : pas de programme en Préparation",
}

QUESTIONS = [
 "1. Préparation : deux séries de modèles de 2de (`niveauxPreparation: [\"2\"]`) ? Recommandation : oui.",
 "2. « Pour aller plus loin » : les trois modèles de barycentres sont rangés sous « Vecteurs > combinaison linéaire » (branche des vecteurs du plan), pas sous « Espace ». Notion de la série = ce nœud (règle du rangement du groupe) ? Recommandation : oui.",
]
