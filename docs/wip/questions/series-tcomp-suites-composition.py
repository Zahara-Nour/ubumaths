# Découpage et composition des séries de « Suivre une évolution jusqu'à l'équilibre : les suites » (Tle comp.)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme,
# ni démonstration), plus une question de chaque neuf évaluable. t = 'Préparation' : section « Préparation ».
P1, P2, P3 = 'Limites de suites', 'Suites arithmético-géométriques', 'Suites récurrentes'
S = [
 dict(p=P1, g='Notion de limite', r='définition', t='Cours', m=[('ba77e306', 1), ('43f277b2', 3), ('958f5f05', 3)], ecrire=[],
  note="7 questions. ba77e306 est une carte (tend vers +∞, converge vers ℓ, en mots) ; 43f277b2 : conjecturer d'après une description ; 958f5f05 (1re spé) : vrai/faux (croissante ⇏ +∞, pas de limite, termes au-dessus de ℓ). L'approche reste intuitive : aucune définition formelle (celles de Tle spé sont écartées)."),
 dict(p=P1, g='Notion de limite', r='définition', t='Applications', m=[('849aabbc', 4), ('494426b8', 3)], ecrire=[],
  note="7 questions de 1re spé : conjecturer la limite d'une suite usuelle, puis d'après un tableau de valeurs ou un nuage de points. C'est l'attendu de TCOMP-203 (approche intuitive)."),
 dict(p=P1, g='Opérations sur les limites', r='opérations', t='Cours', m=[('5359e896', 1), ('07bce646', 6)], ecrire=[],
  note="7 questions. 07bce646 (42 variations : somme, produit, quotient, formes indéterminées) ×6 ; 5359e896 (Tle spé) : carte des quatre formes indéterminées."),
 dict(p=P1, g='Opérations sur les limites', r='opérations', t='Applications', m=[('94e4d691', 5)], ecrire=[],
  note="5 questions, une par variation : a + b/n, polynôme du second degré, produit, quotient, √n. Aucune forme indéterminée à lever (hors programme de complémentaires)."),
 dict(p=P1, g='Inégalités et gendarmes', r='comparaison et encadrement', t='Cours', m=[('f8b8ca36', 3), ('2b29942c', 2)], ecrire=[
  "Carte : passage à la limite dans une inégalité (une inégalité stricte devient large) et théorème des gendarmes, en mots — TCOMP-205"],
  note="6 questions. La carte de Tle spé (2ed8e810) mêle les théorèmes de comparaison, hors du programme de complémentaires : une carte propre à écrire."),
 dict(p=P1, g='Inégalités et gendarmes', r='comparaison et encadrement', t='Applications', m=[('98ba277c', 4)], ecrire=[],
  note="4 questions : encadrement donné, (−1)ⁿ/n, quotient avec (−1)ⁿ, encadrement par 0,5ⁿ. Pas de minimum : rien à écrire."),
 dict(p=P1, g='Suites géométriques', r='suites géométriques', t='Cours', m=[('22d00398', 2), ('9105f61f', 1)], ecrire=[
  "Carte : limite de qⁿ selon q ⩾ 0 (q > 1, q = 1, 0 ⩽ q < 1) et de 1 + q + … + qⁿ pour 0 ⩽ q < 1 — TCOMP-206",
  "Vrai ou faux sur qⁿ : « 0,99ⁿ tend vers 0 », « 1,01ⁿ reste proche de 1 », « 1ⁿ tend vers +∞ » (3 var.) ×1 — TCOMP-206",
  "Vrai ou faux sur la somme : « une somme de termes positifs qui augmente tend forcément vers +∞ », « 1 + 0,5 + 0,25 + … finit par dépasser 2 » (2 var.) ×1 — TCOMP-207"],
  note="~6 questions. La carte de Tle spé (14b0dac7) parle des q négatifs, hors programme : une carte propre."),
 dict(p=P1, g='Suites géométriques', r='suites géométriques', t='Applications', m=[('1ebd1c86', 4), ('708f8a08', 3)], ecrire=[],
  note="7 questions : a·qⁿ + b (q > 1, 0 < q < 1, fraction, taux), limite de la somme (1/r, k/10, premier terme ≠ 1)."),
 dict(p=P1, g='Choisir une méthode', r='Limites de suites', t='Méthodes', m=[], ecrire=[
  "Quelle démarche pour cette limite ? opérations directes ; encadrement et gendarmes ((−1)ⁿ) ; limite de qⁿ (a·qⁿ + b) ; formule de la somme (1 + q + … + qⁿ) ; forme indéterminée → conjecturer avec des valeurs (choix simple, 5 var.) ×3 — TCOMP-204",
  "Limite d'une somme géométrique : ranger les étapes (repérer premier terme et raison, vérifier 0 ⩽ q < 1, écrire la somme avec la formule, limite de qⁿ⁺¹, conclure) ×1 — TCOMP-210"],
  note="~4 questions. La méthode de Tle spé (bf6f2cb4) fait lever des formes indéterminées et parle de convergence monotone : écartée."),
 dict(p=P1, g='Somme géométrique', r='suites géométriques', t='Démonstrations', m=[('bb6dedba', 5)], ecrire=[],
  note="5 questions : la démonstration « possible » du BO (TCOMP-215), entière (4 étapes à compléter + étapes à ranger)."),
 dict(p=P1, g=None, r='Limites de suites', t='Bilan', m='BILAN', ecrire=[]),

 dict(p=P2, g='Suites arithmético-géométriques', r='Suites arithmético-géométriques', t='Cours', m=[], ecrire=[
  "Carte : uₙ₊₁ = a·uₙ + b ; solution constante ℓ = b/(1 − a) ; vₙ = uₙ − ℓ géométrique de raison a ; uₙ = (u₀ − ℓ)aⁿ + ℓ ; limite ℓ si 0 < a < 1 — TCOMP-208",
  "Vrai ou faux : « si 0 < a < 1, la limite dépend de u₀ », « si u₀ = ℓ, la suite est constante », « vₙ = uₙ − ℓ est arithmétique » (3 var.) ×3 — TCOMP-208"],
  note="~4 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P2, g='Suites arithmético-géométriques', r='Suites arithmético-géométriques', t='Méthodes', m=[], ecrire=[
  "Exprimer uₙ en fonction de n : ranger les étapes (résoudre ℓ = aℓ + b, poser vₙ = uₙ − ℓ, montrer vₙ₊₁ = a·vₙ, écrire vₙ = v₀aⁿ, revenir à uₙ) (2 var.) ×1 — TCOMP-214",
  "Quelle suite auxiliaire étudier ? vₙ = uₙ − ℓ (pièges : uₙ + ℓ, uₙ₊₁ − uₙ, uₙ/ℓ) ; et pourquoi ℓ : la suite constante vérifie la même relation (choix simple, 2 var.) ×2 — TCOMP-213",
  "uₙ₊₁ = a·uₙ + b : arithmétique (a = 1), géométrique (b = 0) ou arithmético-géométrique ? Quelle formule s'applique ? (choix simple, 3 var.) ×2 — TCOMP-208"],
  note="~5 questions. Aucune méthode aujourd'hui."),
 dict(p=P2, g='Suites arithmético-géométriques', r='Suites arithmético-géométriques', t='Applications', m=[('ba3ddc52', 3), ('81ff485d', 4), ('9f14d672', 3)], ecrire=[],
  note="10 questions : reconnaître et modéliser, solution constante et limite (5 var.), expression de uₙ (4 var.)."),
 dict(p=P2, g='Modéliser une évolution', r='Suites', t='Méthodes', m=[('37c78d5e', 3), ('54a012bf', 2)], ecrire=[],
  note="5 questions : la forme que donne l'énoncé (récurrence ou explicite), les étapes de la modélisation. Rangement : la branche Suites (modèles rangés sous « explicite ou par récurrence » et « Modèles d'évolution »)."),
 dict(p=P2, g='Modéliser une évolution', r='Suites', t='Problèmes', m=[('45da9678', 2), ('651907b3', 3), ('2be2fa38', 2), ('71cf9063', 1), ('77a5b60b', 1)], ecrire=[
  "Loi de refroidissement de Newton (modèle discret) : Tₙ₊₁ − 20 = k(Tₙ − 20) → relation uₙ₊₁ = a·uₙ + b, température d'équilibre, interprétation (cases, 3 var.) — TCOMP-377",
  "Amortissement d'une dette : Dₙ₊₁ = (1 + t)Dₙ − m ; relation, premiers termes, et ce que devient la dette si la mensualité est trop petite (solution constante) (cases, 3 var.) — TCOMP-377",
  "Modèle de Verhulst discret Nₙ₊₁ = Nₙ + r·Nₙ(K − Nₙ) : calculer des termes, conjecturer la limite (effectif d'équilibre K) (cases, 2 var.) — TCOMP-212"],
  note="~14 questions : un peu plus d'une dizaine, car les trois neufs sont les « problèmes possibles » du thème d'étude « Modèles d'évolution » du BO (refroidissement de Newton, dette, Verhulst), absents de la banque. Proposition si c'est trop : 45da9678 ×2 au lieu de ×4."),
 dict(p=P2, g=None, r='Suites', t='Bilan', m='BILAN', ecrire=[]),

 dict(p=P3, g='Représenter et conjecturer', r='escalier', t='Cours', m=[], ecrire=[
  "Carte : construire l'escalier de uₙ₊₁ = f(uₙ) (monter à la courbe, rejoindre y = x, redescendre) ; la limite conjecturée est l'abscisse d'un point d'intersection de 𝒞f et de y = x — TCOMP-211",
  "Escalier : à quoi sert la droite y = x (reporter uₙ₊₁ sur l'axe des abscisses) ; où lire u₂ ; où chercher la limite conjecturée (choix, 3 var.) ×2 — TCOMP-211"],
  note="~3 questions. Aucun cours aujourd'hui ; ceux de Tle spé (ℓ = f(ℓ), continuité) dépassent l'approche du programme."),
 dict(p=P3, g='Représenter et conjecturer', r='escalier', t='Méthodes', m=[], ecrire=[
  "Construire l'escalier : ranger les étapes (placer u₀, monter à 𝒞f pour lire u₁, aller horizontalement jusqu'à y = x, redescendre sur l'axe, recommencer) ×1 — TCOMP-211",
  "Conjecturer le comportement de (uₙ) : tracer l'escalier, calculer des termes au tableur ou en Python ? et que lire (sens de variation, limite) (choix simple, 2 var.) ×1 — TCOMP-212"],
  note="2 questions."),
 dict(p=P3, g='Représenter et conjecturer', r='escalier', t='Applications', m=[('37192c60', 3), ('667a3618', 4), ('146a7c79', 2)], ecrire=[],
  note="9 questions : construire l'escalier (outil construire), conjecturer la limite sur l'escalier (5 var.), comportement global (1re spé)."),
 dict(p=P3, g='Seuils, termes et constantes', r='Suites', t='Algorithmes', m=[('19961e67', 2), ('92120570', 1), ('aa3cb8e7', 2), ('44196bc2', 1), ('4981126a', 1), ('bd1cb5fb', 2), ('3fc4d098', 1), ('4c1a5c19', 2)], ecrire=[],
  note="12 questions, les trois exemples d'algorithme du BO : seuils (lire, compléter, écrire), termes successifs (lire, écrire), valeurs approchées de √2, ln 2, π. Un peu plus d'une dizaine : chaque exemple du BO garde une lecture et une écriture."),
 dict(p=P3, g=None, r='Suites', t='Bilan', m='BILAN', ecrire=[]),

 dict(p='Préparation', g='Suites géométriques (rappels de 1re)', r=None, t='Préparation', m=[('5394f049', 1), ('e67b1cbd', 2), ('aeb1389d', 2), ('53facec2', 1), ('b72fae4a', 2), ('e7cfe442', 1), ('0b686e01', 1)], ecrire=[],
  note="10 questions de 1re spé : terme général, évolution en pourcentage, somme des termes, seuil lu dans un tableau. C'est ce que le chapitre reprend (limite de qⁿ, de la somme, arithmético-géométriques)."),
]

