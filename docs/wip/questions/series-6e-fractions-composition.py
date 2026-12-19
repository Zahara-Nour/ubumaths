# Découpage et composition des séries de « Mesurer ce qui ne tombe pas juste : les fractions » (6e)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-13) : 6-125, 6-126, 6-127 → « définition » ; 6-128, 6-129 → « droite graduée » ;
# 6-130 → « forme décimale » ; 6-132 → « égalité de fractions » ; 6-133, 6-134, 6-203, 6-204 → « ordre » ;
# tous sous « Fractions : sens et écritures » (Nombres et calculs). 6-112 → « arrondis et ordres de grandeur »
# (Décimaux : numération) : son modèle 36991abb est emprunté par le groupe « Entier, décimal ou non décimal ».
# Bilans : nœud commun de chaque partie = « Fractions : sens et écritures ».
P1, P2 = 'La fraction, un quotient', 'Comparer des fractions'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Fraction et division', r='définition', t='Cours', m=[], ecrire=[
  "C1. Carte : la fraction, un quotient (a/b = a ÷ b ; b × a/b = a ; 3/4, c'est 3 quarts, mais aussi le quart de 3 ; 7/4 = 7 ÷ 4 = 1,75) — 6-126",
  "C2. Vrai ou faux, 3 var. : « 4 × 3/4 = 3 » (vrai) ; « 3/4 = 4 ÷ 3 » (faux) ; « 7/4 n'existe pas : on ne peut pas prendre 7 parts quand il n'y en a que 4 » (faux), nombres tirés ×2 — 6-126"],
  note="1 carte + 2 questions : le sens quotient, nouveau en 6e (BO), et les deux confusions qu'il corrige."),
 dict(p=P1, g='Fraction et division', r='définition', t='Méthodes', m=[], ecrire=[
  "M1. « Comment trouver la forme décimale de 3/8 ? » choix simple : poser la division 3 ÷ 8 (pièges : écrire 3,8 ; poser 8 ÷ 3 ; écrire 0,38), nombres tirés ×1 — 6-125",
  "M2. « On cherche le nombre manquant : 6 × ? = 4. » choix simple : c'est le quotient de 4 par 6, la fraction 4/6 (pièges : 6/4 ; 4 − 6 ; il n'existe pas, car 4 < 6), nombres tirés ×1 — 6-127"],
  note="2 questions : la division derrière la barre de fraction, l'égalité à trous qui préfigure a × x = b."),
 dict(p=P1, g='Fraction et division', r='définition', t='Applications', m=[('6fdcdda1', 3, [0, 2, 3]), ('c415d81d', 2), ('3e683a73', 1), ('93147367', 2), ('ab257a42', 1)], ecrire=[],
  note="9 questions : (b/a) × a ; le quotient de p par q en fraction ; facteur manquant (b × ? = a, x × ?/x = y) ; le point A d'un segment [0 ; n] partagé en d (le d-ième de n) ; formes décimales (n/8, n/d → centièmes, fraction égale à un entier)."),
 dict(p=P1, g='Fraction et division', r='définition', t='Problèmes', m=[], ecrire=[
  "P1. Partages, 3 var. : 7 m de ruban pour 3 enfants ; 3 pizzas pour 4 ; 5 L de jus dans 8 bouteilles → la part de chacun en fraction (7/3 m…). Erreurs prévues : fraction renversée (3/7), quotient euclidien (2), différence (4), valeur approchée (2,33). ×2 — 6-125"],
  note="2 questions : le BO veut le sens quotient en résolution de problèmes ; aucun modèle publié ne le fait."),
 dict(p=P1, g='Entier, décimal ou non décimal', r='forme décimale', t='Cours', m=[], ecrire=[
  "C3. Carte : entier, décimal ou non décimal (a/b est entier si b divise a, 12/4 = 3 ; décimal si la division s'arrête, 7/4 = 1,75 ; non décimal sinon, 1/3 = 0,333… : on en donne une valeur arrondie, 1/3 ≈ 0,33) — 6-130",
  "C4. Vrai ou faux, 3 var. : « 1/3 = 0,33 » (faux : valeur arrondie) ; « 12/4 est un nombre entier » (vrai) ; « une fraction dont le numérateur est plus grand que le dénominateur est un nombre entier » (faux : 7/4), nombres tirés ×2 — 6-130"],
  note="1 carte + 2 questions : le « = » qui ment (1/3 = 0,33) est l'erreur la plus courante du point."),
 dict(p=P1, g='Entier, décimal ou non décimal', r='forme décimale', t='Méthodes', m=[], ecrire=[
  "M3. « Comment savoir si 5/6 est un nombre décimal ? » choix simple : poser 5 ÷ 6 et regarder si la division s'arrête (pièges : regarder si 5 < 6 ; regarder si 6 est pair ; une fraction n'est jamais un nombre décimal), nombres tirés ×1 — 6-130",
  "M4. « Valeur arrondie au centième de 2/3 » : 4 étapes à ranger (poser 2 ÷ 3 jusqu'aux millièmes : 0,666 ; regarder le chiffre des millièmes ; 6 ≥ 5, on augmente le chiffre des centièmes ; 2/3 ≈ 0,67), nombres tirés ×1 — 6-112"],
  note="2 questions : décider en posant la division, arrondir un quotient qui ne s'arrête pas."),
 dict(p=P1, g='Entier, décimal ou non décimal', r='forme décimale', t='Applications', m=[('5077e030', 3), ('36991abb', 2, [0, 1, 3])], ecrire=[],
  note="5 questions : entier / décimal / non décimal (les 3 cas) ; arrondir a/3, a/9, un quotient lu à la calculatrice. 36991abb v2 (arrondir π) écartée : π arrive avec le périmètre du disque (ch. 10)."),
 dict(p=P1, g='Fractions sur une demi-droite', r='droite graduée', t='Cours', m=[], ecrire=[
  "C5. Vrai ou faux, 3 var. : « 7/4 se place entre 1 et 2 » (vrai) ; « pour placer 2/3, on partage l'unité en 2 » (faux) ; « 6/3 et 2 sont repérés par le même point » (vrai), nombres tirés ×2 — 6-128"],
  note="2 questions, sans carte : la carte « fraction, un quotient » du groupe précédent suffit."),
 dict(p=P1, g='Fractions sur une demi-droite', r='droite graduée', t='Méthodes', m=[], ecrire=[
  "M5. « Pour placer 7/4 sur une demi-droite graduée, que fait-on ? » choix simple : partager l'unité en 4 parts égales et en compter 7 depuis 0 (pièges : partager l'unité en 7 et en compter 4 ; placer le point entre 7 et 8 ; compter 4 graduations après 7), nombres tirés ×1 — 6-128"],
  note="1 question : la démarche de placement, celle des modèles 0a21fe2f et 5f9ba34d."),
 dict(p=P1, g='Fractions sur une demi-droite', r='droite graduée', t='Applications', m=[('0a21fe2f', 2), ('5f9ba34d', 2)], ecrire=[
  "A1. Graduer un segment, 3 var. : « le segment [AB] de 12 cm représente l'unité ; pour le graduer en tiers, tous les combien de cm ? » (4) ; en quarts avec une longueur tirée ; inverse : « graduations tous les 3 cm, l'unité partagée en 5 : longueur de l'unité ? » (15). Erreurs prévues : 12 × 3 (36), 12 − 3 (9), le nombre de parts (3), une part de trop (12 ÷ 4). ×2 — 6-129"],
  note="6 questions : placer en 1/d, en passant par une fraction égale ; graduer un segment (6-129, aucun modèle publié)."),
 dict(p=P1, g=None, r='Fractions : sens et écritures', t='Bilan', m=[('6fdcdda1', 1, [3]), ('c415d81d', 1, [0]), ('93147367', 1, [1]), ('5077e030', 1, [2]), ('36991abb', 1, [0]), ('0a21fe2f', 1), ('5f9ba34d', 1, [0])], ecrire=[],
  note="7 de l'existant + les 10 neufs évaluables de la partie (C2, M1, M2, P1, C4, M3, M4, C5, M5, A1) → 17."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Égalités de fractions', r='égalité de fractions', t='Cours', m=[], ecrire=[
  "C6. Carte : fractions égales (on multiplie ou on divise le numérateur et le dénominateur par un même nombre non nul : 3/4 = 15/20 ; 12/18 = 2/3 ; 5 = 20/4) — 6-132",
  "C7. Vrai ou faux, 3 var. : « 2/3 = 3/4 : on a ajouté 1 en haut et en bas » (faux) ; « 6/8 = 3/4 » (vrai) ; « 5 = 20/4 » (vrai), nombres tirés ×2 — 6-132"],
  note="1 carte + 2 questions : multiplier, jamais ajouter."),
 dict(p=P2, g='Égalités de fractions', r='égalité de fractions', t='Méthodes', m=[], ecrire=[
  "M6. « Pour compléter 3/4 = ?/20, que fait-on ? » choix simple : 20 = 4 × 5, donc on multiplie 3 par 5 (pièges : 20 − 4 = 16, on ajoute 16 à 3 ; on multiplie 3 par 20 ; on divise 20 par 3), nombres tirés ×1 — 6-132"],
  note="1 question : trouver le multiplicateur avant de compléter."),
 dict(p=P2, g='Égalités de fractions', r='égalité de fractions', t='Applications', m=[('5aa1d44c', 3, [0, 1, 4]), ('c6fe3cbf', 1, [0]), ('eae76a51', 2)], ecrire=[],
  note="6 questions : compléter (numérateur, dénominateur, entier = ?/d), simplifier, mettre deux fractions au même dénominateur. 635bbc32 et d568cedb écartés : mêmes égalités que 5aa1d44c et c6fe3cbf, dans un autre ordre."),
 dict(p=P2, g='Comparer des fractions', r='ordre', t='Cours', m=[], ecrire=[
  "C8. Carte : comparer des fractions (même dénominateur : la plus grande a le plus grand numérateur ; même numérateur : la plus grande a le plus petit dénominateur ; comparer à 1 ; sinon, même dénominateur d'abord) — 6-133",
  "C9. Vrai ou faux, 3 var. : « 3/7 > 3/5 car 7 > 5 » (faux) ; « 5/4 > 1 » (vrai) ; « 2/3 < 5/6 » (vrai : 4/6 < 5/6), nombres tirés ×2 — 6-133"],
  note="1 carte + 2 questions : le piège du plus grand dénominateur."),
 dict(p=P2, g='Comparer des fractions', r='ordre', t='Méthodes', m=[], ecrire=[
  "M7. « Quelle est la méthode la plus rapide pour comparer… ? » choix simple, 3 var. : 5/9 et 7/9 → comparer les numérateurs ; 3/4 et 7/5 → comparer chacune à 1 ; 2/3 et 5/6 → écrire 2/3 avec le dénominateur 6 (pièges : les autres méthodes et « comparer les dénominateurs »), nombres tirés ×2 — 6-133"],
  note="2 questions : choisir la comparaison avant de calculer."),
 dict(p=P2, g='Comparer des fractions', r='ordre', t='Applications', m=[('afebbb91', 2), ('6818662d', 2), ('259a0b26', 1), ('228b1620', 1), ('727794bb', 1)], ecrire=[],
  note="7 questions : même dénominateur ou même numérateur, comparer à 1 ou à 1/2, dénominateurs multiples, dénominateur commun, situer par rapport à 1/2 et 1."),
 dict(p=P2, g='Encadrer et ranger', r='ordre', t='Méthodes', m=[], ecrire=[
  "M8. « Encadrer 17/5 par deux entiers consécutifs : comment ? » choix simple : faire la division euclidienne 17 = (5 × 3) + 2, donc 3 < 17/5 < 4 (pièges : 17 − 5 = 12, donc entre 12 et 13 ; entre 1 et 7, ses chiffres ; entre 5 et 17), nombres tirés ×1 — 6-203",
  "M9. « Ranger 2 + 1/4 ; 7/4 ; 2 + 1/3 : par quoi commencer ? » choix simple : écrire chaque nombre comme un entier plus une fraction plus petite que 1 (7/4 = 1 + 3/4) et comparer les entiers (pièges : comparer les dénominateurs ; ajouter tous les nombres ; comparer les numérateurs), nombres tirés ×1 — 6-204"],
  note="2 questions. Pas de Cours : la carte « comparer » du groupe précédent couvre ce qu'il faut savoir."),
 dict(p=P2, g='Encadrer et ranger', r='ordre', t='Applications', m=[('7ff1ac44', 2), ('83c835bb', 3, [0, 2, 3]), ('c360d588', 2)], ecrire=[],
  note="7 questions : encadrer par deux entiers ; ranger (même dénominateur, autour de 1, avec nombres mixtes) ; ranger des nombres mixtes."),
 dict(p=P2, g=None, r='Fractions : sens et écritures', t='Bilan', m=[('5aa1d44c', 1, [0]), ('c6fe3cbf', 1, [0]), ('eae76a51', 1, [1]), ('afebbb91', 1, [1]), ('6818662d', 1, [0]), ('228b1620', 1), ('7ff1ac44', 1), ('83c835bb', 1, [3]), ('c360d588', 1, [0])], ecrire=[],
  note="9 de l'existant + les 6 neufs évaluables de la partie (C7, M6, C9, M7, M8, M9) → 15."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM2"]).
PREPARATION = [
 dict(titre='Les fractions au CM2', m=[('46b9aa11', 2, [0, 2]), ('de02429a', 1, [0]), ('0d011693', 2, [0, 3]), ('dd7db98e', 1)],
  note="6 questions de CM2 : fraction coloriée (dont plus d'une unité), repérer un point par une fraction, relations entre 1/4, 1/2, 3/4 et 1 (automatisme du BO), formes décimales usuelles (1/4 = 0,25…)."),
]

# Écartés (relus, non retenus) : 635bbc32, d568cedb (égalités de fractions, doublent 5aa1d44c et c6fe3cbf) ;
# 36991abb v2 (π, ch. 10) ; de CM2 : 826f6971, c0eef6ff (placer, doublent 0a21fe2f), daf8a942 (entier ± fraction),
# 544b98ec et 6de641bd (encadrer, comparer : doublent les modèles de 6e du chapitre), 702af2f7 et bd735bc4 (lire et
# écrire une fraction, acquis) ; modèles de 4e (70c52ae9, b2af6f39) et de 5e (514dab07, 7abb09ef) : niveaux suivants.