ECARTES = {
    '2ed8e810': 'carte de Tle spé : mêle les théorèmes de comparaison (hors programme de complémentaires)',
    '747d627a': 'théorèmes de comparaison (Tle spé)',
    '7063979e': 'limite infinie par comparaison (Tle spé)',
    'bf6f2cb4': 'méthode de Tle spé : forme indéterminée à lever, convergence monotone',
    '14b0dac7': 'carte de Tle spé : q négatif',
    '77137730': 'q négatif (Tle spé)',
    'b408ace2': 'bornée, convergence monotone (Tle spé)',
    '77e32237': 'ℓ = f(ℓ) et continuité (Tle spé)',
    '2e10cd76': 'moyenne des termes, limite de Sₙ/n : au-delà du programme',
    '7830c983': "sens de variation d'une arithmético-géométrique (Tle spé) : la série en a déjà 10",
    '8222c89c': "« En 1re, comment s'y prendre ? » : formulé pour la 1re",
    'b7fd4743': 'e par les factorielles (Tle spé)',
    '96b59ee9': 'e par les factorielles (Tle spé)',
    '70ace26c': 'différences ou quotients : 1re spé, déjà vu',
    '4057b985': 'linéaire ou exponentielle : 1re spé, déjà vu',
}
CARTES = {'ba77e306', '5359e896'}
